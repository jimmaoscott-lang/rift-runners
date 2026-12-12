"""Shared helpers for the tower placement audit (Dec 12, 2026).
Copies the Studio's placement rules (CanvasBattleEngine.evaluateFreePlacement at da28daf) into Python so
every built map can be checked without a browser. World size 1600 x 900, as in the game."""
import json, math, os
import numpy as np
from PIL import Image

MAP_W, MAP_H = 1600, 900
STUDIO = os.environ.get("STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")


def catmull(uvs, steps=20):
    pts = [(u * MAP_W, v * MAP_H) for u, v in uvs]
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(len(pts) - 1, i + 2)]
        for st in range(steps):
            t = st / steps; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    out.append(pts[-1])
    return np.array(out)


def seg_dist(px, py, poly):
    """Distance from points (arrays) to a polyline (N x 2)."""
    a = poly[:-1]; b = poly[1:]
    d = np.full(np.shape(px), np.inf)
    for (ax, ay), (bx, by) in zip(a, b):
        dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
        t = np.clip(((px - ax) * dx + (py - ay) * dy) / L, 0, 1) if L > 0 else 0
        d = np.minimum(d, np.hypot(px - (ax + t * dx), py - (ay + t * dy)))
    return d


def in_poly(px, py, pts, margin=12):
    P = [(u * MAP_W, v * MAP_H) for u, v in pts]
    inside = np.zeros(np.shape(px), bool)
    near = np.zeros(np.shape(px), bool)
    for i in range(len(P)):
        xi, yi = P[i]; xj, yj = P[i - 1]
        dx, dy = xj - xi, yj - yi; L = dx * dx + dy * dy
        t = np.clip(((px - xi) * dx + (py - yi) * dy) / L, 0, 1) if L > 0 else 0
        near |= np.hypot(px - (xi + t * dx), py - (yi + t * dy)) < margin
        cross = ((yi > py) != (yj > py)) & (px < (xj - xi) * (py - yi) / (yj - yi + 1e-9) + xi)
        inside ^= cross
    return inside | near


def load_levels(path):
    return json.load(open(path))


def map_image(lv):
    return Image.open(os.path.join(STUDIO, lv["map"].lstrip("/"))).convert("RGB")


def roads(lv):
    return [catmull(p) for p in lv["paths"]]


def road_dist(lv, px, py, R=None):
    R = R or roads(lv)
    return np.minimum.reduce([seg_dist(px, py, r) for r in R])


def pixel_hazard(lv, img, px, py):
    """The game's sampleTerrainHazard at da28daf: 320 x 180 copy of the painting, 17 samples per spot."""
    small = np.asarray(img.resize((320, 180), Image.BILINEAR)).astype(int)
    offs = [(0, 2)] + [(math.cos(i * math.pi / 4) * r, 2 + math.sin(i * math.pi / 4) * r) for i in range(8) for r in (11, 22)]
    lava = np.zeros(np.shape(px), int); water = lava.copy(); sky = lava.copy()
    for ox, oy in offs:
        X = np.clip(np.round((px + ox) * 320 / MAP_W).astype(int), 0, 319)
        Y = np.clip(np.round((py + oy) * 180 / MAP_H).astype(int), 0, 179)
        r, g, b = small[Y, X, 0], small[Y, X, 1], small[Y, X, 2]
        if lv["world"] == "w2":
            lava += (((r >= 188) & (r - b >= 92) & (g >= 58) & (b <= 120)) | ((r >= 225) & (g >= 145) & (b <= 110)))
        elif lv["world"] == "w1":
            water += ((b >= 118) & (b - r >= 28) & (g >= 98))
        elif lv["world"] == "w3":
            sky += ((r >= 188) & (g >= 200) & (b >= 212) & (b >= r - 8))
    return (lava >= 2) | (water >= 3) | (sky >= 4)


