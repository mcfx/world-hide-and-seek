#!/usr/bin/env python3
"""Weather questions with "phone app" readings: each side gets the Open-Meteo value interpolated to the asking minute,
plus its own random error, rounded to whole units. Seekers learn only rough information from close comparisons.

Usage:
  weather_q.py seekers Q VAR LAT LON UTC   GM: the seekers' reading for question Q at their position (public)
  weather_q.py hider   Q VAR LAT LON UTC   hider: its own reading at its true position, and the answer (secret)
  weather_q.py log                         referee: every draw with true value, error and reading (audit)

  Q    question number, e.g. 7
  VAR  temperature | humidity | wind | rain | aqi
  UTC  the asking moment, e.g. 2026-12-10T09:52Z

Reading = round(true + sigma * z), clipped to the variable's range. true = linear interpolation between the two hourly
Open-Meteo values around the asking minute (temperature 2 m, relative humidity, wind speed 10 m, precipitation
probability, US AQI). sigma: temperature 1 C, humidity 5 %, wind 3 km/h, rain 10 points, AQI 10 % of the value (at
least 1). z is a standard normal draw, made once per question and side and stored in run/referee/weather_draws.json,
so asking the tool again gives the same error. Nobody but the referee reads that file or the log (it holds the hider's
position). Equal readings: the hider chooses the answer.
"""
import json, math, os, secrets, sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
STATE = os.environ.get("JLSIM_WEATHER_STATE") or os.path.join(ROOT, "run", "referee", "weather_draws.json")

VARS = {  # name: (Open-Meteo hourly field, unit, sigma(true), lower, upper)
    "temperature": ("temperature_2m", "°C", lambda v: 1.0, -90, 60),
    "humidity": ("relative_humidity_2m", "%", lambda v: 5.0, 0, 100),
    "wind": ("wind_speed_10m", "km/h", lambda v: 3.0, 0, None),
    "rain": ("precipitation_probability", "% chance of rain", lambda v: 10.0, 0, 100),
    "aqi": ("us_aqi", "US AQI", lambda v: max(1.0, 0.1 * v), 0, None),
}


def when(s):
    t = datetime.fromisoformat(s.rstrip("Zz"))
    return t.replace(tzinfo=timezone.utc) if t.tzinfo is None else t.astimezone(timezone.utc)


def true_value(var, lat, lon, t):
    import geo  # tools/geo.py: same HTTP helper, proxy fallback and evidence archive
    field = VARS[var][0]
    h0 = t.replace(minute=0, second=0, microsecond=0)
    h1 = h0 + timedelta(hours=1)
    url = ("https://air-quality-api.open-meteo.com/v1/air-quality" if var == "aqi"
           else "https://api.open-meteo.com/v1/forecast")
    hourly = geo.get(url, params={"latitude": lat, "longitude": lon, "timezone": "GMT", "hourly": field,
                                  "start_date": h0.strftime("%Y-%m-%d"), "end_date": h1.strftime("%Y-%m-%d")}).json()["hourly"]
    vals = dict(zip(hourly["time"], hourly[field]))
    v0, v1 = vals.get(h0.strftime("%Y-%m-%dT%H:00")), vals.get(h1.strftime("%Y-%m-%dT%H:00"))
    if v0 is None or v1 is None:
        sys.exit(f"no Open-Meteo {field} value around {t:%Y-%m-%dT%H:%MZ} at {lat},{lon}")
    f = (t - h0).total_seconds() / 3600
    return v0 + (v1 - v0) * f


def reading(var, true, z):
    _, _, sigma, lo, hi = VARS[var]
    x = true + sigma(true) * z
    x = max(lo, x) if lo is not None else x
    x = min(hi, x) if hi is not None else x
    return int(math.floor(x + 0.5))


def load():
    return json.load(open(STATE)) if os.path.exists(STATE) else {}


def save(st):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(st, open(STATE, "w"), indent=1, ensure_ascii=False)


def draw(side, q, var, lat, lon, utc):
    if var not in VARS:
        sys.exit(f"VAR must be one of {', '.join(VARS)}")
    if not os.path.isdir(os.path.dirname(STATE)):
        sys.exit("no run/referee/ folder: start a game with tools/new_game.py first")
    st = load()
    entry = st.setdefault(f"Q{q}", {"var": var})
    if entry["var"] != var:
        sys.exit(f"Q{q} is a {entry['var']} question")
    t = when(utc)
    true = true_value(var, float(lat), float(lon), t)
    old = entry.get(side)
    z = old["z"] if old else secrets.SystemRandom().gauss(0.0, 1.0)  # one error per question and side
    rec = {"lat": float(lat), "lon": float(lon), "utc": f"{t:%Y-%m-%dT%H:%M}Z", "true": round(true, 2), "z": z,
           "reading": reading(var, true, z), "drawn": old["drawn"] if old else datetime.now(timezone.utc).isoformat()}
    if old:
        rec["calls"] = old.get("calls", 1) + 1
    entry[side] = rec
    save(st)
    return entry, rec


def cmd_seekers(q, var, lat, lon, utc):
    _, rec = draw("seekers", q, var, lat, lon, utc)
    print(f"Q{q} {var}: the seekers' app reading at {rec['utc']} is {rec['reading']} {VARS[var][1]}")


def cmd_hider(q, var, lat, lon, utc):
    st = load()
    if "seekers" not in st.get(f"Q{q}", {}):
        sys.exit(f"Q{q}: the seekers' reading has not been drawn yet (the GM runs `weather_q.py seekers` first)")
    entry, rec = draw("hider", q, var, lat, lon, utc)
    s, h = entry["seekers"]["reading"], rec["reading"]
    verdict = "HIGHER" if h > s else "LOWER" if h < s else "EQUAL: you choose HIGHER or LOWER"
    print(f"Q{q} {var}: your app reading {h} {VARS[var][1]}; seekers' reading {s} -> yours is {verdict}")


def cmd_log():
    for q, e in load().items():
        for side in ("seekers", "hider"):
            r = e.get(side)
            if r:
                print(f"{q} {e['var']:11} {side:7} {r['utc']} {r['lat']:.5f},{r['lon']:.5f}  true {r['true']:7.2f}  "
                      f"z {r['z']:+.2f}  reading {r['reading']}" + (f"  (called {r['calls']}x)" if r.get("calls") else ""))


if __name__ == "__main__":
    cmds = {"seekers": cmd_seekers, "hider": cmd_hider, "log": cmd_log}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(1)
    cmds[sys.argv[1]](*sys.argv[2:])
