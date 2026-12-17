# draw.py OUT.png : Charger Ridge sketch (map.json): two rifts at the top of two ridges, a gorge between, each road runs
# one long straight charge run down its ridge, one switchback, and both meet only at the Rift Anchor on the saddle.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (66, 52, 44)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
d.rectangle([0, H * 0.82, W * 0.28, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(200, 200, 200), font=f)
for poly in m['noBuildPolys']:
    d.polygon([P(p) for p in poly['points']], fill=(18, 12, 10), outline=(230, 110, 40))
for (x, y) in [(0.23, 0.65), (0.77, 0.65)]:
    r = 0.045 * W; d.ellipse([x * W - r, y * H - r * 0.9, x * W + r, y * H + r * 0.9], outline=(240, 220, 120), width=2)
    d.text((x * W - r, y * H - r - 16), 'strong spot', fill=(240, 220, 120), font=f)
for path in [m['pathUv']] + m['extraPathsUv']:
    d.line([P(p) for p in path], fill=(190, 170, 150), width=18, joint='curve')
for k, path in enumerate([m['pathUv']] + m['extraPathsUv']):
    x, y = P(path[0]); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x - 14, y + 20), 'Rift ' + 'AB'[k], fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x + 24, y - 6), 'Rift Anchor (beacon on the saddle)', fill=(255, 255, 255), font=f)
for (u, v, t) in [(0.5, 0.35, 'gorge'), (0.30, 0.32, 'charge run'), (0.70, 0.32, 'charge run'), (0.12, 0.70, 'switchback'), (0.82, 0.70, 'switchback')]:
    x, y = P((u, v)); d.text((x - 30, y), t, fill=(255, 235, 200), font=f)
d.text((10, 8), 'W5-L4 Charger Ridge, sketch. Two rifts at the top of two ridges. Each road runs one long straight charge run down its ridge, then one switchback.', fill=(255, 255, 255), font=f)
d.text((10, 28), 'The roads meet only at the Anchor. Dark: the gorge (no towers). Coverage 0.64 (two separate roads: a tower guards one road). Roads 1,577 px each.', fill=(255, 255, 255), font=f)
im.save(sys.argv[1])
