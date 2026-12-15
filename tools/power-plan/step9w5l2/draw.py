# draw.py OUT.png : Lava Steps sketch (map.json): one road that steps down to the east cliff and steps back to the shrine.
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
for poly in m['bridgePolys']:
    d.polygon([P(p) for p in poly['points']], outline=(30, 30, 30), width=3)
d.rectangle([0, H * 0.79, W * 0.36, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.79 + 6), 'Rift Locks bar: keep clear', fill=(200, 200, 200), font=f)
x, y = 0.75, 0.49; r = 0.035 * W
d.ellipse([x * W - r, y * H - r * 0.9, x * W + r, y * H + r * 0.9], outline=(240, 220, 120), width=2)
d.text((x * W + r + 6, y * H - 6), 'strong ledge', fill=(240, 220, 120), font=f)
d.line([P(p) for p in m['pathUv']], fill=(204, 162, 90), width=18, joint='curve')
x, y = P(m['pathUv'][0]); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x - 10, y + 20), 'Rift', fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x - 60, y - 40), 'Shrine (Rift Anchor)', fill=(255, 255, 255), font=f)
x, y = P((0.57, 0.33)); d.text((x + 30, y - 32), 'bridge (no traps)', fill=(255, 235, 200), font=f)
x, y = P((0.53, 0.06)); d.text((x + 30, y), 'lava fall', fill=(255, 235, 200), font=f)
x, y = P((0.68, 0.53)); d.text((x - 30, y - 6), 'lava pool', fill=(60, 20, 0), font=f)
for k, p in enumerate([(0.14, 0.16), (0.34, 0.245), (0.54, 0.33), (0.74, 0.415)], 1):
    x, y = P(p); d.text((x - 20, y - 26), f'step {k}', fill=(255, 255, 255), font=f)
for k, p in enumerate([(0.80, 0.585), (0.71, 0.67), (0.63, 0.755), (0.54, 0.84)], 5):
    x, y = P(p); d.text((x - 10, y + 12), f'step {k}', fill=(255, 255, 255), font=f)
d.text((10, 8), 'W5-L2 Lava Steps, sketch. One rift (top left). The road steps down east in four steps, turns at the east cliff, and steps back west to the shrine.', fill=(255, 255, 255), font=f)
d.text((10, 28), 'Coverage 0.89, road 2,272 px at 1400 wide (sim units), longest straight 13%. Orange: lava (no towers). No Golem, Spike Pit or Fog on the bridge.', fill=(255, 255, 255), font=f)
im.save(sys.argv[1])
