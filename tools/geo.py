#!/usr/bin/env python3
"""Geography helpers for the Jet Lag Hide+Seek world simulation.

Usage (all distances printed in km and miles):
  geo.py dist LAT1 LON1 LAT2 LON2              great-circle distance
  geo.py geocode "QUERY"                       place/station/address -> lat/lon (Nominatim/OSM)
  geo.py reverse LAT LON                       admin divisions at a point (country, state, county, city...) via Nominatim + Natural Earth
  geo.py airports LAT LON [N]                  nearest commercial airports (OurAirports, scheduled service, large/medium)
  geo.py poi LAT LON 'OSM_FILTER' [RADIUS_KM] [N]
                                               nearest OSM features, e.g. '[tourism=museum]', '[railway=station]',
                                               '[amenity=hospital]', '[tourism=zoo]', '[leisure=park]', '[amenity=cinema]',
                                               '[amenity=library]', '[tourism=aquarium]', '[leisure=golf_course]',
                                               '[office=diplomatic]', '[natural=peak]', '[tourism=theme_park]'
  geo.py coast LAT LON                         distance to nearest coastline (Natural Earth 1:10m)
  geo.py border LAT LON                        distance to nearest international land border + country
  geo.py elevation LAT LON                     elevation in metres (Open-Meteo / opentopodata)
  geo.py time UTC_ISO LAT LON                  convert a UTC time (e.g. 2026-12-09T09:00) to local time at a point
  geo.py circle LAT LON RADIUS_KM LAT2 LON2    is point 2 inside the circle? (radar check)
  geo.py weather LAT LON UTC_ISO               temperature, humidity, wind, chance of rain (Open-Meteo) and air quality (US AQI) at that hour
"""
import json, math, os, sys, time, csv
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evidence  # raw copies of every response during a game (tools/evidence.py)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UA = {"User-Agent": "jetlagsim-research/0.1 (hide-and-seek simulation)"}
def _setting(key):
    """Environment variable first, then the private local.env file in the project root."""
    if os.environ.get(key):
        return os.environ[key]
    path = os.path.join(ROOT, "local.env")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k == key and v:
                return v
    return None


PROXY = _setting("JLSIM_PROXY")  # optional, e.g. http://user:pass@host:port (env var or local.env)
OVERPASS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.private.coffee/api/interpreter"]


def hav(lat1, lon1, lat2, lon2):
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def fmt(km):
    return f"{km:.2f} km ({km / 1.609344:.2f} mi)"


def _keep(r, via, data=None):
    evidence.record(r.url, r.content, r.status_code, r.headers.get("Date"), r.headers.get("Content-Type"), data=data,
                    via=via)


def get(url, **kw):
    try:
        r = requests.get(url, headers=UA, timeout=40, **kw)
        r.raise_for_status()
        _keep(r, "direct")
        return r
    except requests.RequestException:
        if not PROXY:
            raise
        r = requests.get(url, headers=UA, timeout=60, proxies={"https": PROXY, "http": PROXY}, **kw)
        r.raise_for_status()
        _keep(r, "proxy")
        return r


def cmd_dist(a, b, c, d):
    print(fmt(hav(float(a), float(b), float(c), float(d))))


def cmd_geocode(q):
    r = get("https://nominatim.openstreetmap.org/search", params={"q": q, "format": "jsonv2", "limit": 5, "addressdetails": 0})
    for x in r.json():
        print(f"{float(x['lat']):.6f} {float(x['lon']):.6f}  [{x.get('category')}/{x.get('type')}]  {x['display_name']}")


_NE = {}


def ne(name):
    if name not in _NE:
        from shapely.geometry import shape
        from shapely.strtree import STRtree
        feats = json.load(open(os.path.join(DATA, name + ".geojson")))["features"]
        geoms = [shape(f["geometry"]) for f in feats]
        _NE[name] = (feats, geoms, STRtree(geoms))
    return _NE[name]


