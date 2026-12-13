#!/usr/bin/env python3
"""Batch weather (same Open-Meteo source/hour-floor as tools/geo.py weather).
usage: wx.py UTC_ISO  [pointsfile]   points file lines: name lat lon"""
import sys, requests, os
from datetime import datetime
iso = sys.argv[1]; day = iso[:10]; hour = datetime.fromisoformat(iso).strftime("%Y-%m-%dT%H:00")
pf = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "points.txt")
pts = [l.split() for l in open(pf) if l.strip() and not l.startswith("#")]
out = []
for i in range(0, len(pts), 50):
    ch = pts[i:i+50]
    la = ",".join(p[1] for p in ch); lo = ",".join(p[2] for p in ch)
    w = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": la, "longitude": lo, "start_date": day, "end_date": day, "timezone": "GMT",
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation_probability"}, timeout=60).json()
    a = requests.get("https://air-quality-api.open-meteo.com/v1/air-quality", params={"latitude": la, "longitude": lo, "start_date": day, "end_date": day, "timezone": "GMT", "hourly": "us_aqi"}, timeout=60).json()
    if isinstance(w, dict): w = [w]
    if isinstance(a, dict): a = [a]
    for p, ww, aa in zip(ch, w, a):
        h = ww["hourly"]; j = h["time"].index(hour); q = aa["hourly"]; k = q["time"].index(hour)
        out.append((p[0], h["temperature_2m"][j], h["relative_humidity_2m"][j], h["wind_speed_10m"][j], h["precipitation_probability"][j], q["us_aqi"][k]))
print(f"{hour}Z   name  temp  hum  wind  rain  aqi")
for o in out: print(f"{o[0]:16s} {o[1]:6} {o[2]:4} {o[3]:6} {o[4]:4} {o[5]}")
