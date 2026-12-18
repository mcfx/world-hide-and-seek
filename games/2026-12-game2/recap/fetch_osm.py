#!/usr/bin/env python3
"""Download the OpenStreetMap extracts the game-2 recap map uses into osm/ (run once; maps.py reads the cache).

Data (c) OpenStreetMap contributors, ODbL 1.0. Overpass mirrors: maps.mail.ru first, then private.coffee.
"""
import json, os, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "osm")
MIRRORS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.private.coffee/api/interpreter"]
UA = {"User-Agent": "jetlagsim-recap/0.1 (map drawing)"}

S, W, N, E = 38.700, -9.147, 38.727, -9.113          # map frame plus a margin
PS, PW, PN, PE = 38.690, -9.165, 38.740, -9.100      # wider box for the Matching (Voronoi) features
QUERIES = {
    "ways": f"[out:json][timeout:180];way[highway]({S},{W},{N},{E});out tags geom;",
    "coast": f"[out:json][timeout:120];way[natural=coastline]({S - .01},{W - .02},{N},{E + .02});out geom;",
    "tram": f"[out:json][timeout:120];way[railway=tram]({S},{W},{N},{E});out tags geom;",
    "bus734": "[out:json][timeout:120];relation[route=bus][ref=734](38.70,-9.15,38.74,-9.11);out geom;",
    "pois": (f"[out:json][timeout:120];(nwr[tourism=museum]({PS},{PW},{PN},{PE});nwr[amenity=library]({PS},{PW},{PN},{PE});"
             f"nwr[amenity=hospital]({PS - .02},{PW - .03},{PN + .02},{PE + .02}););out center tags;"),
}


def overpass(q):
    last = None
    for attempt in range(4):
        for url in MIRRORS:
            try:
                r = requests.post(url, data={"data": q}, headers=UA, timeout=200)
                if r.status_code == 200 and r.text.lstrip().startswith("{"):
                    return r.json()
                last = f"{url}: HTTP {r.status_code} {r.text[:120]!r}"
            except requests.RequestException as e:
                last = f"{url}: {e}"
            print("  retry:", last, file=sys.stderr)
            time.sleep(3 + 5 * attempt)
    raise SystemExit(f"Overpass failed: {last}")


def slim(el):
    """Keep only what the map needs (ids, a few tags, geometry) to keep the cache small."""
    keep_tags = {"highway", "name", "footway", "railway", "ref", "from", "to", "name:pt", "tourism", "amenity", "natural",
                 "service", "area", "tunnel", "layer"}
    out = {"type": el["type"], "id": el["id"]}
    if "tags" in el:
        out["tags"] = {k: v for k, v in el["tags"].items() if k in keep_tags}
    for k in ("lat", "lon", "center"):
        if k in el:
            out[k] = el[k]
    if "geometry" in el:
        out["geometry"] = [{"lat": round(p["lat"], 7), "lon": round(p["lon"], 7)} for p in el["geometry"] if p]
    if "members" in el:
        out["members"] = [{"type": m["type"], "role": m.get("role", ""), "geometry": [
            {"lat": round(p["lat"], 7), "lon": round(p["lon"], 7)} for p in m.get("geometry", []) if p]}
            for m in el["members"] if m["type"] == "way"]
    return out


def elevation_grid():
    """Open-Meteo DEM elevations (the game's elevation source) on a 50 m grid within 850 m of the zone icon -> elev.json."""
    import math
    lat0, lon0 = 38.7150467, -9.1287442
    dlat, dlon = 50 / 111195, 50 / (111195 * math.cos(math.radians(lat0)))
    pts = []
    for i in range(-18, 19):
        for j in range(-18, 19):
            if (i * 50) ** 2 + (j * 50) ** 2 <= 850 ** 2:
                pts.append((round(lat0 + i * dlat, 6), round(lon0 + j * dlon, 6)))
    out = []
    for k in range(0, len(pts), 100):
        chunk = pts[k:k + 100]
        for attempt in range(6):
            r = requests.get("https://api.open-meteo.com/v1/elevation", headers=UA, timeout=60, params={
                "latitude": ",".join(str(p[0]) for p in chunk), "longitude": ",".join(str(p[1]) for p in chunk)})
            if r.status_code != 429:
                break
            print("  rate-limited, waiting", file=sys.stderr)
            time.sleep(70)
        r.raise_for_status()
        out += [[la, lo, el] for (la, lo), el in zip(chunk, r.json()["elevation"])]
        time.sleep(1)
    json.dump({"source": "Open-Meteo elevation API (Copernicus DEM 90 m)", "step_m": 50, "points": out},
              open(os.path.join(HERE, "elev.json"), "w"))
    print(f"  {len(out)} elevation points")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    want = sys.argv[1:] or list(QUERIES) + ["elev"]
    for name in want:
        if name == "elev":
            print("fetching elevation grid")
            elevation_grid()
            continue
        print("fetching", name)
        data = overpass(QUERIES[name])
        els = [slim(e) for e in data["elements"]]
        json.dump({"query": QUERIES[name], "osm3s": data.get("osm3s", {}), "elements": els},
                  open(os.path.join(OUT, f"{name}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
        print(f"  {len(els)} elements")
        time.sleep(2)
