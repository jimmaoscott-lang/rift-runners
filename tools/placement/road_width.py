"""Measures the painted road's half-width on every map: walks each road, looks across it, and finds where the
road colour ends on each side. Usage: python3 -I road_width.py LEVELS.json"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
L = G.load_levels(sys.argv[1])
allw = []
for id_, lv in L.items():
    if id_ == 'w4-l4': continue
    img = np.asarray(G.map_image(lv).convert('RGB')).astype(float)
    H, W = img.shape[:2]; sx, sy = W / G.MAP_W, H / G.MAP_H
    def col(x, y):
        X = np.clip((x * sx).astype(int), 0, W - 1); Y = np.clip((y * sy).astype(int), 0, H - 1); return img[Y, X]
    widths = []
    for r in G.roads(lv):
        seg = np.diff(r, axis=0); ln = np.hypot(seg[:, 0], seg[:, 1]); cum = np.concatenate([[0], np.cumsum(ln)])
        for s in np.arange(40, cum[-1] - 40, 25):
            i = np.searchsorted(cum, s) - 1; t = seg[i] / max(ln[i], 1e-6); n = np.array([-t[1], t[0]])
            p = r[i] + t * (s - cum[i])
            offs = np.arange(0, 90, 2)
            ref = np.median(np.stack([col(np.array([p[0] + n[0] * o]), np.array([p[1] + n[1] * o]))[0] for o in (-6, -3, 0, 3, 6)]), axis=0)
            for sgn in (-1, 1):
                c = col(p[0] + sgn * n[0] * offs, p[1] + sgn * n[1] * offs)
                d = np.linalg.norm(c - ref, axis=1)
                # edge: first offset where 3 samples in a row differ by > 45
                bad = d > 45; e = None
                for k in range(len(offs) - 2):
                    if bad[k] and bad[k + 1] and bad[k + 2]: e = offs[k]; break
                if e is not None and e >= 10: widths.append(e)
    w = np.array(widths); allw += widths
    print(f"{id_:10s} n={len(w):3d} median {np.median(w):5.1f}  p75 {np.percentile(w,75):5.1f}  p90 {np.percentile(w,90):5.1f}")
w = np.array(allw); print(f"ALL median {np.median(w):.1f} p75 {np.percentile(w,75):.1f} p90 {np.percentile(w,90):.1f}")
