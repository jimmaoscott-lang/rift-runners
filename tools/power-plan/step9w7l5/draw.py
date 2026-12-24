# draw.py MAP.json OUT.png "caption|line 2": Keeper Throne sketch. Grey = stone floor (tower ground), dark grey = the
# north wall, gold = the throne steps (no tower), dark teal = the sunken floor (no tower), tan = the road.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1]))
im = Image.new('RGB', (W, H), (128, 126, 118)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    lab = poly['label'].lower(); col = (58, 56, 60) if 'wall' in lab else (196, 160, 70) if 'throne' in lab or 'step' in lab else (30, 88, 100)
    d.polygon([P(p) for p in poly['points']], fill=col, outline=(30, 30, 30))
    xs = [p[0] for p in poly['points']]; ys = [p[1] for p in poly['points']]
    x, y = P((min(xs), min(ys)))
    if 'sunken' in lab: d.text((x + 10, y + 6), 'sunken floor: no tower', fill=(255, 255, 255), font=f)
    if 'throne' in lab or 'step' in lab: d.text((x + 8, y + 22), 'throne steps:', fill=(30, 20, 5), font=f); d.text((x + 8, y + 38), 'no tower', fill=(30, 20, 5), font=f)
for path in [m['pathUv']] + m.get('extraPathsUv', []):
    d.line([P(p) for p in path], fill=(205, 180, 140), width=18, joint='curve')
d.rectangle([0, H * 0.82, W * 0.33, H], outline=(240, 240, 240), width=2); d.text((10, H * 0.93), 'Rift Locks bar: keep clear', fill=(255, 255, 255), font=f)
x, y = P(m['riftUv']); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x + 150, y - 8), 'Rift (the one door, behind the throne)', fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x + 26, y - 8), 'Rift Anchor', fill=(255, 255, 255), font=f)
if 'wardenUv' in m:
    x, y = P(m['wardenUv']); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 200, 60)); d.text((x + 14, y - 8), 'Warden', fill=(20, 20, 20), font=f)
for t, p in [('the long stretch (every creature walks it)', (0.37, 0.415)), ('strong ground', (0.62, 0.56)), ('strong ground', (0.30, 0.35))]:
    d.text(P(p), t, fill=(20, 20, 20), font=f)
for i, t in enumerate(sys.argv[3].split('|')):
    d.text((W * 0.80, H * 0.20 + 20 * i), t, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
