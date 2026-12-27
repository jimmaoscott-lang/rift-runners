"""W8-L3 trace step 1 (Dec 27, 2026): the one Hydra Pools road, from its centre line measured on the painting.
The road is one pale curve with no straight corners, so it was measured by machine and checked by eye on the overlay:
centre_mask.py picks the pale road colour and gives every road pixel its distance to the road's edge (dist.npy);
centre_walk.py walks along the ridge of that distance from (505, 165) to (1164, 469) in 6 px steps (cl.npy).
The points below are that walk, one every 60 to 75 px (closer at the two tight bends), plus the rift end above it
(the swirl's centre is (505, 65)) and the camp end below it (the lamp's round base, centre (1107, 577)).
Writes fit_paths.json [road] and overlay.png (not kept)."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
CAMP = (1110, 570)
ROAD = [(505, 70), (505, 150), (505, 213), (500, 250), (473, 272), (402, 288), (326, 305), (264, 342), (243, 406), (289, 461), (361, 491),
        (431, 507), (508, 521), (580, 526), (652, 526), (730, 524), (801, 515), (878, 499), (944, 471), (1001, 427), (1019, 380),
        (1012, 335), (980, 293), (965, 255), (985, 235), (1058, 229), (1115, 236), (1147, 272), (1159, 313), (1166, 385),
        (1165, 450), (1152, 520), CAMP]
pts = [(x / PW, y / PH) for x, y in ROAD]
img = Image.open(sys.argv[1]).convert('RGB'); S = 2; img = img.resize((PW * S, PH * S)); d = ImageDraw.Draw(img)
c = catmull(pts, 12)
print('road', len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
d.line([(x * PW / MAP_W * S, y * PH / MAP_H * S) for x, y in c], fill=(255, 40, 40), width=2)
for x, y in ROAD: d.ellipse([x * S - 3, y * S - 3, x * S + 3, y * S + 3], outline=(0, 0, 255))
img.save(os.environ.get('OVERLAY', 'overlay.png')); json.dump([[[round(u, 4), round(v, 4)] for u, v in pts]], open('fit_paths.json', 'w'), indent=0)
