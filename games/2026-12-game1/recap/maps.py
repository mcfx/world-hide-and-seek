"""Build the three inline SVG maps for the game-1 recap (writes maps.json next to this file).

Needs data/ne_10m_land.geojson (run tools/fetch_data.py) and the OSM extracts in osm/ (ODbL, (c) OpenStreetMap contributors)."""
import json, math, os, sys
from shapely.geometry import LineString, Polygon, MultiPolygon, box, shape, Point
from shapely.ops import linemerge, polygonize, unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))


def hav(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


class Proj:
    def __init__(self, lat0, lat1, lon0, lon1, width):
        self.lat0, self.lat1, self.lon0, self.lon1 = lat0, lat1, lon0, lon1
        self.c = math.cos(math.radians((lat0 + lat1) / 2))
        self.k = width / ((lon1 - lon0) * self.c)
        self.w = width
        self.h = (lat1 - lat0) * self.k

    def xy(self, lat, lon):
        return ((lon - self.lon0) * self.c * self.k, (self.lat1 - lat) * self.k)

    def path(self, geom, prec=1):
        out = []
        polys = [geom] if geom.geom_type == "Polygon" else list(getattr(geom, "geoms", []))
        for p in polys:
            if p.geom_type != "Polygon":
                continue
            for ring in [p.exterior, *p.interiors]:
                pts = [self.xy(y, x) for x, y in ring.coords]
                out.append("M" + "L".join(f"{x:.{prec}f},{y:.{prec}f}" for x, y in pts) + "Z")
        return "".join(out)

    def line(self, latlons, prec=1):
        pts = [self.xy(a, b) for a, b in latlons]
        return "M" + "L".join(f"{x:.{prec}f},{y:.{prec}f}" for x, y in pts)

    def circle_r(self, lat, lon, km):
        # radius in px for a small circle (equirectangular local scale)
        return km / 111.195 * self.k


P = dict(
    STP=(51.5319, -0.1263), LGW=(51.1481, -0.1903), LHR=(51.4700, -0.4543), MUC=(48.3538, 11.7861),
    ATH=(37.9364, 23.9445), JTR=(36.3992, 25.4793), ATN=(36.3866, 25.4293), HER=(35.3397, 25.1803),
    ANF=(36.3438, 25.7687),
)

land_all = [shape(f["geometry"]) for f in json.load(open(f"{ROOT}/data/ne_10m_land.geojson"))["features"]]


def clipped_land(bb, tol):
    clip = box(*bb)
    parts = []
    for g in land_all:
        if g.intersects(clip):
            parts.append(g.intersection(clip).simplify(tol, preserve_topology=True))
    return unary_union(parts)


out = {}

# ---- Map 1: Europe overview -------------------------------------------------
pr = Proj(34.2, 53.6, -4.0, 29.5, 760)
land = clipped_land((-4.0, 34.2, 29.5, 53.6), 0.03)
red = [P["STP"], P["LGW"], P["ATH"], P["JTR"], P["ANF"]]
blue = [P["STP"], P["LHR"], P["MUC"], P["ATH"], P["JTR"], P["ATH"], P["HER"], P["ATH"], P["JTR"], P["ANF"]]
labels = [("伦敦", P["STP"], 8, -8, "start"), ("慕尼黑", P["MUC"], 8, -6, "start"), ("雅典", P["ATH"], -8, -8, "end"),
          ("伊拉克利翁", P["HER"], -6, 16, "end"), ("阿纳菲", P["ANF"], 8, 4, "start")]
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="欧洲总览：红队与蓝队的路线">',
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="sea"/>',
       f'<path class="land" d="{pr.path(land)}"/>',
       f'<path class="route blue" d="{pr.line(blue)}"/>',
       f'<path class="route red" d="{pr.line(red)}"/>']
for name, (la, lo), dx, dy, anc in labels:
    x, y = pr.xy(la, lo)
    svg.append(f'<circle class="city" cx="{x:.1f}" cy="{y:.1f}" r="3.2"/><text class="lbl" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{name}</text>')
x0, y0 = pr.xy(38.4, 22.4); x1, y1 = pr.xy(34.9, 27.0)
svg.append(f'<rect class="inset" x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}"/>')
svg.append("</svg>")
out["europe"] = "".join(svg)

# ---- Map 2: Aegean inset ---------------------------------------------------
pr = Proj(34.9, 38.4, 22.4, 27.0, 760)
land = clipped_land((22.4, 34.9, 27.0, 38.4), 0.004)
red = [P["ATH"], P["JTR"], P["ATN"], P["ANF"]]
blue_legs = [[P["ATH"], P["JTR"]], [P["JTR"], P["ATH"]], [P["ATH"], P["HER"]], [P["HER"], P["ATH"]], [P["ATH"], P["JTR"]], [P["JTR"], P["ATN"], P["ANF"]]]
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="爱琴海：圣托里尼、阿纳菲与克里特之间的往返">',
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="sea"/>',
       f'<path class="land" d="{pr.path(land)}"/>']