def current_rule(lv, px, py, img=None, pixel=True):
    """Reason codes for a tower centred at (px, py) under the rules at da28daf. 0 = allowed.
    1 edge/HUD, 2 trail gap, 3 river, 4 rift/anchor/warden, 5 no-build zone or outline, 6 pixel colour check."""
    u = px / MAP_W; v = py / MAP_H
    code = np.zeros(np.shape(px), int)
    def put(mask, c):
        code[(code == 0) & mask] = c
    put((u < 0.045) | (u > 0.945) | (v < 0.095) | (v > 0.905) | ((u < 0.36) & (v > 0.79)) | ((u < 0.24) & (v < 0.12)), 1)
    put(road_dist(lv, px, py) < 36, 2)
    if len(lv["river"]) >= 2:
        put(seg_dist(px, py, catmull(lv["river"])) < 46, 3)
    m = np.zeros(np.shape(px), bool)
    for i, (ru, rv) in enumerate(lv["rifts"]):
        m |= np.hypot(px - ru * MAP_W, py - rv * MAP_H) < 72
    m |= np.hypot(px - lv["camp"][0] * MAP_W, py - lv["camp"][1] * MAP_H) < 78
    m |= np.hypot(px - lv["warden"][0] * MAP_W, py - lv["warden"][1] * MAP_H) < 48
    put(m, 4)
    m = np.zeros(np.shape(px), bool)
    for z in lv["zones"]:
        m |= np.hypot(px - z["u"] * MAP_W, py - z["v"] * MAP_H) < z["r"] * MAP_W
    for p in lv["polys"]:
        m |= in_poly(px, py, p["points"], 12)
    put(m, 5)
    if pixel and img is not None:
        put(pixel_hazard(lv, img, px, py), 6)
    return code


def grid(step=10):
    xs = np.arange(step / 2, MAP_W, step); ys = np.arange(step / 2, MAP_H, step)
    return np.meshgrid(xs, ys)


# ---- The new rule (S-189 to S-191 prewrite) ----
ROAD_CLEAR = 40   # every point of a tower's base stays this far from a road's centre line (painted roads are 30 to 48 wide each side)
FOOT = [(0, 4), (29, 4), (-29, 4), (0, 17), (0, -9), (20.5, 13.2), (-20.5, 13.2), (20.5, -5.2), (-20.5, -5.2)]  # base shadow ellipse 29 x 13 at y+4


def new_rule(lv, px, py, extra):
    """Reason codes under the new rule. 0 allowed, 1 edge/HUD, 2 trail gap, 3 river, 4 rift/anchor/warden,
    5 old no-build zone or outline, 7 outside the open ground (build areas), 8 new no-build circle."""
    u = px / MAP_W; v = py / MAP_H
    code = np.zeros(np.shape(px), int)
    def put(mask, c):
        code[(code == 0) & mask] = c
    put((u < 0.045) | (u > 0.945) | (v < 0.095) | (v > 0.905) | ((u < 0.36) & (v > 0.79)) | ((u < 0.24) & (v < 0.12)), 1)
    R = roads(lv)
    m = np.zeros(np.shape(px), bool)
    for fx, fy in FOOT:
        m |= road_dist(lv, px + fx, py + fy, R) < ROAD_CLEAR
    put(m, 2)
    if len(lv["river"]) >= 2:
        put(seg_dist(px, py, catmull(lv["river"])) < 46, 3)
    m = np.zeros(np.shape(px), bool)
    for ru, rv in lv["rifts"]:
        m |= np.hypot(px - ru * MAP_W, py - rv * MAP_H) < 72
    m |= np.hypot(px - lv["camp"][0] * MAP_W, py - lv["camp"][1] * MAP_H) < 78
    m |= np.hypot(px - lv["warden"][0] * MAP_W, py - lv["warden"][1] * MAP_H) < 48
    put(m, 4)
    m = np.zeros(np.shape(px), bool)
    for z in lv["zones"]:
        m |= np.hypot(px - z["u"] * MAP_W, py - z["v"] * MAP_H) < z["r"] * MAP_W
    for p in lv["polys"]:
        m |= in_poly(px, py, p["points"], 12)
    put(m, 5)
    areas = (extra or {}).get("areas") or []
    if areas:
        ok = np.ones(np.shape(px), bool)
        for fx, fy in FOOT:
            inside = np.zeros(np.shape(px), bool)
            for a in areas:
                inside |= in_poly(px + fx, py + fy, a["points"], 0)
            ok &= inside
        put(~ok, 7)
    m = np.zeros(np.shape(px), bool)
    for z in (extra or {}).get("zones") or []:
        m |= np.hypot(px - z["u"] * MAP_W, py - z["v"] * MAP_H) < z["r"] * MAP_W
    put(m, 8)
    return code


