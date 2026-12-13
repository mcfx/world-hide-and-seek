#!/usr/bin/env python3
"""Endgame planner for Anafi. Candidate points = mapped ways sampled (anafi_pts.json: lat,lon,len,wayid,hw,name,elev).
constraints in endgame_cons.json: list of {"type":"radar","lat","lon","m","inside"} | {"type":"elev","ref":E,"closer":bool}
 | {"type":"bbox"...} | {"type":"excl_ways","ids":[...]} | {"type":"only_ways","ids":[...]} | {"type":"surface","allow":[...]}
usage: endgame.py status | endgame.py eval LAT LON [ELEV]  (evaluate radar/elev splits from that spot)"""
import json, math, sys, os
H = os.path.dirname(os.path.abspath(__file__))
pts = json.load(open(os.path.join(H, "anafi_pts.json")))
def hav(a, b, c, e):
    R = 6371008.8; p1, p2 = math.radians(a), math.radians(c); dp = p2 - p1; dl = math.radians(e - b)
    x = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2; return 2*R*math.asin(math.sqrt(x))
def cons():
    p = os.path.join(H, "endgame_cons.json"); return json.load(open(p)) if os.path.exists(p) else []
def ok(p, C):
    for c in C:
        t = c["type"]
        if t == "radar":
            d = hav(c["lat"], c["lon"], p[0], p[1])
            if (d <= c["m"]) != c["inside"]: return False
        elif t == "elev":
            if (p[6] < c["ref"]) != c["closer"]: return False
        elif t == "excl_ways" and p[3] in c["ids"]: return False
        elif t == "only_ways" and p[3] not in c["ids"]: return False
        elif t == "hw_allow" and p[4] not in c["allow"]: return False
    return True
def alive():
    C = cons(); return [p for p in pts if ok(p, C)]
if __name__ == "__main__":
    A = alive(); tot = sum(p[2] for p in A)
    if sys.argv[1] == "status":
        print(f"alive length {tot:.0f} m, {len(A)} pts")
        by = {}
        for p in A: by[(p[3], p[4], p[5])] = by.get((p[3], p[4], p[5]), 0) + p[2]
        for k, v in sorted(by.items(), key=lambda x: -x[1])[:25]: print(f"  way {k[0]} {k[1]} {k[2]} {v:.0f} m")
        lats = [p[0] for p in A]; lons = [p[1] for p in A]
        if A: print("bbox", min(lats), max(lats), min(lons), max(lons), "elev", min(p[6] for p in A), max(p[6] for p in A))
    elif sys.argv[1] == "eval":
        la, lo = float(sys.argv[2]), float(sys.argv[3])
        for name, r in (("1/4mi", 402.34), ("1/2mi", 804.67), ("1mi", 1609.34)):
            ins = sum(p[2] for p in A if hav(la, lo, p[0], p[1]) <= r)
            print(f"radar {name}: inside {ins/tot*100:.0f}%")
        if len(sys.argv) > 4:
            E = float(sys.argv[4]); lo_ = sum(p[2] for p in A if p[6] < E)
            print(f"sea level from elev {E}: closer(lower) {lo_/tot*100:.0f}%")
        es = sorted((p[6], p[2]) for p in A); acc = 0
        for e, w in es:
            acc += w
            if acc >= tot/2: print("median elev", e); break
