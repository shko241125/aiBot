"""Minimal client for the public IODA HTTP API (v2). No authentication needed.

API reference: https://api.ioda.inetintel.cc.gatech.edu/v2/
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.ioda.inetintel.cc.gatech.edu/v2"
BIN = 1800  # seconds; every signal is evaluated on a common 30-minute grid
CHUNK = 28 * 86400  # the server answers 503 for long ranges at fine steps
USER_AGENT = "traffic-sentinel/0.1"
BATCH = 40  # countries per request: one request for all ~250 countries is answered with 400
MAX_SKIPPED = 0.1  # share of countries that may be dropped as rejected before the fetch gives up


class BadRequest(RuntimeError):
    """IODA answered 4xx: the request itself is refused, so retrying it as is cannot help."""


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
        except urllib.error.HTTPError as exc:
            # some days the server answers 403 at random (about 1 request in 8 on 2026-12-31) and
            # serves the same request the next time: only a 403 that stays is a refusal
            passing = exc.code == 429 or (exc.code == 403 and attempt < retries - 1)
            if 400 <= exc.code < 500 and not passing:
                raise BadRequest(f"IODA refused the request: {url}: {exc}") from exc
            last = exc
            time.sleep(2 if exc.code == 403 else 3 * (attempt + 1))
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


def _fetch_codes(path, codes, params, skipped, limit):
    """GET one batch of countries; on 400 split it in two until the refused codes are isolated.

    A country that is refused on its own is left out (and listed in `skipped`) so that one bad
    entity cannot blind the whole sensor. If more than `limit` countries are refused, the
    request is broken for everyone and the original error is raised instead.
    """
    try:
        return _flatten(get(f"{path}/{','.join(codes)}", params)["data"])
    except BadRequest:
        if len(codes) == 1:
            skipped.add(codes[0])
            if len(skipped) > limit:
                raise
            return []
        mid = len(codes) // 2
        return _fetch_codes(path, codes[:mid], params, skipped, limit) + _fetch_codes(path, codes[mid:], params, skipped, limit)


def fetch_signal(datasource, start, end, codes=None, entity_type="country", product=None):
    """Return {entity_code: {bin_start_epoch: value}} on the 30-minute grid.

    `product` selects one Google product of the `gtr` datasource (WEB_SEARCH, YOUTUBE, MAPS,
    GMAIL, ...); without it the server returns WEB_SEARCH.

    `maxPoints` makes the server average native samples into coarser bins
    (verified: a bin's value is the mean of the native samples in [t, t+step)).

    Countries are asked for `BATCH` at a time. Countries the server refuses even on their own
    are left out with a warning on stderr rather than failing the whole fetch.
    """
    start -= start % BIN
    end -= end % BIN
    codes = codes or country_codes()
    series = {}
    want = product or "WEB_SEARCH"
    skipped = set()
    limit = max(1, int(len(codes) * MAX_SKIPPED))
    path = f"/signals/raw/{entity_type}"
    t = start
    while t < end:
        u = min(t + CHUNK, end)
        params = {"from": t, "until": u, "datasource": datasource, "maxPoints": max(1, (u - t) // BIN)}
        if datasource == "gtr" and want != "WEB_SEARCH":
            params["sourceParams"] = want
        active = [c for c in codes if c not in skipped]  # a refused country is not asked again
        for i in range(0, len(active), BATCH):
            for s in _fetch_codes(path, active[i : i + BATCH], params, skipped, limit):
                if datasource == "gtr" and (s.get("subtype") or "WEB_SEARCH") != want:
                    continue
                pts = {
                    s["from"] + j * s["step"]: v
                    for j, v in enumerate(s["values"])
                    if isinstance(v, (int, float))
                }
                series.setdefault(s["entityCode"], {}).update(_rebin(pts, s["step"]))
        t = u
    if skipped:
        print(f"warning: IODA refused {datasource}/{want} for {','.join(sorted(skipped))}; left out", file=sys.stderr)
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
