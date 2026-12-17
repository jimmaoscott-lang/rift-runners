# draw.py MAP.json OUT.png "caption": Titan Forge sketch. The rift opens in the great forge in the middle; one road spirals
# out around the forge and runs to the Rift Anchor on the west edge.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1]))
im = Image.new('RGB', (W, H), (66, 52, 44)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
d.rectangle([0, H * 0.82, W * 0.33, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(200, 200, 200), font=f)
for poly in m['noBuildPolys']:
    d.polygon([P(p) for p in poly['points']], fill=(200, 80, 20), outline=(255, 180, 60))
for path in [m['pathUv']] + m.get('extraPathsUv', []):
    d.line([P(p) for p in path], fill=(190, 170, 150), width=18, joint='curve')
x, y = P(m['riftUv']); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x + 20, y - 8), 'Rift (in the forge)', fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x - 10, y + 22), 'Rift Anchor', fill=(255, 255, 255), font=f)
for i, t in enumerate(sys.argv[3].split('|')):
    d.text((10, 8 + 20 * i), t, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
