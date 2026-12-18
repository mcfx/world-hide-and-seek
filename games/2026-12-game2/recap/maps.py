#!/usr/bin/env python3
"""Build the three inline SVG maps for the game-2 recap (writes maps.json next to this file).

Needs data/ne_10m_land.geojson and data/ne_10m_admin_0_countries.geojson (run tools/fetch_data.py), the OSM extracts
in osm/ and the elevation grid elev.json (run fetch_osm.py once; OSM data (c) OpenStreetMap contributors, ODbL)."""
import heapq, json, math, os
from shapely.geometry import LineString, MultiLineString, MultiPoint, Point, Polygon, box, shape
from shapely.ops import linemerge, polygonize, substring, unary_union, voronoi_diagram

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))


def hav(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


def enc(pts, close=False):
    """SVG path data with relative moves and 0.1 px precision (keeps the inline maps small)."""
    out, px, py = [], None, None
    for x, y in pts:
        rx, ry = round(x, 1), round(y, 1)
        if px is None:
            out.append(f"M{rx:g},{ry:g}l")
        else:
            dx, dy = round(rx - px, 1), round(ry - py, 1)
            if dx == 0 and dy == 0:
                continue
            out.append(f"{dx:g},{dy:g} ")
        px, py = rx, ry
    s = "".join(out).rstrip()
    if s.endswith("l"):
        s = s[:-1]
    return s + ("z" if close else "")


class Proj:
    def __init__(self, lat0, lat1, lon0, lon1, width):
        self.lat0, self.lat1, self.lon0, self.lon1 = lat0, lat1, lon0, lon1
        self.c = math.cos(math.radians((lat0 + lat1) / 2))
        self.k = width / ((lon1 - lon0) * self.c)
        self.w = width
        self.h = (lat1 - lat0) * self.k

    def xy(self, lat, lon):
        return ((lon - self.lon0) * self.c * self.k, (self.lat1 - lat) * self.k)

    def frame(self, pad=0.0):
        return box(self.lon0 - pad, self.lat0 - pad, self.lon1 + pad, self.lat1 + pad)

    def poly(self, geom, tol=0.4, min_px2=0.0):
        """Lon/lat polygon(s) -> path data, simplified in pixel space; rings under min_px2 square pixels are dropped."""
        out = []
        polys = [geom] if geom.geom_type == "Polygon" else [g for g in getattr(geom, "geoms", []) if g.geom_type == "Polygon"]
        for p in polys:
            for ring in [p.exterior, *p.interiors]:
                ls = LineString([self.xy(y, x) for x, y in ring.coords]).simplify(tol)
                if len(ls.coords) >= 4 and Polygon(ls.coords).area >= min_px2:
                    out.append(enc(ls.coords, close=True))
        return "".join(out)

    def line(self, latlons, tol=0.3):
        ls = LineString([self.xy(a, b) for a, b in latlons])
        if tol:
            ls = ls.simplify(tol)
        return enc(ls.coords)

    def km_px(self, km):
        return km / 111.195 * self.k


def gc(a, b, n=90):
    """Great-circle points from a to b (lat, lon)."""
    def vec(p):
        la, lo = map(math.radians, p)
        return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
    v1, v2 = vec(a), vec(b)
    om = math.acos(max(-1, min(1, sum(x * y for x, y in zip(v1, v2)))))
    pts = []
    for i in range(n + 1):
        t = i / n
        s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
        x, y, z = (s1 * p + s2 * q for p, q in zip(v1, v2))
        pts.append((math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x))))
    return pts


def label(x, y, text, dx=8, dy=4, anc="start", cls="lbl"):
    lines = text.split("\n")
    if len(lines) == 1:
        return f'<text class="{cls}" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{text}</text>'
    t = "".join(f'<tspan x="{x + dx:.1f}" dy="{0 if i == 0 else 1.2}em">{s}</tspan>' for i, s in enumerate(lines))
    return f'<text class="{cls}" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{t}</text>'


A = dict(SIN=(1.35019, 103.994003), MUC=(48.353802, 11.7861), FRA=(50.026706, 8.55835), MAD=(40.493407, -3.572249),
         LIS=(38.7813, -9.13592), DXB=(25.2528, 55.3644), DOH=(25.2731, 51.6081))
