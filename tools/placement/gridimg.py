"""A painting with a u, v grid (lines every 0.05, labels every 0.1) and the traced roads, for tracing outlines.
Usage: python3 -I gridimg.py LEVELS.json OUTDIR id [id ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
from PIL import Image, ImageDraw
L = G.load_levels(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
W, H = 1400, 788
for id_ in sys.argv[3:]:
    lv = L[id_]; im = G.map_image(lv).resize((W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for k in range(21):
        x = k * W / 20; d.line([(x, 0), (x, H)], fill=(255, 255, 255, 150 if k % 2 == 0 else 70), width=1)
        if k % 2 == 0 and 0 < k < 20: d.text((x + 2, 2), f"{k/20:.1f}", fill=(255, 255, 0)); d.text((x + 2, H - 12), f"{k/20:.1f}", fill=(255, 255, 0))
    for k in range(21):
        y = k * H / 20; d.line([(0, y), (W, y)], fill=(255, 255, 255, 150 if k % 2 == 0 else 70), width=1)
        if k % 2 == 0 and 0 < k < 20: d.text((2, y + 2), f"{k/20:.1f}", fill=(255, 255, 0)); d.text((W - 24, y + 2), f"{k/20:.1f}", fill=(255, 255, 0))
    for r in G.roads(lv): d.line([(p[0] * W / G.MAP_W, p[1] * H / G.MAP_H) for p in r], fill=(255, 0, 0, 200), width=2)
    im.save(os.path.join(out, f"grid_{id_}.jpg"), quality=86)