# offset blue repeated legs slightly so they read as separate trips
for i, leg in enumerate(blue_legs):
    off = (i - 2.5) * 0.012
    svg.append(f'<path class="route blue thin" d="{pr.line([(a + off, b + off) for a, b in leg])}"/>')
svg.append(f'<path class="route red" d="{pr.line(red)}"/>')
for name, key, dx, dy, anc in [("雅典", "ATH", -8, -8, "end"), ("圣托里尼机场", "JTR", -8, -10, "end"), ("Athinios 港", "ATN", -8, 16, "end"),
                               ("阿纳菲", "ANF", 9, 4, "start"), ("伊拉克利翁", "HER", 0, 18, "middle")]:
    x, y = pr.xy(*P[key])
    svg.append(f'<circle class="city" cx="{x:.1f}" cy="{y:.1f}" r="3.4"/><text class="lbl" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{name}</text>')
# radar rings from the questions that pinned the island
for (c, km, txt) in [(P["ATH"], 160.934, "Q9 100 英里 · 否"), (P["JTR"], 16.093, "Q10 · 否"), (P["JTR"], 40.234, "Q13 25 英里 · 是")]:
    x, y = pr.xy(*c); r = pr.circle_r(*c, km)
    svg.append(f'<circle class="ring" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
    lx, ly = (x, y + r - 6) if km > 100 else (x + r * 0.72, y - r * 0.72)
    svg.append(f'<text class="ringlbl" x="{lx:.1f}" y="{ly:.1f}" text-anchor="{'middle' if km > 100 else 'start'}">{txt}</text>')
svg.append("</svg>")
out["aegean"] = "".join(svg)

# ---- Map 3: Anafi hiding zone -------------------------------------------------
lat0, lat1, lon0, lon1 = 36.3405, 36.3560, 25.7590, 25.7800
pr = Proj(lat0, lat1, lon0, lon1, 760)
coast = json.load(open(f"{HERE}/osm/coast.json"))["elements"]
lines = [LineString([(p["lon"], p["lat"]) for p in e["geometry"]]) for e in coast]
island = max(polygonize(linemerge(lines)), key=lambda p: p.area)
island_c = island.intersection(box(lon0 - 0.01, lat0 - 0.01, lon1 + 0.01, lat1 + 0.01))
ways = json.load(open(f"{HERE}/osm/anafi_ways.json"))["elements"]
road_cls = {"tertiary": "rd major", "unclassified": "rd major", "residential": "rd minor", "service": "rd minor", "track": "rd minor",
            "pedestrian": "rd lane", "footway": "rd lane", "path": "rd path", "steps": "rd steps"}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="阿纳菲藏身区：问题范围、蓝队搜索路线与红队藏身点">',
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="sea"/>',
       f'<path class="land" d="{pr.path(island_c, 1)}"/>']
for cls in ["rd path", "rd minor", "rd major", "rd lane", "rd steps"]:
    ds = []
    for e in ways:
        if e["type"] != "way" or road_cls.get(e.get("tags", {}).get("highway")) != cls:
            continue
        ds.append(pr.line([(p["lat"], p["lon"]) for p in e["geometry"]]))
    svg.append(f'<path class="{cls}" d="{"".join(ds)}"/>')