EXCLUDED = ("AFG BHR IRN IRQ ISR JOR KWT LBN PSX QAT SYR ARE YEM SAU MMR VEN RUS UKR BLR SDN SDS SOM SOL LBY MLI NER BFA "
            "CAF HTI DZA BOL COG ERI NRU PRK").split()

land_all = [shape(f["geometry"]) for f in json.load(open(f"{ROOT}/data/ne_10m_land.geojson"))["features"]]
countries = json.load(open(f"{ROOT}/data/ne_10m_admin_0_countries.geojson"))["features"]
excl_all = [shape(f["geometry"]) for f in countries if f["properties"]["ADM0_A3"] in EXCLUDED]


def clipped(geoms, bb, tol):
    clip = box(*bb)
    return unary_union([g.intersection(clip).simplify(tol, preserve_topology=True) for g in geoms if g.intersects(clip)])


HATCH = ('<defs><pattern id="{id}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<line class="hatchline" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>')
out = {}

# ---- Map 1: Singapore to Lisbon ----------------------------------------------
pr = Proj(-4.0, 60.0, -14.0, 112.0, 760)
bb = (pr.lon0, pr.lat0, pr.lon1, pr.lat1)
land, excl = clipped(land_all, bb, 0.12), clipped(excl_all, bb, 0.12)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="世界总览：蓝队与红队从新加坡到里斯本的航线">',
       HATCH.format(id="g2hatchA"),
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="sea"/>',
       f'<path class="land" d="{pr.poly(land, 0.7, 3)}"/>',
       f'<path class="excl" fill="url(#g2hatchA)" d="{pr.poly(excl, 0.7, 3)}"/>']
blue = [gc(A["SIN"], A["MUC"]), gc(A["MUC"], A["LIS"], 20)]
red = [gc(A["SIN"], A["FRA"]), gc(A["FRA"], A["MAD"], 20), gc(A["MAD"], A["LIS"], 10)]
for leg in blue:
    svg.append(f'<path class="route blue" d="{pr.line(leg, 0.2)}"/>')
for leg in red:
    svg.append(f'<path class="route red" d="{pr.line(leg, 0.2)}"/>')
for key in ("DXB", "DOH"):
    x, y = pr.xy(*A[key])
    svg.append(f'<circle class="hub" cx="{x:.1f}" cy="{y:.1f}" r="3"/>')
x, y = pr.xy(*A["DXB"])
svg.append(label(x, y, "迪拜、多哈：\n只许空侧转机", 8, 14, "start", "lbl small"))
for name, key, dx, dy, anc in [("新加坡", "SIN", -8, 16, "end"), ("里斯本", "LIS", 2, 18, "middle")]:
    x, y = pr.xy(*A[key])
    svg.append(f'<circle class="city" cx="{x:.1f}" cy="{y:.1f}" r="3.4"/>' + label(x, y, name, dx, dy, anc))
x0, y0 = pr.xy(52.5, -11.5)
x1, y1 = pr.xy(35.5, 15.5)
svg.append(f'<rect class="inset" x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}"/>')
svg.append("</svg>")
out["world"] = "".join(svg)

# ---- Map 2: Western Europe --------------------------------------------------
pr = Proj(35.5, 52.5, -11.5, 15.5, 760)
bb = (pr.lon0, pr.lat0, pr.lon1, pr.lat1)
land, excl = clipped(land_all, bb, 0.01), clipped(excl_all, bb, 0.01)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="欧洲段：慕尼黑、法兰克福、马德里与里斯本">',
       HATCH.format(id="g2hatchB"),
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="sea"/>',
       f'<path class="land" d="{pr.poly(land, 0.45, 2)}"/>',
       f'<path class="excl" fill="url(#g2hatchB)" d="{pr.poly(excl, 0.45, 2)}"/>']


def in_frame(pts):
    return [p for p in pts if pr.lat0 - 2 < p[0] < pr.lat1 + 2 and pr.lon0 - 2 < p[1] < pr.lon1 + 4]


svg.append(f'<path class="route ghost" d="{pr.line(gc(A["FRA"], A["LIS"], 30), 0.2)}"/>')
for leg in [in_frame(gc(A["SIN"], A["MUC"], 400)), gc(A["MUC"], A["LIS"], 40)]:
    svg.append(f'<path class="route blue" d="{pr.line(leg, 0.2)}"/>')
