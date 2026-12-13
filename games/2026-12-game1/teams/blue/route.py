#!/usr/bin/env python3
"""Walking graph on Anafi OSM ways. route.py LAT LON -> prints nearest graph node and builds dist map; import for functions."""
import json, math, heapq, os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import endgame as E
d = json.load(open(os.path.join(H, "anafi_ways.json")))
nodes = {}; adj = {}
def key(p): return (round(p['lat'], 6), round(p['lon'], 6))
for w in d['elements']:
    g = w.get('geometry', []); hw = w.get('tags', {}).get('highway')
    speed = 3.5 if hw == 'steps' else 4.5
    for a, b in zip(g, g[1:]):
        ka, kb = key(a), key(b)
        L = E.hav(ka[0], ka[1], kb[0], kb[1])
        t = L / (speed * 1000 / 60)  # minutes
        adj.setdefault(ka, []).append((kb, t, L, w['id'])); adj.setdefault(kb, []).append((ka, t, L, w['id']))
def nearest(la, lo):
    return min(adj, key=lambda k: E.hav(la, lo, k[0], k[1]))
def dijkstra(src):
    dist = {src: 0}; pq = [(0, src)]
    while pq:
        dd, u = heapq.heappop(pq)
        if dd > dist[u]: continue
        for v, t, L, wid in adj[u]:
            nd = dd + t
            if nd < dist.get(v, 1e9): dist[v] = nd; heapq.heappush(pq, (nd, v))
    return dist
if __name__ == "__main__":
    la, lo = float(sys.argv[1]), float(sys.argv[2]); s = nearest(la, lo); D = dijkstra(s)
    print("src node", s, "d", round(E.hav(la, lo, *s)))
    for n, (a, b) in {"Chora_SE": (36.3500, 25.7692), "Chora_center": (36.3511, 25.7676), "museum": (36.3515, 25.7677), "Chora_parking": (36.35195, 25.7683), "jn_fuel": (36.3507, 25.7736)}.items():
        k = nearest(a, b); print(n, k, f"{D.get(k, -1):.1f} min (flat)")