# ---- Ground mask: what gets stored in the game (one bit per 10 x 10 px cell, 160 x 90 cells) ----
CELL = 10; GW, GH = MAP_W // CELL, MAP_H // CELL
ROAD_MIN = 26     # safety floor: every point of the base at least this far from a road's centre line


def painted_road(lv, img, tol=None, reach=110, pad=0):
    """Pixels (on a 400 x 225 copy, 4 px each) that belong to the painted road: grown from the traced line over
    pixels whose colour is close to the road's own colour, never more than `reach` px from the line."""
    from PIL import ImageFilter
    small = np.asarray(img.resize((400, 225), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))).astype(float)
    ys, xs = np.mgrid[0:225, 0:400]; wx = (xs + 0.5) * 4; wy = (ys + 0.5) * 4
    R = roads(lv); d = road_dist(lv, wx, wy, R)
    tol = tol or 42
    road = np.zeros((225, 400), bool)
    for r in R:
        dd = seg_dist(wx, wy, r)
        core = dd < 8
        ref = np.median(small[core], axis=0)
        cand = (np.linalg.norm(small - ref, axis=2) < tol) & (dd < reach)
        # flood fill from the core over candidate pixels
        grown = core & cand
        for _ in range(60):
            n = grown.copy()
            n[1:] |= grown[:-1]; n[:-1] |= grown[1:]; n[:, 1:] |= grown[:, :-1]; n[:, :-1] |= grown[:, 1:]
            n &= cand
            if (n == grown).all(): break
            grown = n
        road |= grown | core
    # close small gaps and add a 1-pixel (4 px) rim
    for _ in range(1 + int(pad // 4)):
        r2 = road.copy(); r2[1:] |= road[:-1]; r2[:-1] |= road[1:]; r2[:, 1:] |= road[:, :-1]; r2[:, :-1] |= road[:, 1:]; road = r2
    return road


def ground_mask(lv, extra, img):
    """True where a tower base may sit (before the base-shape check)."""
    cx, cy = np.meshgrid((np.arange(GW) + 0.5) * CELL, (np.arange(GH) + 0.5) * CELL)
    g = np.zeros((GH, GW), bool)
    for a in extra.get("areas", []):
        g |= in_poly(cx, cy, a["points"], 0)
    for z in extra.get("zones", []):
        g &= ~(np.hypot(cx - z["u"] * MAP_W, cy - z["v"] * MAP_H) < z["r"] * MAP_W)
    for p in extra.get("cuts", []):
        g &= ~in_poly(cx, cy, p["points"], 0)
    for a in extra.get("islands", []):  # open ground inside a cut (the Mirror Pool island on W4-L2)
        g |= in_poly(cx, cy, a["points"], 0)
    if extra.get("paintedRoad", True):
        pr = painted_road(lv, img, extra.get("roadTol"), extra.get("roadReach", 90), extra.get("roadPad", 0))
        # a cell is road when any of its 4 px samples (2.5 x 2.5 of them) is road
        prc = np.zeros((GH, GW), bool)
        for j in range(GH):
            y0, y1 = int(j * CELL / 4), int(np.ceil((j + 1) * CELL / 4))
            row = pr[y0:y1]
            for i in range(GW):
                prc[j, i] = row[:, int(i * CELL / 4):int(np.ceil((i + 1) * CELL / 4))].any()
        g &= ~prc
    return g


def clean_mask(g):
    """Fill 1- and 2-cell holes, then keep only cells some tower base can use (same answers, shorter data)."""
    g = g.copy(); H, W = g.shape
    hole = ~g; seen = np.zeros_like(g)
    for j in range(H):
        for i in range(W):
            if hole[j, i] and not seen[j, i]:
                stack = [(j, i)]; comp = []; seen[j, i] = True
                while stack:
                    a, b = stack.pop(); comp.append((a, b))
                    for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= c < H and 0 <= d < W and hole[c, d] and not seen[c, d]:
                            seen[c, d] = True; stack.append((c, d))
                if len(comp) <= 2:
                    for a, b in comp: g[a, b] = True
    ys, xs = np.mgrid[0:MAP_H:2, 0:MAP_W:2].astype(float) + 1
    ok = np.ones(xs.shape, bool); cells = []
    for fx, fy in FOOT:
        i = np.floor((xs + fx) / CELL).astype(int); j = np.floor((ys + fy) / CELL).astype(int)
        inside = (i >= 0) & (j >= 0) & (i < W) & (j < H)
        ok &= inside & g[np.clip(j, 0, H - 1), np.clip(i, 0, W - 1)]
        cells.append((np.clip(j, 0, H - 1), np.clip(i, 0, W - 1)))
    keep = np.zeros_like(g)
    for j, i in cells: keep[j[ok], i[ok]] = True
    return keep


PAD_HALF_W, PAD_HALF_H = 30, 18


def painted_pads(extra):
    """Centres (px) of painted build pads: open-ground areas labelled as pads (W2-L5's rune pads)."""
    out = []
    for a in (extra or {}).get("areas", []):
        if "pad" in a.get("label", "").lower():
            p = np.array(a["points"], float) * [MAP_W, MAP_H]
            c = (p.min(0) + p.max(0)) / 2
            out.append((round(float(c[0])), round(float(c[1]))))
    return out


def on_pad(px, py, pads):
    m = np.zeros(np.shape(px), bool)
    for cx, cy in pads:
        m |= (np.abs(px - cx) <= PAD_HALF_W) & (np.abs(py - cy) <= PAD_HALF_H)
    return m


def mask_rule(lv, px, py, g, pads=()):
    """Reason codes under the new rule with a stored mask. 0 allowed, 1 edge/HUD, 2 trail gap (floor), 3 river,
    4 rift/anchor/warden, 5 old no-build zone or outline, 7 not open ground."""
    u = px / MAP_W; v = py / MAP_H
    code = np.zeros(np.shape(px), int)
    def put(mask, c):
        code[(code == 0) & mask] = c
    put((u < 0.045) | (u > 0.945) | (v < 0.095) | (v > 0.905) | ((u < 0.36) & (v > 0.79)) | ((u < 0.24) & (v < 0.12)), 1)
    R = roads(lv); m = np.zeros(np.shape(px), bool)
    for fx, fy in FOOT:
        m |= road_dist(lv, px + fx, py + fy, R) < ROAD_MIN
    pad = on_pad(px, py, pads)
    put(m & ~pad, 2)
    if len(lv["river"]) >= 2:
        put(seg_dist(px, py, catmull(lv["river"])) < 46, 3)
    m = np.zeros(np.shape(px), bool)
    for ru, rv in lv["rifts"]:
        m |= np.hypot(px - ru * MAP_W, py - rv * MAP_H) < 72
    m |= np.hypot(px - lv["camp"][0] * MAP_W, py - lv["camp"][1] * MAP_H) < 78
    m |= np.hypot(px - lv["warden"][0] * MAP_W, py - lv["warden"][1] * MAP_H) < 48
    put(m, 4)
    m = np.zeros(np.shape(px), bool)
    for z in lv["zones"]:
        m |= np.hypot(px - z["u"] * MAP_W, py - z["v"] * MAP_H) < z["r"] * MAP_W
    for p in lv["polys"]:
        m |= in_poly(px, py, p["points"], 12)
    put(m, 5)
    ok = np.ones(np.shape(px), bool)
    for fx, fy in FOOT:
        i = np.clip(np.floor((px + fx) / CELL).astype(int), 0, GW - 1); j = np.clip(np.floor((py + fy) / CELL).astype(int), 0, GH - 1)
        ok &= g[j, i]
    put(~ok & ~pad, 7)
    return code