for leg in [in_frame(gc(A["SIN"], A["FRA"], 400)), gc(A["FRA"], A["MAD"], 40), gc(A["MAD"], A["LIS"], 20)]:
    svg.append(f'<path class="route red" d="{pr.line(leg, 0.2)}"/>')
for key, txt, lat in [("MUC", "SQ368 自新加坡", 47.6), ("FRA", "SQ326 自新加坡", 50.75)]:
    x, y = pr.xy(lat, 14.9)
    svg.append(label(x, y, txt, 0, -6 if key == "FRA" else 14, "end", "lbl small " + ("blue" if key == "MUC" else "red")))
mid = gc(A["FRA"], A["LIS"], 30)[13]
x, y = pr.xy(*mid)
svg.append(label(x, y, "LH1172 赶不上", 6, -6, "start", "lbl small muted"))
for name, key, dx, dy, anc, cls in [
        ("慕尼黑 MUC\n蓝 18:26 落地 · EES 入境\n20:12 推出 LH1780", "MUC", -9, -32, "end", "lbl small blue"),
        ("法兰克福 FRA\n红 18:17 落地 · EES 入境\n20:22 推出 LH1118", "FRA", -9, -34, "end", "lbl small red"),
        ("马德里 MAD\n红 22:55 靠桥 · 机场过夜\n23:10–23:17 俯卧撑\n05:31 推出 UX1159", "MAD", 9, 14, "start", "lbl small red"),
        ("里斯本 LIS\n蓝 23:04 落地（12-14）\n红 06:46 落地（12-16）", "LIS", 9, 20, "start", "lbl small")]:
    x, y = pr.xy(*A[key])
    svg.append(f'<circle class="city" cx="{x:.1f}" cy="{y:.1f}" r="3.4"/>' + label(x, y, name, dx, dy, anc, cls))
svg.append("</svg>")
out["europe"] = "".join(svg)

# ---- Map 3: Lisbon hiding zone and endgame -----------------------------------
pr = Proj(38.7035, 38.7235, -9.1425, -9.1175, 760)
ICON = (38.7150467, -9.1287442)
SPOT = (38.71066, -9.12969)
GUESS = (38.71148, -9.13062)                 # Miradouro de Santa Luzia tram stop (RED's guess)
MM_PLAT, MM_EXIT = (38.7176, -9.1358), (38.71683, -9.13569)
Q8P = (38.71645, -9.13451)                   # Q8, Q9, Q10 asked here
STOP734, REMEDIOS = (38.71588, -9.13576), (38.71206, -9.12711)
CHAFARIZ = (38.7114, -9.1280)
BLUE_Q = [((38.71652, -9.13154), "Q1 延时摄影", 7, -8, "start"), ((38.71802, -9.12690), "Q3 最近的街道", 8, -6, "start"),
          ((38.70862, -9.12945), "Q6 海岸线", 8, 14, "start")]
POI = {"hosp": (38.7167068, -9.1375638), "fado": (38.7110374, -9.1277093), "artes": (38.7120729, -9.1304407),
       "exer": (38.7137665, -9.1267692)}

# local metric frame for geometry (metres east/north of the icon)
CL = math.cos(math.radians(ICON[0]))


def m(lat, lon):
    return ((lon - ICON[1]) * 111195 * CL, (lat - ICON[0]) * 111195)


def ll(x, y):
    return (ICON[0] + y / 111195, ICON[1] + x / (111195 * CL))


def to_ll(geom):
    import shapely
    return shapely.transform(geom, lambda c: [[ICON[1] + x / (111195 * CL), ICON[0] + y / 111195] for x, y in c])


def disk(c, r_m):
    return Point(*m(*c)).buffer(r_m, 128)


osm = {k: json.load(open(f"{HERE}/osm/{k}.json"))["elements"] for k in ("ways", "coast", "tram", "bus734", "pois")}

# land and water from the OSM coastline (land on the left of the way's direction)
fr = pr.frame(0.004)
coast = [LineString([(p["lon"], p["lat"]) for p in e["geometry"]]) for e in osm["coast"]]
coast = unary_union([c.intersection(fr) for c in coast if c.intersects(fr)])
segs = []
for e in osm["coast"]:
    g = [(p["lon"], p["lat"]) for p in e["geometry"]]
    segs += list(zip(g, g[1:]))
