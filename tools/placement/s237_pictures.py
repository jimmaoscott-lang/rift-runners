"""S-237 (Test 113, Dec 15): Cinder Gate (W5-L1) tower spots as the synced game checks them, and their section on placement-check.html.
Big green dots are tower spots (20 px grid). Shaded cells are not open ground; thin yellow lines are the no-build outlines (the lava pools).
Usage: python3 -I s237_pictures.py LEVELS.json   (LEVELS.json from dump_levels.mts run in the Studio folder)
Rerun after build_page.py, s191_pictures.py and s200_pictures.py (build_page.py rewrites the page)."""
import sys, os, json, re, html
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geom as G
from PIL import Image, ImageDraw
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
LV = G.load_levels(sys.argv[1]); id_ = 'w5-l1'; lv = LV[id_]
EX = json.load(open(os.path.join(HERE, 'areas.json')))[id_]
out = os.path.join(ROOT, 'placement-check'); os.makedirs(out, exist_ok=True)
xs, ys = np.meshgrid(np.arange(20, 1600, 20).astype(float), np.arange(20, 900, 20).astype(float))
g = G.clean_mask(G.ground_mask(lv, EX, G.map_image(lv)))
ok = G.mask_rule(lv, xs, ys, g, G.painted_pads(EX)) == 0
im = G.map_image(lv).resize((1600, 900)); d = ImageDraw.Draw(im, 'RGBA')
for j, i in zip(*np.nonzero(~g)): d.rectangle([i * 10, j * 10, i * 10 + 10, j * 10 + 10], fill=(0, 0, 0, 70))
for p in lv['polys']: d.line([(u * 1600, v * 900) for u, v in p['points'] + p['points'][:1]], fill=(255, 255, 0, 170), width=2)
for x, y, a in zip(xs.ravel(), ys.ravel(), ok.ravel()):
    if a: d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(0, 255, 60, 235), outline=(0, 0, 0, 255), width=1)
im.resize((1000, 563), Image.LANCZOS).save(os.path.join(out, f's237_{id_}.jpg'), quality=74)
n = int(ok.sum()); near = int((ok & (G.road_dist(lv, xs, ys) < 160)).sum())
print(f'{id_}: {n} tower spots, {near} within 160 px of a road')
block = ('<!-- S-237 -->\n<h1 style="margin-top:28px">S-237: Cinder Gate (W5-L1) tower ground, as synced (Test 113)</h1>\n'
         '<p>Big green dots are spots where a tower can stand, 20 px apart, as the game checks them. Shaded cells are not open ground; '
         'thin yellow lines are the lava pools (no tower on lava). Trail defenders (Spike Pit, Stone Golem, Gravity Snare, Poison Fog) go on the road, '
         'but never on the two bridges. Tap around the live level and tell Claude about any spot that looks wrong.</p>\n'
         f'<section><h2>W5 L1: Cinder Gate</h2><p>Tower spots: {n}. Spots near the road (within 160 px): {near}.</p>'
         f'<figure><img loading="lazy" src="placement-check/s237_{id_}.jpg" alt="Cinder Gate tower spots"><figcaption>Cinder Gate, Studio 6a510fe</figcaption></figure></section>\n<!-- /S-237 -->')
page = os.path.join(ROOT, 'placement-check.html'); t = open(page).read()
if '<!-- S-237 -->' in t:
    t = re.sub(r'<!-- S-237 -->.*?<!-- /S-237 -->', lambda m: block, t, flags=re.S)
else:
    t = t.replace('<h1>Tower placement check</h1>', '<h1>Tower placement check</h1>\n' + block, 1)
open(page, 'w').write(t)