TERM = (36.3437518, 25.7687421)
SPOT = (36.3511902, 25.7674161)
tx, ty = pr.xy(*TERM)
svg.append(f'<circle class="zone" cx="{tx:.1f}" cy="{ty:.1f}" r="{pr.circle_r(*TERM, 1.2075):.1f}"/>')
# question rings
q = [((36.3434, 25.7696), 0.8047, "Q14 · ½ 英里 · 否"), ((36.3481, 25.7698), 0.4023, "Q16 · ¼ 英里 · 否")]
for c, km, txt in q:
    x, y = pr.xy(*c); r = pr.circle_r(*c, km)
    svg.append(f'<circle class="qring" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
mus, ask18 = (36.35148, 25.76765), (36.350826, 25.767442)
mx, my = pr.xy(*mus); r18 = pr.circle_r(*mus, hav(mus, ask18))
svg.append(f'<circle class="qring q18" cx="{mx:.1f}" cy="{my:.1f}" r="{r18:.1f}"/>')
# Q17: boundary = circle around Santorini airport through the asking point (locally a straight line)
jtr, ask17 = P["JTR"], (36.350053, 25.766886)
R = hav(jtr, ask17)
arc = []
for t in range(-40, 41):
    ang = math.radians(t * 0.08) + math.atan2((ask17[0] - jtr[0]), (ask17[1] - jtr[1]) * math.cos(math.radians(36.37)))
    dlat = R / 111.195 * math.sin(ang)
    dlon = R / (111.195 * math.cos(math.radians(36.37))) * math.cos(ang)
    arc.append((jtr[0] + dlat, jtr[1] + dlon))
arc = [p for p in arc if lat0 < p[0] < lat1]
svg.append(f'<path class="qline" d="{pr.line(arc)}"/>')
# blue endgame walk
walk = [(36.3434, 25.7696), (36.3442, 25.7705), (36.3475, 25.7702), (36.3467, 25.7724), (36.3473, 25.7706), (36.3480, 25.7700),
        (36.3481, 25.7698), (36.3486, 25.7695), (36.3487, 25.7694), (36.3493, 25.7687), (36.3500, 25.7699), (36.3500, 25.7691),
        (36.3503, 25.7689), (36.3504, 25.7692), (36.3505, 25.7688), (36.3504, 25.7684), (36.3500, 25.7675), (36.3494, 25.7673),
        (36.3496, 25.7670), (36.3500, 25.7669), (36.350053, 25.766886), (36.35035, 25.76711), (36.35054, 25.76728),
        (36.35074, 25.76739), (36.350826, 25.767442), (36.351189, 25.767227), SPOT]
svg.append(f'<path class="walk" d="{pr.line(walk)}"/>')
for c, txt, dx, dy, anc in [((36.3434, 25.7696), "12:01 下船", 10, 14, "start"), ((36.3481, 25.7698), "Q16 12:53", 10, 4, "start"),
                            ((36.350053, 25.766886), "Q17 13:24", -10, 14, "end"), ((36.350826, 25.767442), "Q18 13:30", 10, 14, "start")]:
    x, y = pr.xy(*c)
    svg.append(f'<circle class="ask" cx="{x:.1f}" cy="{y:.1f}" r="4"/><text class="lbl small" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{txt}</text>')
# red positions over time
for c, txt, dx, dy, anc in [((36.34966, 25.76695), "原定藏点", 10, 14, "start")]:
    x, y = pr.xy(*c)
    svg.append(f'<circle class="redold" cx="{x:.1f}" cy="{y:.1f}" r="4.5"/><text class="lbl small red" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{txt}</text>')
sx, sy = pr.xy(*SPOT)
svg.append(f'<circle class="spot" cx="{sx:.1f}" cy="{sy:.1f}" r="7"/><text class="lbl red strong" x="{sx - 12:.1f}" y="{sy - 10:.1f}" text-anchor="end">13:33 找到</text>')
svg.append(f'<rect class="term" x="{tx - 5:.1f}" y="{ty - 5:.1f}" width="10" height="10"/><text class="lbl" x="{tx - 10:.1f}" y="{ty + 18:.1f}" text-anchor="end">阿纳菲港 · 藏身区中心</text>')
svg.append(f'<circle class="mus" cx="{mx:.1f}" cy="{my:.1f}" r="3"/><text class="lbl small" x="{mx + 9:.1f}" y="{my - 6:.1f}">考古陈列馆</text>')
for name, c in [("Chora", (36.3532, 25.7712)), ("Klisidi", (36.3447, 25.7772))]:
    x, y = pr.xy(*c)
    svg.append(f'<text class="place" x="{x:.1f}" y="{y:.1f}">{name}</text>')
# scale bar 500 m
bx, by = 24, pr.h - 22
L = pr.circle_r(0, 0, 0.5)
svg.append(f'<path class="scale" d="M{bx},{by}h{L:.1f}"/><text class="lbl small" x="{bx}" y="{by - 7}">500 m</text>')
svg.append("</svg>")
out["anafi"] = "".join(svg)

stats = dict(
    spot_from_terminal_m=round(hav(TERM, SPOT) * 1000),
    spot_from_quay_m=round(hav((36.3434, 25.7696), SPOT) * 1000),
    red_air_km=round(hav(P["LGW"], P["ATH"]) + hav(P["ATH"], P["JTR"])),
    blue_air_km=round(hav(P["LHR"], P["MUC"]) + hav(P["MUC"], P["ATH"]) + hav(P["ATH"], P["JTR"]) + hav(P["JTR"], P["ATH"])
                      + hav(P["ATH"], P["HER"]) + hav(P["HER"], P["ATH"]) + hav(P["ATH"], P["JTR"])),
    sizes={k: len(v) for k, v in out.items()},
)
json.dump(out, open(f"{HERE}/maps.json", "w"), ensure_ascii=False)
print(json.dumps(stats, ensure_ascii=False))