water = []
for poly in polygonize(unary_union([fr.boundary, coast])):
    p = poly.representative_point()
    (ax, ay), (bx, by) = min(segs, key=lambda s: LineString(s).distance(p))
    if (bx - ax) * (p.y - ay) - (by - ay) * (p.x - ax) < 0:
        water.append(poly)
water = unary_union(water)
land_ll = fr.difference(water)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pr.w:.0f} {pr.h:.0f}" role="img" aria-label="里斯本：蓝队的藏身区、红队的路线与问题范围">',
       f'<rect width="{pr.w:.0f}" height="{pr.h:.0f}" class="landbg"/>',
       f'<path class="sea" d="{pr.poly(water, 0.3)}"/>']

road_cls = {"primary": "major", "secondary": "major", "tertiary": "major", "trunk": "major", "primary_link": "major",
            "secondary_link": "major", "tertiary_link": "major", "residential": "minor", "unclassified": "minor",
            "living_street": "minor", "service": "minor", "pedestrian": "lane", "footway": "lane", "cycleway": "lane",
            "track": "lane", "path": "path", "steps": "steps"}
groups = {k: [] for k in ("path", "lane", "minor", "major", "steps")}
for e in osm["ways"]:
    t = e["tags"]
    c = road_cls.get(t.get("highway"))
    if not c or t.get("footway") in ("sidewalk", "crossing", "traffic_island") or t.get("tunnel") in ("yes", "building_passage"):
        continue
    groups[c].append(LineString([pr.xy(p["lat"], p["lon"]) for p in e["geometry"]]))
for c in ("path", "lane", "minor", "major", "steps"):
    merged = linemerge(MultiLineString(groups[c]))
    parts = [merged] if merged.geom_type == "LineString" else list(merged.geoms)
    svg.append(f'<path class="rd {c}" d="{"".join(enc(g.simplify(0.45).coords) for g in parts)}"/>')
svg.append(f'<path class="tram" d="{"".join(pr.line([(p["lat"], p["lon"]) for p in e["geometry"]], 0.3) for e in osm["tram"])}"/>')

# --- question geometry: what was left after Q7-Q12 (Q10/Q13 photos not drawn)
zone = disk(ICON, 805)
land_m = Polygon([m(lat, lon) for lon, lat in land_ll.exterior.coords]) if land_ll.geom_type == "Polygon" else \
    unary_union([Polygon([m(lat, lon) for lon, lat in g.exterior.coords]) for g in land_ll.geoms])
elev = json.load(open(f"{HERE}/elev.json"))["points"]
low = unary_union([Point(*m(la, lo)).buffer(25, cap_style=3) for la, lo, el in elev if el < 50]).buffer(12).buffer(-12)


def cell(kind, target):
    pts = []
    for e in osm["pois"]:
        t = e["tags"]
        if (kind == "museum" and t.get("tourism") == "museum") or t.get("amenity") == kind:
            la, lo = (e["lat"], e["lon"]) if "lat" in e else (e["center"]["lat"], e["center"]["lon"])
            pts.append(m(la, lo))
    tgt = Point(*m(*target))
    vor = voronoi_diagram(MultiPoint(pts), envelope=box(-20000, -20000, 20000, 20000))
    return next(c for c in vor.geoms if c.contains(tgt) or c.distance(tgt) < 0.01)


hosp_cell, fado_cell = cell("hospital", POI["hosp"]), cell("museum", POI["fado"])
exer_cell = cell("library", POI["exer"])
q9 = disk(Q8P, 402.336)
remain = zone.intersection(land_m).intersection(low).intersection(hosp_cell).difference(q9).difference(fado_cell)
remain = remain.intersection(exer_cell)
svg.append(f'<path class="remain" d="{pr.poly(to_ll(remain), 0.3)}"/>')

