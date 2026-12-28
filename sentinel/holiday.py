"""Fixed-date holidays: log the event, skip the analysis, unless something else is in it.

Christmas and New Year cross the thresholds every year at a date known in advance, and an
analysis would only find the calendar again. A traffic event is therefore only logged when

    - at least as many countries as a notable breadth event needs were at their peak on a listed
      date (or in the rebound after it), by their own local calendar, with a pattern a holiday
      makes; and
    - no country the analyst would be shown (the strongest `SHOWN`, and any country strong enough
      to be an event by itself) has another date or another pattern.

One such odd country is enough to have the event analysed, so an accident on a holiday is not
buried under it. Catalogue events and follow-ups never pass through here.

What tells a power or network failure from a holiday is that everything falls together: Gmail
and YouTube both down by 30% or more and Search by 20% or more. On a weekday holiday Gmail alone
falls that far, because work mail stops while people at home still watch and search (Chile on
12 October 2026: Gmail -36%, YouTube -14%); a country without power stops all of it (Honduras,
10 September 2026: Search -46%, YouTube -68%, Gmail -38%).

A quiet holiday also lowers the detector's own 24-hour level, so the evening after it, and the next
morning further east, look busier than they are (EVT-20261225T2000Z). Such a rebound counts as part
of the holiday, on the listed date or the day after it. Measured basis and limits: docs/BEHAVIOUR.md, section 13.
"""

import calendar
import time

DEFAULTS = {
    "enabled": True,
    # MM-DD, in each country's local time: dates with the same calendar date every year
    "dates": ["12-24", "12-25", "12-26", "12-31", "01-01", "01-06", "01-07", "05-01", "08-15", "09-15", "10-12", "11-01", "11-02", "12-08"],
    "gmail_floor": -30,  # bounded %: Gmail and YouTube at or below this, with Search down too, is a failure
}
SEARCH_FLOOR = -20  # bounded %: Search at or below this, with the other two, completes a failure
SHOWN = 10  # countries listed in the detector's output
MOVED = 10  # bounded %: smaller changes say nothing
NIGHT = (22, 6)  # local hours in which being awake is part of the holiday


def holiday_of(country, dates):
    """The listed date this country's peak belongs to: its own local date, else the day before."""
    today = country["local_date"]
    if today[5:] in dates:
        return today[5:]
    noon = calendar.timegm(time.strptime(today, "%Y-%m-%d")) + 43200
    before = time.strftime("%m-%d", time.gmtime(noon - 86400))
    return before if before in dates else None


def is_rebound(country, strong):
    """People moving more, and not looking things up more than that: the level correction after a
    quiet day. Never for a country strong enough to be an event by itself."""
    maps, search = country["change_pct"]["maps"], country["change_pct"]["search"]
    return maps is not None and maps >= MOVED and (search is None or search <= maps) and country["level"] < strong


def odd(country, dates, gmail_floor, strong):
    """Why this country does not look like a listed holiday, or None if it does."""
    if holiday_of(country, dates) is None:
        return "date"
    change = country["change_pct"]
    if change["gmail"] is None:
        return "gmail-missing"  # cannot be told from a failure
    down = lambda v, floor: v is None or v <= floor  # noqa: E731  (no data: cannot be told from a failure)
    if change["gmail"] <= gmail_floor and down(change["youtube"], gmail_floor) and down(change["search"], SEARCH_FLOOR):
        return "all-down"
    if is_rebound(country, strong):
        return None
    if country["local_date"][5:] not in dates:
        return "date"
    hour = int(country["local_time"][:2])
    if hour >= NIGHT[0] or hour < NIGHT[1]:
        return None
    if change["search"] is not None and change["search"] >= MOVED:
        return "search-up"  # by day: people looking for news
    if change["maps"] is None or change["maps"] > -MOVED:
        return "maps-not-down"  # by day a holiday is a commute that did not happen
    return None


def judge(countries, options, need, strong):
    """`countries`: every country of the event, strongest first, as watch.describe lists them.
    `need`: countries in a notable breadth event; `strong`: level of a notable country event.
    Returns None when the event has nothing to do with a listed date."""
    opt = dict(DEFAULTS, **options)
    if not opt["enabled"]:
        return None
    reasons = [(c, odd(c, opt["dates"], opt["gmail_floor"], strong)) for c in countries]
    fits = [c for c, why in reasons if why is None]
    if len(fits) < need:
        return None
    strange = [
        {"country": c["country"], "why": why}
        for i, (c, why) in enumerate(reasons)
        if why and (i < SHOWN or c["level"] >= strong)
    ]
    return {
        "dates": sorted({holiday_of(c, opt["dates"]) for c in fits}),
        "fits": len(fits),
        "odd": strange,
        "minor": [c["country"] for c, why in reasons if why and c["country"] not in {s["country"] for s in strange}],
        "log_only": not strange,
    }


def record(event):
    """The document the sensor adds to the site's event history. It has no `conclusion`:
    nobody analysed the event."""
    verdict = event["holiday"]
    cause = f"고정 휴일({', '.join(verdict['dates'])}) 패턴: {verdict['fits']}개국. 분석 없이 자동 기록"
    if verdict["minor"]:
        cause += f". 휴일 패턴과 다른 약한 반응: {', '.join(verdict['minor'])}"
    size = {s["statistic"]: s for s in event["statistics"]}
    parts = []
    if "breadth" in size:
        parts.append(f"{event['countries_involved']}개국")
    if "country" in size:
        parts.append(f"수준 {size['country']['peak']:.1f}")
    if "surge" in size:
        parts.append(f"급증 {size['surge']['peak']:.1f}")
    return {
        "id": event["id"],
        "onset": time.strftime("%Y-%m-%dT%H:%M", time.gmtime(event["onset_epoch"])),
        "tier": event["tier"],
        "size": " / ".join(parts),
        "countries": ", ".join(c["country"] for c in event["countries"][:3]),
        "cls": "달력·종교",
        "confidence": "자동 판정",
        "cause": cause,
        "auto": "holiday",
    }
