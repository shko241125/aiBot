"""Minimal client for the public IODA HTTP API (v2). No authentication needed.

API reference: https://api.ioda.inetintel.cc.gatech.edu/v2/
"""

import json
import os
import time
import urllib.parse
import urllib.request

API = "https://api.ioda.inetintel.cc.gatech.edu/v2"
BIN = 1800  # seconds; every signal is evaluated on a common 30-minute grid
CHUNK = 28 * 86400  # the server answers 503 for long ranges at fine steps
USER_AGENT = "traffic-sentinel/0.1"


def get(path, params=None, timeout=180, retries=4):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read())
            if body.get("error"):
                raise RuntimeError(f"IODA error: {body['error']}")
            return body
        except Exception as exc:  # network errors, 5xx, bad JSON: retry with backoff
            last = exc
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"IODA request failed after {retries} tries: {url}: {last}")


def _flatten(data):
    out = []
    for item in data or []:
        if isinstance(item, list):
            out.extend(_flatten(item))
        else:
            out.append(item)
    return out


def country_codes():
    return sorted(e["code"] for e in get("/entities/query", {"entityType": "country"})["data"])


def _rebin(points, step):
    """Average a finer-than-BIN series onto the BIN grid."""
    if step == BIN:
        return points
    if BIN % step:
        raise RuntimeError(f"cannot re-bin step {step}s onto {BIN}s")
    acc = {}
    for ts, val in points.items():
        acc.setdefault(ts - ts % BIN, []).append(val)
    return {ts: sum(v) / len(v) for ts, v in acc.items()}


def fetch_signal(datasource, start, end, codes=None, entity_type="country", product=None):
    """Return {entity_code: {bin_start_epoch: value}} on the 30-minute grid.

    `product` selects one Google product of the `gtr` datasource (WEB_SEARCH, YOUTUBE, MAPS,
    GMAIL, ...); without it the server returns WEB_SEARCH.

    `maxPoints` makes the server average native samples into coarser bins
    (verified: a bin's value is the mean of the native samples in [t, t+step)).
    """
    start -= start % BIN
    end -= end % BIN
    codes = codes or country_codes()
    series = {}
    want = product or "WEB_SEARCH"
    t = start
    while t < end:
        u = min(t + CHUNK, end)
        params = {"from": t, "until": u, "datasource": datasource, "maxPoints": max(1, (u - t) // BIN)}
        if datasource == "gtr" and want != "WEB_SEARCH":
            params["sourceParams"] = want
        body = get(f"/signals/raw/{entity_type}/{','.join(codes)}", params)
        for s in _flatten(body["data"]):
            if datasource == "gtr" and (s.get("subtype") or "WEB_SEARCH") != want:
                continue
            pts = {
                s["from"] + i * s["step"]: v
                for i, v in enumerate(s["values"])
                if isinstance(v, (int, float))
            }
            series.setdefault(s["entityCode"], {}).update(_rebin(pts, s["step"]))
        t = u
    return series


def load_cached(cache_dir, datasource):
    """Load a history dump written by `sentinel fetch` (used for calibration and tests)."""
    with open(os.path.join(cache_dir, f"all_{datasource}.json")) as fh:
        dump = json.load(fh)
    series = {c: {int(t): v for t, v in pts.items()} for c, pts in dump["series"].items()}
    return series, dump["start"], dump["end"]


def save_cache(cache_dir, datasource, series, start, end):
    os.makedirs(cache_dir, exist_ok=True)
    with open(os.path.join(cache_dir, f"all_{datasource}.json"), "w") as fh:
        json.dump({"ds": datasource, "start": start, "end": end, "step": BIN, "series": series}, fh)
