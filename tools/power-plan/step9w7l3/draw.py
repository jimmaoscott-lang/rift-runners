# draw.py MAP.json OUT.png "caption|line 2": Gilded Crypt sketch. Grey = stone floor (tower ground), dark grey = the
# north wall, dark teal = the sunken floor (no tower), gold squares = gold statues (no tower), tan = roads.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1]))
im = Image.new('RGB', (W, H), (128, 126, 118)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    lab = poly['label']; col = (58, 56, 60) if 'wall' in lab else (212, 168, 50) if 'statue' in lab else (30, 88, 100)
    d.polygon([P(p) for p in poly['points']], fill=col, outline=(30, 30, 30))
    x, y = P(poly['points'][0])
    if 'sunken' in lab: d.text((x + 10, y + 6), 'sunken floor: no tower', fill=(255, 255, 255), font=f)
for path in [m['pathUv']] + m.get('extraPathsUv', []):
    d.line([P(p) for p in path], fill=(205, 180, 140), width=18, joint='curve')
d.rectangle([0, H * 0.82, W * 0.33, H], outline=(240, 240, 240), width=2); d.text((10, H * 0.93), 'Rift Locks bar: keep clear', fill=(255, 255, 255), font=f)
rifts = [(P(m['riftUv']), 'Rift (the west door)', 22, -8), (P(m['extraRiftsUv'][0]), 'Rift (the north door)', 22, -8), (P(m['extraRiftsUv'][1]), 'Rift (the east door)', -170, -30)]
for (x, y), t, dx, dy in rifts:
    d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x + dx, y + dy), t, fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x - 110, y - 8), 'Rift Anchor', fill=(255, 255, 255), font=f)
x, y = P(m['wardenUv']); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 200, 60)); d.text((x - 62, y - 8), 'Warden', fill=(20, 20, 20), font=f)
for t, p in [('west road', (0.17, 0.115)), ('north road', (0.495, 0.20)), ('east road', (0.72, 0.115)), ('first join', (0.455, 0.565)), ('second join', (0.655, 0.695)), ('one last road', (0.86, 0.80)), ('gold statue', (0.285, 0.27))]:
    d.text(P(p), t, fill=(20, 20, 20), font=f)
for i, t in enumerate(sys.argv[3].split('|')):
    d.text((W * 0.02, H * 0.66 + 20 * i), t, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
