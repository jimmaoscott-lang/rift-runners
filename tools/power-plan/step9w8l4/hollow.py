"""hollow.py: geometry for the Leech Hollow sketches (W8-L4, Dec 27). Works in Lab pixels (1600 x 900), writes 0 to 1 map units.
A road is a list of corner points with a radius at each corner (a hairpin is two square corners with radius = half the gap).
The hollow is made from the road: the floor is everything within FLOOR px of the road plus the pockets between its legs
(a closing of radius CLOSE); the slope is a band BAND px wide round the floor; the rim is all the ground outside it.
The band is cut where it meets the no-build strip at the rift, so the ring is open where the road comes in."""
import math
from shapely.geometry import LineString, Polygon, box
W, H = 1600.0, 900.0
def fillet(pts, rad, step=22.5):
    """Round each inner corner of the polyline pts with radius rad[i] (0 = keep the corner)."""
    out = [tuple(pts[0])]
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]; r = rad[i] if isinstance(rad, (list, tuple)) else rad
        a = (p0[0] - p1[0], p0[1] - p1[1]); b = (p2[0] - p1[0], p2[1] - p1[1]); la, lb = math.hypot(*a), math.hypot(*b)
        a = (a[0] / la, a[1] / la); b = (b[0] / lb, b[1] / lb)
        cosv = max(-1, min(1, a[0] * b[0] + a[1] * b[1])); ang = math.acos(cosv)          # angle between the two legs
        if r <= 0 or ang > math.pi - 0.05: out.append(tuple(p1)); continue
        t = min(r / math.tan(ang / 2), la * 0.5, lb * 0.5); r = t * math.tan(ang / 2)
        s = (p1[0] + a[0] * t, p1[1] + a[1] * t); e = (p1[0] + b[0] * t, p1[1] + b[1] * t)
        bis = (a[0] + b[0], a[1] + b[1]); lbis = math.hypot(*bis); d = r / math.sin(ang / 2)
        c = (p1[0] + bis[0] / lbis * d, p1[1] + bis[1] / lbis * d)
        a0 = math.atan2(s[1] - c[1], s[0] - c[0]); a1 = math.atan2(e[1] - c[1], e[0] - c[0]); da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        n = max(2, int(round(abs(math.degrees(da)) / step)) + 1)
        for k in range(n): out.append((c[0] + r * math.cos(a0 + da * k / (n - 1)), c[1] + r * math.sin(a0 + da * k / (n - 1))))
    out.append(tuple(pts[-1]))
    res = [out[0]]
    for p in out[1:]:
        if math.hypot(p[0] - res[-1][0], p[1] - res[-1][1]) > 6: res.append(p)
    return res
def uv(p): return [round(p[0] / W, 4), round(p[1] / H, 4)]
def poly_uv(g, tol=10):
    g = g.simplify(tol); return [uv(p) for p in list(g.exterior.coords)[:-1]]
def hollow(road, rift_box, floor=55, band=90, close=130, ledges=(), hull=False, camp_r=0):
    """road in px; rift_box = (x0,y0,x1,y1) px no-build strip at the rift. Returns (noBuildPolys, hollowUv outer line, floorUv)."""
    line = LineString(road)
    core = line.convex_hull.buffer(floor) if hull else line.buffer(close).buffer(-(close - floor))
    core = core.union(line.buffer(floor))
    if camp_r:                                                 # the camp yard: a round piece of floor at the road's end
        from shapely.geometry import Point
        core = core.union(Point(road[-1]).buffer(camp_r)).buffer(30).buffer(-30)
    outer = core.buffer(band); rb = box(*rift_box)
    slope = outer.difference(core).difference(rb.buffer(1))
    for (x, y, r) in ledges:                                   # a ledge: a small flat build spot cut into the slope
        from shapely.geometry import Point
        slope = slope.difference(Point(x, y).buffer(r))
    geoms = list(slope.geoms) if slope.geom_type == 'MultiPolygon' else [slope]
    polys = []
    for g in geoms:
        if g.area < 400: continue
        if len(g.interiors):                                   # still a closed ring: cut it at the road's way in
            cut = LineString(road[:2]).buffer(floor); g = g.difference(cut)
            for gg in (list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]): polys.append(gg)
        else: polys.append(g)
    nb = [{"label": "No tower can stand over the rift", "points": [uv(p) for p in [(rift_box[0], rift_box[1]), (rift_box[2], rift_box[1]), (rift_box[2], rift_box[3]), (rift_box[0], rift_box[3])]]}]
    nb += [{"label": "No tower can stand on the slope", "points": poly_uv(g)} for g in polys]
    return nb, poly_uv(outer.union(rb).difference(rb) if False else outer, 8), poly_uv(core, 8)
def worst_turn(road_px, scale=1400 / 1600.0):
    """Largest turn summed over any 20 px of road on the 1400 px painting (limit 180), on a finely sampled road."""
    pts = [(x * scale, y * scale) for x, y in road_px]; fine = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 2))
        for k in range(n): fine.append((x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n))
    fine.append(pts[-1]); hd = [math.atan2(b[1] - a[1], b[0] - a[0]) for a, b in zip(fine, fine[1:])]
    t = [abs((b - a + math.pi) % (2 * math.pi) - math.pi) for a, b in zip(hd, hd[1:])]
    s = [0]
    for a, b in zip(fine, fine[1:]): s.append(s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    worst = 0; j = 0; acc = 0
    for i in range(len(t)):
        while j < len(t) and s[j + 1] - s[i + 1] <= 20: acc += t[j]; j += 1
        worst = max(worst, acc); acc -= t[i]
    return round(math.degrees(worst)), round(s[-1])
def mk(name, corners, rad, rift='n', floor=55, band=90, close=130, warden=None, ledges=(), hull=False, camp_r=0):
    road = fillet(corners, rad)
    rb = (0, 0, W, 0.09 * H) if rift == 'n' else (0, 0, 0.06 * W, H)
    nb, outer, core = hollow(road, rb, floor, band, close, ledges, hull, camp_r)
    camp = road[-1]; wt, ln = worst_turn(road)
    return {"name": name, "pathUv": [uv(p) for p in road], "noBuildPolys": nb, "hollowUv": outer, "floorUv": core,
            "wardenUv": warden or uv((camp[0] + 0.07 * W, camp[1] + 0.085 * H)), "riftUv": uv(road[0]), "campUv": uv(camp), "worstTurn": wt, "sketchLen": ln,
            "params": {"floor": floor, "band": band, "close": close}}
