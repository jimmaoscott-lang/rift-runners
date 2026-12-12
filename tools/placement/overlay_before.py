"""Before picture: every spot the game allows today (green dots, 20 px grid) over the painting, roads in thin red.
Usage: python3 -I overlay_before.py LEVELS.json OUTDIR [ids...]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
from PIL import Image, ImageDraw
L = G.load_levels(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
ids = sys.argv[3:] or list(L)
for id_ in ids:
    lv = L[id_]; img = G.map_image(lv); base = img.resize((G.MAP_W, G.MAP_H))
    X, Y = G.grid(20); code = G.current_rule(lv, X, Y, img)
    d = ImageDraw.Draw(base, 'RGBA')
    for r in G.roads(lv): d.line([tuple(p) for p in r], fill=(255, 0, 0, 255), width=2)
    for x, y, c in zip(X.ravel(), Y.ravel(), code.ravel()):
        if c == 0: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(0, 255, 60, 230), outline=(0, 0, 0, 255))
        elif c == 6: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 140, 0, 200))
    base.resize((1200, 675)).save(os.path.join(out, f"before_{id_}.jpg"), quality=85)
    print(id_, 'allowed', int((code == 0).sum()), 'of', code.size)
