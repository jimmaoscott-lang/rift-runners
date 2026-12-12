"""Draws bands at several distances from the traced road line over a painting, to read the painted road's width.
Usage: python3 -I bands.py LEVELS.json OUTDIR id [id ...]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
from PIL import Image, ImageDraw
L = G.load_levels(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for id_ in sys.argv[3:]:
    lv = L[id_]; base = G.map_image(lv).resize((G.MAP_W, G.MAP_H))
    X, Y = np.meshgrid(np.arange(G.MAP_W), np.arange(G.MAP_H))
    d = G.road_dist(lv, X.astype(float), Y.astype(float))
    a = np.asarray(base).copy()
    for r, c in ((24, (255, 255, 0)), (32, (255, 0, 255)), (40, (0, 255, 255)), (48, (255, 0, 0))):
        m = np.abs(d - r) < 1.2; a[m] = c
    Image.fromarray(a).save(os.path.join(out, f"band_{id_}.jpg"), quality=88)
