"""Before and after pictures for one map. Left: today's rule; green dots are allowed spots, red dots are allowed
today but bad (on the road edge, rocks, water, cliffs or off the painted ground). Right: the new rule, with the
open-ground outlines (cyan) and the new no-build circles (magenta).
Usage: python3 -I render.py LEVELS.json AREAS.json OUTDIR id [id ...]   (prints counts)"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
from PIL import Image, ImageDraw
L = G.load_levels(sys.argv[1]); A = json.load(open(sys.argv[2])); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
S = 0.75  # 1600 x 900 world drawn at 1200 x 675
def panel(lv, code, bad, ex, g=None):
    im = G.map_image(lv).resize((1200, 675)); d = ImageDraw.Draw(im, 'RGBA')
    if g is not None:
        for j, i in zip(*np.nonzero(~g)): d.rectangle([i * 7.5, j * 7.5, i * 7.5 + 7.5, j * 7.5 + 7.5], fill=(0, 0, 0, 70))
    for r in G.roads(lv): d.line([(p[0] * S, p[1] * S) for p in r], fill=(255, 0, 0, 160), width=1)
    if ex is not None:
        for a in lv["polys"]: d.line([(u * 1200, v * 675) for u, v in a["points"] + a["points"][:1]], fill=(255, 255, 0, 160), width=1)
        for a in ex.get("areas", []): d.line([(u * 1200, v * 675) for u, v in a["points"] + a["points"][:1]], fill=(0, 255, 255, 255), width=2)
        for a in ex.get("cuts", []): d.line([(u * 1200, v * 675) for u, v in a["points"] + a["points"][:1]], fill=(255, 0, 255, 255), width=2)
        for z in ex.get("zones", []): d.ellipse([(z["u"] - z["r"]) * 1200, z["v"] * 675 - z["r"] * 1200, (z["u"] + z["r"]) * 1200, z["v"] * 675 + z["r"] * 1200], outline=(255, 0, 255, 255), width=2)
    for x, y, c, b in zip(X.ravel(), Y.ravel(), code.ravel(), bad.ravel()):
        x *= S; y *= S
        if c == 0: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 40, 40, 240) if b else (0, 255, 60, 220), outline=(0, 0, 0, 255))
    return im
for id_ in sys.argv[4:]:
    lv = L[id_]; ex = A.get(id_, {}); img = G.map_image(lv)
    X, Y = G.grid(20)
    before = G.current_rule(lv, X, Y, img); g = G.clean_mask(G.ground_mask(lv, ex, img)); after = G.mask_rule(lv, X, Y, g, G.painted_pads(ex))
    bad = (before == 0) & (after != 0)
    a = panel(lv, before, bad, None); b = panel(lv, after, np.zeros_like(bad), ex, g)
    a.save(os.path.join(out, f"before_{id_}.jpg"), quality=84); b.save(os.path.join(out, f"after_{id_}.jpg"), quality=84)
    nb, na = int((before == 0).sum()), int((after == 0).sum())
    why = {k: int(((before == 0) & (after == k)).sum()) for k in (2, 7)}; why[8] = 0
    print(f"{id_}: allowed today {nb}, bad {int(bad.sum())} ({why[2]} next to the road line, {why[7]} on the painted road or off open ground), after {na}, new spots {int(((before != 0) & (after == 0)).sum())}")