# zone circles
for c, r_m, cls in [(ICON, 805, "zone"), (GUESS, 805, "guess"), (Q8P, 402.336, "qring")]:
    x, y = pr.xy(*c)
    svg.append(f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{pr.km_px(r_m / 1000):.1f}"/>')

# --- RED's route on the ground
G, pos = {}, {}
bad = {"motorway", "motorway_link", "construction", "proposed", "elevator", "corridor"}
for e in osm["ways"]:
    if e["tags"].get("highway") in bad:
        continue
    g = [(p["lat"], p["lon"]) for p in e["geometry"]]
    for a, b in zip(g, g[1:]):
        d = hav(a, b) * 1000
        G.setdefault(a, []).append((b, d))
        G.setdefault(b, []).append((a, d))


def near(p):
    return min(G, key=lambda q: hav(p, q))


def route(*wps):
    path, total = [], 0.0
    for s, t in zip(wps, wps[1:]):
        s, t = near(s), near(t)
        D, P, q = {s: 0.0}, {}, [(0.0, s)]
        while q:
            d, u = heapq.heappop(q)
            if u == t:
                break
            if d > D[u]:
                continue
            for v, w in G[u]:
                if d + w < D.get(v, 1e18):
                    D[v], P[v] = d + w, u
                    heapq.heappush(q, (d + w, v))
        seg, u = [t], t
        while u != s:
            u = P[u]
            seg.append(u)
        path += seg[::-1] if not path else seg[::-1][1:]
        total += D[t]
    return path, total


walk1, len1 = route(MM_EXIT, Q8P)
walk2, len2 = route(Q8P, STOP734)
walk3, len3 = route(REMEDIOS, CHAFARIZ, (38.7112335, -9.1283686), (38.7107337, -9.1292443), (38.7106565, -9.1293072), SPOT)
rel = next(e for e in osm["bus734"] if e["id"] == 9483718)          # Martim Moniz -> Estacao de Santa Apolonia
chain, nways = [], 0


def dll(p, q):
    return hav(p[::-1], q[::-1])


for mem in rel["members"]:
    g = [(p["lon"], p["lat"]) for p in mem["geometry"]]
    if len(g) < 2 or mem["role"] not in ("", "forward", "backward"):
        continue
    if nways == 1 and min(dll(chain[0], g[0]), dll(chain[0], g[-1])) < min(dll(chain[-1], g[0]), dll(chain[-1], g[-1])):
        chain = chain[::-1]                    # first way was stored against the route direction
    if chain and dll(chain[-1], g[0]) > dll(chain[-1], g[-1]):
        g = g[::-1]
    chain += g if not chain else g[1:]
    nways += 1
bus = LineString(chain)
a, b = bus.project(Point(STOP734[1], STOP734[0])), bus.project(Point(REMEDIOS[1], REMEDIOS[0]))
bus = substring(bus, a, b)
bus_in = bus.intersection(pr.frame(0.0005))
bus_parts = [bus_in] if bus_in.geom_type == "LineString" else list(bus_in.geoms)
for part in bus_parts:
    svg.append(f'<path class="bus" d="{pr.line([(y, x) for x, y in part.coords], 0.3)}"/>')
for w in (walk1 + walk2[1:], walk3):
    svg.append(f'<path class="walk" d="{pr.line(w, 0.2)}"/>')
x, y = pr.xy(38.7226, -9.1338)
svg.append(label(x, y, "734 路向北绕经 Anjos、\nGraça，08:36 经过蓝队车站", 0, 0, "start", "lbl small red"))

# --- markers
for key, txt, dx, dy, anc in [("hosp", "圣若泽医院门诊（Q8）", -6, -9, "end"), ("fado", "法多博物馆（Q11 红队）", 8, 14, "start"),
                              ("artes", "装饰艺术博物馆", 8, -6, "start"), ("exer", "陆军图书馆（Q12）", 8, -6, "start")]:
    x, y = pr.xy(*POI[key])
    svg.append(f'<rect class="poi" x="{x - 3:.1f}" y="{y - 3:.1f}" width="6" height="6" transform="rotate(45 {x:.1f} {y:.1f})"/>'
               + label(x, y, txt, dx, dy, anc, "lbl small muted"))
for c, txt, dx, dy, anc in BLUE_Q:
    x, y = pr.xy(*c)
    svg.append(f'<circle class="bq" cx="{x:.1f}" cy="{y:.1f}" r="4"/>' + label(x, y, txt, dx, dy, anc, "lbl small blue"))
for c, txt, dx, dy, anc in [(MM_PLAT, "07:57 下车 · 终局开始", 10, -6, "start"), (MM_EXIT, "08:00 出站 · Q7", -9, 16, "end"),
                            (Q8P, "08:03–08:11 · Q8–Q10", 9, 17, "start"), (STOP734, "08:26 上 734 路", -9, 14, "end"),
                            (REMEDIOS, "08:40–09:17 · Q11–Q13\n站着等雾散", 10, 4, "start"),
                            (CHAFARIZ, "09:21", 9, 4, "start")]:
    x, y = pr.xy(*c)
    svg.append(f'<circle class="ask" cx="{x:.1f}" cy="{y:.1f}" r="4"/>' + label(x, y, txt, dx, dy, anc, "lbl small red"))
x, y = pr.xy(*GUESS)
svg.append(f'<rect class="guessst" x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9"/>'
           + label(x, y, "Santa Luzia 站\n（红队猜的车站）", -10, 0, "end", "lbl small red"))
x, y = pr.xy(*ICON)
svg.append(f'<rect class="term" x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10"/>'
           + label(x, y, "Voz do Operário\n（蓝队的车站）", 10, -4, "start", "lbl blue strong"))
x, y = pr.xy(*SPOT)
svg.append(f'<circle class="spot" cx="{x:.1f}" cy="{y:.1f}" r="7"/>' + label(x, y, "09:35 找到", -11, 16, "end", "lbl blue strong"))
for name, c in [("Castelo", (38.7136, -9.1338)), ("Alfama", (38.7093, -9.1296)), ("Mouraria", (38.7150, -9.1372)),
                ("Graça", (38.7181, -9.1312)), ("Baixa", (38.7098, -9.1395)), ("São Vicente", (38.7163, -9.1250)),
                ("Santa Apolónia", (38.7128, -9.1218)), ("Tejo", (38.7055, -9.1230))]:
    x, y = pr.xy(*c)
    svg.append(f'<text class="place" x="{x:.1f}" y="{y:.1f}" text-anchor="middle">{name}</text>')
bx, by = 24, pr.h - 22
L = pr.km_px(0.2)
svg.append(f'<path class="scale" d="M{bx},{by}h{L:.1f}"/><text class="lbl small" x="{bx}" y="{by - 7}">200 m</text>')
svg.append("</svg>")
out["lisbon"] = "".join(svg)

zone_land = zone.intersection(land_m)
stats = dict(
    blue_air_km=round(hav(A["SIN"], A["MUC"]) + hav(A["MUC"], A["LIS"])),
    red_air_km=round(hav(A["SIN"], A["FRA"]) + hav(A["FRA"], A["MAD"]) + hav(A["MAD"], A["LIS"])),
    sin_lis_km=round(hav(A["SIN"], A["LIS"])),
    guess_offset_m=round(hav(ICON, GUESS) * 1000),
    guess_overlap_pct=round(100 * disk(ICON, 805).intersection(disk(GUESS, 805)).area / disk(ICON, 805).area),
    spot_from_icon_m=round(hav(ICON, SPOT) * 1000),
    spot_from_guess_m=round(hav(GUESS, SPOT) * 1000),
    spot_from_q9_m=round(hav(Q8P, SPOT) * 1000),
    zone_land_km2=round(zone_land.area / 1e6, 3),
    remain_m2=round(remain.area),
    remain_pct_of_zone_land=round(100 * remain.area / zone_land.area, 1),
    spot_in_remain=remain.buffer(5).contains(Point(*m(*SPOT))),
    remain_parts=[(round(p.area), [round(v, 5) for v in ll(p.centroid.x, p.centroid.y)], round(p.distance(Point(*m(*SPOT)))))
                  for p in sorted(getattr(remain, "geoms", [remain]), key=lambda p: -p.area)],
    remain_in_guess_m2=round(remain.intersection(disk(GUESS, 805)).area),
    spot_elev_grid=min(elev, key=lambda p: hav(SPOT, (p[0], p[1])))[2],
    red_walk_m=[round(len1), round(len2), round(len3)],
    sizes={k: len(v) for k, v in out.items()},
)
json.dump(out, open(f"{HERE}/maps.json", "w"), ensure_ascii=False)
print(json.dumps(stats, ensure_ascii=False))
