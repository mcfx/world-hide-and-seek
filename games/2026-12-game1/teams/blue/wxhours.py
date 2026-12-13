#!/usr/bin/env python3
"""wxhours.py DAY H1 H2 pointsfile -> table per point of rain/hum/aqi for hours H1..H2 (Open-Meteo, same source as geo.py)"""
import sys, requests, json
day, h1, h2, pf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
pts = [l.split() for l in open(pf) if l.strip() and not l.startswith("#")]
la = ",".join(p[1] for p in pts); lo = ",".join(p[2] for p in pts)
w = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": la, "longitude": lo, "start_date": day, "end_date": day, "timezone": "GMT",
    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation_probability"}, timeout=90).json()
a = requests.get("https://air-quality-api.open-meteo.com/v1/air-quality", params={"latitude": la, "longitude": lo, "start_date": day, "end_date": day, "timezone": "GMT", "hourly": "us_aqi"}, timeout=90).json()
if isinstance(w, dict): w = [w]
if isinstance(a, dict): a = [a]
out = {}
for p, ww, aa in zip(pts, w, a):
    h = ww["hourly"]; q = aa["hourly"]; d = {}
    for H in range(h1, h2 + 1):
        t = f"{day}T{H:02d}:00"; i = h["time"].index(t); k = q["time"].index(t)
        d[H] = dict(T=h["temperature_2m"][i], H=h["relative_humidity_2m"][i], W=h["wind_speed_10m"][i], R=h["precipitation_probability"][i], A=q["us_aqi"][k])
    out[p[0]] = d
json.dump(out, open(pf + f".{day}.{h1}-{h2}.json", "w"))
for var in ("R", "H", "A"):
    print(f"== {var}  hours {h1}..{h2}")
    for n, d in out.items(): print(f"{n:22s} " + " ".join(f"{d[H][var]:>4}" for H in range(h1, h2 + 1)))
