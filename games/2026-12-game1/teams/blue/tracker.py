#!/usr/bin/env python3
"""Team BLUE candidate-region tracker.
constraints.json = list of constraints; each:
  {"type":"radar","lat":..,"lon":..,"km":..,"inside":true/false}
  {"type":"therm","a":[lat,lon],"b":[lat,lon],"hotter":true/false}   # hotter = closer to b than a
  {"type":"closer_than_km_to","note":"..."}  (free-text, not auto-evaluated)
Usage: tracker.py summary            -> surviving land share by country + surviving airports by country
       tracker.py test LAT LON ...   -> test points
       tracker.py bearing LAT1 LON1 LAT2 LON2
"""
import json, math, sys, os, csv
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
R = 6371.0088
def hav(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp, dl = p2 - p1, np.radians(np.asarray(lon2) - lon1)
    a = np.sin(dp/2)**2 + np.cos(p1)*np.cos(p2)*np.sin(dl/2)**2
    return 2*R*np.arcsin(np.sqrt(a))
def bearing(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2); dl = math.radians(lon2-lon1)
    x = math.sin(dl)*math.cos(p2); y = math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl)
    return (math.degrees(math.atan2(x, y))+360) % 360
def load():
    p = os.path.join(HERE, "constraints.json")
    return json.load(open(p)) if os.path.exists(p) else []
def ok(lat, lon, cons):
    lat = np.asarray(lat, float); lon = np.asarray(lon, float)
    m = np.ones(lat.shape, bool)
    for c in cons:
        t = c["type"]
        if t == "radar":
            d = hav(c["lat"], c["lon"], lat, lon)
            m &= (d <= c["km"]) if c["inside"] else (d > c["km"])
        elif t == "therm":
            da = hav(c["a"][0], c["a"][1], lat, lon); db = hav(c["b"][0], c["b"][1], lat, lon)
            m &= (db < da) if c["hotter"] else (db > da)
        elif t == "lon_range":
            m &= (lon >= c["min"]) & (lon <= c["max"])
        elif t == "lat_range":
            m &= (lat >= c["min"]) & (lat <= c["max"])
    return m
def summary(step=0.5):
    from shapely.geometry import shape
    from shapely import contains_xy
    from shapely.strtree import STRtree
    cons = load()
    gj = json.load(open(os.path.join(ROOT, "data", "ne_10m_admin_0_countries.geojson")))
    geoms, names = [], []
    for f in gj["features"]:
        geoms.append(shape(f["geometry"])); names.append(f["properties"].get("NAME_EN") or f["properties"].get("NAME"))
    lats = np.arange(-60+step/2, 84, step); lons = np.arange(-180+step/2, 180, step)
    LA, LO = np.meshgrid(lats, lons, indexing="ij"); LA = LA.ravel(); LO = LO.ravel()
    keep = ok(LA, LO, cons)
    w = np.cos(np.radians(LA))
    tot = {}; surv = {}
    for g, n in zip(geoms, names):
        minx, miny, maxx, maxy = g.bounds
        sel = (LO >= minx) & (LO <= maxx) & (LA >= miny) & (LA <= maxy)
        idx = np.where(sel)[0]
        if len(idx) == 0: continue
        inside = contains_xy(g, LO[idx], LA[idx])
        ii = idx[inside]
        tot[n] = w[ii].sum(); surv[n] = w[ii][keep[ii]].sum()
    T = sum(tot.values()); S = sum(surv.values())
    print(f"surviving land share: {S/T*100:.1f}%  ({len(cons)} constraints)")
    rows = sorted(((surv[n], n, surv[n]/tot[n] if tot[n] else 0) for n in surv if surv[n] > 0), reverse=True)
    print("countries with surviving land (share of that country):")
    print(", ".join(f"{n} {fr*100:.0f}%" for s, n, fr in rows))
    # airports
    ap = []
    with open(os.path.join(ROOT, "data", "airports.csv"), newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["type"] in ("large_airport",) and r["scheduled_service"] == "yes":
                ap.append((float(r["latitude_deg"]), float(r["longitude_deg"]), r["iata_code"], r["iso_country"], r["municipality"]))
    a = np.array([[x[0], x[1]] for x in ap])
    k = ok(a[:, 0], a[:, 1], cons)
    by = {}
    for x, kk in zip(ap, k):
        if kk: by.setdefault(x[3], []).append(x[2] or x[4])
    print(f"surviving LARGE airports: {int(k.sum())}/{len(ap)}")
    for c in sorted(by, key=lambda c: -len(by[c])):
        print(f"  {c}: {' '.join(by[c][:25])}")
if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit()
    cmd = sys.argv[1]
    if cmd == "summary": summary(float(sys.argv[2]) if len(sys.argv) > 2 else 0.5)
    elif cmd == "test":
        cons = load(); v = list(map(float, sys.argv[2:]))
        for i in range(0, len(v), 2): print(v[i], v[i+1], bool(ok(v[i], v[i+1], cons)))
    elif cmd == "bearing": print(bearing(*map(float, sys.argv[2:6])), float(hav(*map(float, sys.argv[2:6]))))