def containing(name, lat, lon):
    from shapely.geometry import Point
    feats, geoms, tree = ne(name)
    p = Point(lon, lat)
    for i in tree.query(p):
        if geoms[i].contains(p):
            return feats[i]["properties"]
    return None


def cmd_reverse(lat, lon):
    lat, lon = float(lat), float(lon)
    c = containing("ne_10m_admin_0_countries", lat, lon)
    s = containing("ne_10m_admin_1_states_provinces", lat, lon)
    print("NaturalEarth country:", c and c.get("ADMIN"), "| admin1:", s and s.get("name"), (s or {}).get("type_en"))
    try:
        r = get("https://nominatim.openstreetmap.org/reverse", params={"lat": lat, "lon": lon, "format": "jsonv2", "zoom": 18, "addressdetails": 1, "extratags": 0})
        j = r.json()
        print("OSM:", j.get("display_name"))
        print("OSM address parts:", json.dumps(j.get("address", {}), ensure_ascii=False))
    except Exception as e:
        print("Nominatim unavailable:", e)


_AP = None


def commercial_airports():
    global _AP
    if _AP is None:
        _AP = []
        with open(os.path.join(DATA, "airports.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["scheduled_service"] == "yes" and r["type"] in ("large_airport", "medium_airport") and r["iata_code"]:
                    _AP.append(r)
    return _AP


def cmd_airports(lat, lon, n=5):
    lat, lon = float(lat), float(lon)
    rows = sorted(commercial_airports(), key=lambda r: hav(lat, lon, float(r["latitude_deg"]), float(r["longitude_deg"])))
    for r in rows[: int(n)]:
        print(f"{r['iata_code']} {r['icao_code'] or r['gps_code']:5} {fmt(hav(lat, lon, float(r['latitude_deg']), float(r['longitude_deg'])))}  {r['name']} ({r['municipality']}, {r['iso_country']}) [{r['type']}]")


def overpass(q):
    last = None
    for url in OVERPASS:
        try:
            r = requests.post(url, data={"data": q}, headers=UA, timeout=120)
            if r.status_code == 200 and r.text.lstrip().startswith("{"):
                _keep(r, "direct", data=q)
                return r.json()
            last = r.text[:200]
        except requests.RequestException as e:
            last = str(e)
        time.sleep(1)
    raise SystemExit(f"Overpass failed: {last}")


def cmd_poi(lat, lon, filt, radius_km=5, n=10):
    lat, lon, radius_km = float(lat), float(lon), float(radius_km)
    q = f"[out:json][timeout:90];nwr(around:{int(radius_km * 1000)},{lat},{lon}){filt};out center tags {max(200, int(n) * 5)};"
    els = overpass(q)["elements"]
    out = []
    for e in els:
        la = e.get("lat") or e.get("center", {}).get("lat")
        lo = e.get("lon") or e.get("center", {}).get("lon")
        if la is None:
            continue
        t = e.get("tags", {})
        out.append((hav(lat, lon, la, lo), la, lo, t.get("name:en") or t.get("name") or "(unnamed)", e["type"], e["id"]))
    out.sort()
    print(f"{len(out)} features matching {filt} within {radius_km} km; nearest {min(len(out), int(n))}:")
    for d, la, lo, name, typ, i in out[: int(n)]:
        print(f"  {fmt(d):26} {la:.5f},{lo:.5f}  {name}  (osm {typ}/{i})")


def _nearest_line(name, lat, lon, max_deg=30):
    from shapely.geometry import Point
    from shapely.ops import nearest_points
    feats, geoms, tree = ne(name)
    p = Point(lon, lat)
    best = None
    for i in tree.query(p.buffer(max_deg)):
        g = geoms[i] if name != "ne_10m_admin_0_countries" else geoms[i].boundary
        q = nearest_points(p, g)[1]
        d = hav(lat, lon, q.y, q.x)
        if best is None or d < best[0]:
            best = (d, q.y, q.x, feats[i]["properties"])
    return best


def cmd_coast(lat, lon):
    lat, lon = float(lat), float(lon)
    for deg in (2, 10, 40):
        b = _nearest_line("ne_10m_coastline", lat, lon, deg)
        if b:
            break
    print(f"nearest coastline: {fmt(b[0])} at {b[1]:.4f},{b[2]:.4f}")


def cmd_border(lat, lon):
    from shapely.geometry import Point
    lat, lon = float(lat), float(lon)
    feats, geoms, tree = ne("ne_10m_admin_0_countries")
    home = containing("ne_10m_admin_0_countries", lat, lon)
    p = Point(lon, lat)
    best = None
    for i in tree.query(p.buffer(25)):
        if home and feats[i]["properties"]["ADMIN"] == home["ADMIN"]:
            continue
        for j in tree.query(geoms[i]):
            if feats[j]["properties"]["ADMIN"] != (home or {}).get("ADMIN"):
                continue
            shared = geoms[i].boundary.intersection(geoms[j].boundary)
            if shared.is_empty:
                continue
            from shapely.ops import nearest_points
            q = nearest_points(p, shared)[1]
            d = hav(lat, lon, q.y, q.x)
            if best is None or d < best[0]:
                best = (d, q.y, q.x, feats[i]["properties"]["ADMIN"])
    if best:
        print(f"in {home and home['ADMIN']}; nearest international land border: {fmt(best[0])} (with {best[3]}) at {best[1]:.4f},{best[2]:.4f}")
    else:
        print(f"in {home and home['ADMIN']}; no land border found within ~25 degrees (island/isolated)")


def cmd_elevation(lat, lon):
    r = get("https://api.open-meteo.com/v1/elevation", params={"latitude": lat, "longitude": lon})
    print(f"elevation: {r.json()['elevation'][0]} m")


def cmd_time(iso, lat, lon):
    from datetime import datetime, timezone
    from zoneinfo import ZoneInfo
    from timezonefinder import TimezoneFinder
    tz = TimezoneFinder().timezone_at(lat=float(lat), lng=float(lon))
    dt = datetime.fromisoformat(iso).replace(tzinfo=timezone.utc)
    print(f"{tz}: {dt.astimezone(ZoneInfo(tz)).strftime('%Y-%m-%d %H:%M %Z (UTC%z)')}")


def cmd_circle(lat, lon, r, lat2, lon2):
    d = hav(float(lat), float(lon), float(lat2), float(lon2))
    print(("INSIDE" if d <= float(r) else "OUTSIDE") + f" — distance {fmt(d)}, radius {fmt(float(r))}")


def cmd_weather(lat, lon, iso):
    from datetime import datetime
    day = iso[:10]
    hour = datetime.fromisoformat(iso).strftime("%Y-%m-%dT%H:00")
    w = get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "start_date": day, "end_date": day, "timezone": "GMT",
            "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation_probability"}).json()["hourly"]
    i = w["time"].index(hour)
    a = get("https://air-quality-api.open-meteo.com/v1/air-quality", params={"latitude": lat, "longitude": lon, "start_date": day, "end_date": day, "timezone": "GMT", "hourly": "us_aqi"}).json()["hourly"]
    print(f"{hour}Z  temp {w['temperature_2m'][i]} C | humidity {w['relative_humidity_2m'][i]} % | wind {w['wind_speed_10m'][i]} km/h | chance of rain {w['precipitation_probability'][i]} % | US AQI {a['us_aqi'][a['time'].index(hour)]}")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {"dist", "geocode", "reverse", "airports", "poi", "coast", "border", "elevation", "time", "circle", "weather"}:
        print(__doc__)
        sys.exit(1)
    globals()["cmd_" + sys.argv[1]](*sys.argv[2:])
