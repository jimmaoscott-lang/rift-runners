# draw.py MAP.json OUT.png "caption|line 2": Overlord Spire sketch (from the Storm Gantry tool). Grey = gantry floor (tower ground), blue = open sky
# (no tower of any kind), tan = roads.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1]))
im = Image.new('RGB', (W, H), (120, 124, 132)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    spire = 'spire' == poly['label'].split(': ')[-1].replace('the ', '')
    d.polygon([P(p) for p in poly['points']], fill=(60, 50, 80) if spire else (110, 170, 225))
    if spire: d.text((P(poly['points'][0])[0] + 70, 8), 'the spire', fill=(255, 255, 255), font=f)
for poly in m.get('bridgePolys', []):
    d.polygon([P(p) for p in poly['points']], outline=(255, 255, 255))
for path in [m['pathUv']] + m.get('extraPathsUv', []):
    d.line([P(p) for p in path], fill=(205, 180, 140), width=18, joint='curve')
d.rectangle([0, H * 0.82, W * 0.33, H], outline=(40, 40, 40), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(20, 20, 20), font=f)
for r, t in [(m['riftUv'], 'Rift (spire gate)'), *[(q, 'Rift B') for q in m.get('extraRiftsUv', [])]]:
    x, y = P(r); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x - 20, y + 18), t, fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x + 22, y - 8), 'Rift Anchor (beacon)', fill=(255, 255, 255), font=f)
x, y = P(m['wardenUv']); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 200, 60)); d.text((x + 10, y - 8), 'Warden', fill=(20, 20, 20), font=f)
for i, t in enumerate(sys.argv[3].split('|')):
    d.text((10, 215 + 20 * i), t, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
