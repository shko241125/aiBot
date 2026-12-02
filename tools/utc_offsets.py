"""UTC offsets per country as transition lists (minutes), from the system tz database."""
import json, sys, datetime, calendar, zoneinfo
PREFER = {"US": "America/New_York", "CA": "America/Toronto", "BR": "America/Sao_Paulo", "RU": "Europe/Moscow", "AU": "Australia/Sydney",
          "MX": "America/Mexico_City", "ID": "Asia/Jakarta", "KZ": "Asia/Almaty", "CD": "Africa/Kinshasa", "CN": "Asia/Shanghai", "AR": "America/Argentina/Buenos_Aires",
          "ES": "Europe/Madrid", "PT": "Europe/Lisbon", "CL": "America/Santiago", "NZ": "Pacific/Auckland", "DE": "Europe/Berlin", "UA": "Europe/Kyiv", "MY": "Asia/Kuala_Lumpur",
          "EC": "America/Guayaquil", "MN": "Asia/Ulaanbaatar", "UZ": "Asia/Tashkent", "PG": "Pacific/Port_Moresby", "GL": "America/Nuuk"}
zones = {}
for line in open("/usr/share/zoneinfo/zone1970.tab"):
    if line.startswith("#"): continue
    cols = line.rstrip("\n").split("\t")
    for cc in cols[0].split(","): zones.setdefault(cc, cols[2])
zones.update(PREFER)
out = {}
t0 = calendar.timegm((2025, 1, 1, 0, 0, 0)); t1 = calendar.timegm((2030, 1, 1, 0, 0, 0))
for cc, zn in sorted(zones.items()):
    try: z = zoneinfo.ZoneInfo(zn)
    except Exception: continue
    tr = []; prev = None; t = t0
    while t < t1:
        off = int(datetime.datetime.fromtimestamp(t, datetime.timezone.utc).astimezone(z).utcoffset().total_seconds() // 60)
        if off != prev:
            if prev is not None:   # refine to the half hour
                lo = t - 86400
                while lo < t:
                    o2 = int(datetime.datetime.fromtimestamp(lo, datetime.timezone.utc).astimezone(z).utcoffset().total_seconds() // 60)
                    if o2 == off: break
                    lo += 1800
                tr.append([lo, off])
            else: tr.append([t, off])
            prev = off
        t += 86400
    out[cc] = {"zone": zn, "offsets": tr}
json.dump({"source": "IANA tz database (system zoneinfo), one representative zone per country", "generated_for": "2025-2029", "countries": out}, open(sys.argv[1], "w"), separators=(",", ":"))
print(len(out), "countries;", "DE:", out["DE"]["offsets"][:5], "US:", out["US"]["offsets"][:3], "IN:", out["IN"]["offsets"])
