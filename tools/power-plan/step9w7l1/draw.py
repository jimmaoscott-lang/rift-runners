# draw.py MAP.json OUT.png "caption|line 2": Vault Gate sketch. Grey = stone floor (tower ground), dark teal = the sunken
# floor (flooded, no tower of any kind), dark grey = the gate wall, tan = roads (the road forks at the gate and joins again).
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1]))
im = Image.new('RGB', (W, H), (128, 126, 118)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    wall = 'wall' in poly['label']
    d.polygon([P(p) for p in poly['points']], fill=(58, 56, 60) if wall else (30, 88, 100))
    x, y = P(poly['points'][0]); d.text((x + 10, y + 6), 'gate wall' if wall else 'sunken floor (water): no tower', fill=(255, 255, 255), font=f)
for path in [m['pathUv']] + m.get('extraPathsUv', []):
    d.line([P(p) for p in path], fill=(205, 180, 140), width=18, joint='curve')
d.rectangle([0, H * 0.82, W * 0.33, H], outline=(240, 240, 240), width=2); d.text((10, H * 0.93), 'Rift Locks bar: keep clear', fill=(255, 255, 255), font=f)
x, y = P(m['riftUv']); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x + 22, y - 8), 'Rift (the vault gate)', fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x - 60, y + 22), 'Rift Anchor', fill=(255, 255, 255), font=f)
x, y = P(m['wardenUv']); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 200, 60)); d.text((x - 62, y - 8), 'Warden', fill=(20, 20, 20), font=f)
for t, p in [('fork', (0.51, 0.20)), ('west road', (0.10, 0.42)), ('east road', (0.80, 0.42)), ('join', (0.51, 0.62))]:
    d.text(P(p), t, fill=(20, 20, 20), font=f)
for i, t in enumerate(sys.argv[3].split('|')):
    d.text((W * 0.62, H * 0.90 + 20 * i), t, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
