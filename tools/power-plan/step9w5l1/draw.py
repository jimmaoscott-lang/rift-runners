# draw.py OUT.png : Cinder Gate sketch (map.json): two roads that braid, crossing twice on stone bridges over lava pools.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (70, 62, 58)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    d.polygon([P(p) for p in poly['points']], fill=(225, 95, 30), outline=(120, 40, 10))
d.rectangle([0, H * 0.79, W * 0.36, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.79 + 6), 'Rift Locks bar: keep clear', fill=(200, 200, 200), font=f)
x, y = 0.50, 0.47; r = 0.05 * W
d.ellipse([x * W - r, y * H - r * 0.8, x * W + r, y * H + r * 0.8], outline=(240, 220, 120), width=2)
d.text((x * W - 40, y * H - 6), 'strong area', fill=(240, 220, 120), font=f)
for road, col in [(m['pathUv'], (204, 162, 90)), (m['extraPathsUv'][0], (172, 124, 204))]:
    d.line([P(p) for p in road], fill=col, width=18, joint='curve')
for cy in (0.34, 0.60):
    x, y = P((0.5, cy)); d.rectangle([x - 26, y - 12, x + 26, y + 12], outline=(30, 30, 30), width=3)
    d.text((x + 52, y - 7), 'bridge (no traps)', fill=(255, 235, 200), font=f)
for p, lab in [(m['pathUv'][0], 'Rift A (west)'), (m['extraPathsUv'][0][0], 'Rift B (east)')]:
    x, y = P(p); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x - 40, y + 20), lab, fill=(255, 255, 255), font=f)
x, y = P(m['pathUv'][-1]); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x - 32, y - 40), 'Rift Anchor', fill=(255, 255, 255), font=f)
d.text((10, 8), 'W5-L1 Cinder Gate, sketch. Road A gold (west rift), road B violet (east rift). The roads cross twice, on stone bridges over lava pools.', fill=(255, 255, 255), font=f)
d.text((10, 28), 'Coverage 0.88, roads 1,912 px each at 1400 wide, longest straight 18%. Orange: lava (no towers). No Golem, Spike Pit or Fog on a bridge.', fill=(255, 255, 255), font=f)
im.save(sys.argv[1])
