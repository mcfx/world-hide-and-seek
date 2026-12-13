#!/usr/bin/env python3
"""Evaluate weather over a lat/lon grid restricted to land + geometric constraints.
usage: wxgrid.py UTC_ISO LATMIN LATMAX LONMIN LONMAX STEP  -> prints points with temp/hum/wind/rain"""
import sys, os, json, requests, numpy as np
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracker
from shapely.geometry import shape
from shapely import contains_xy
from shapely.ops import unary_union
iso, a, b, c, d, st = sys.argv[1], *map(float, sys.argv[2:7])
day = iso[:10]; hour = datetime.fromisoformat(iso).strftime("%Y-%m-%dT%H:00")
gj = json.load(open(os.path.join(tracker.ROOT, "data", "ne_10m_land.geojson")))
land = unary_union([shape(f["geometry"]) for f in gj["features"]])
lats = np.arange(a, b + 1e-9, st); lons = np.arange(c, d + 1e-9, st)
LA, LO = np.meshgrid(lats, lons, indexing="ij"); LA = LA.ravel(); LO = LO.ravel()
m = contains_xy(land, LO, LA) & tracker.ok(LA, LO, tracker.load())
LA, LO = LA[m], LO[m]
print(f"# {len(LA)} points", file=sys.stderr)
for i in range(0, len(LA), 100):
    la = ",".join(f"{x:.3f}" for x in LA[i:i+100]); lo = ",".join(f"{x:.3f}" for x in LO[i:i+100])
    import time
    for attempt in range(6):
        w = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": la, "longitude": lo, "start_date": day, "end_date": day, "timezone": "GMT",
            "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation_probability"}, timeout=90).json()
        if isinstance(w, list) or "hourly" in w: break
        print("# retry", w, file=sys.stderr); time.sleep(20)
    if isinstance(w, dict): w = [w]
    for x, y, ww in zip(LA[i:i+100], LO[i:i+100], w):
        h = ww["hourly"]; j = h["time"].index(hour)
        print(f"{x:.2f} {y:.2f} {h['temperature_2m'][j]} {h['relative_humidity_2m'][j]} {h['wind_speed_10m'][j]} {h['precipitation_probability'][j]}")
