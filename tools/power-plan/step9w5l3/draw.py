# draw.py OUT.png : Obsidian Hall sketch (map.json): two rifts, two side galleries, one nave down to the dais.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (52, 50, 58)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
d.rectangle([0, H * 0.82, W * 0.28, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(200, 200, 200), font=f)
for poly in m['noBuildPolys']:
    d.polygon([P(p) for p in poly['points']], fill=(20, 18, 26), outline=(150, 110, 220))
x, y = 0.45, 0.52; r = 0.04 * W
d.ellipse([x * W - r, y * H - r * 0.9, x * W + r, y * H + r * 0.9], outline=(240, 220, 120), width=2)
d.text((x * W - r - 20, y * H - r - 14), 'strong spot: nave floor', fill=(240, 220, 120), font=f)
for path in [m['pathUv']] + m['extraPathsUv']:
    d.line([P(p) for p in path], fill=(170, 165, 180), width=18, joint='curve')
for k, path in enumerate([m['pathUv']] + m['extraPathsUv']):
    x, y = P(path[0]); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(120, 40, 160)); d.text((x - 14, y + 20), 'Rift ' + 'AB'[k], fill=(255, 255, 255), font=f)
x, y = P(m['campUv']); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(40, 160, 90)); d.text((x + 24, y - 6), 'Dais (Rift Anchor)', fill=(255, 255, 255), font=f)
x, y = P((0.50, 0.34)); d.text((x - 26, y - 30), 'the join', fill=(255, 235, 200), font=f)
x, y = P((0.20, 0.30)); d.text((x - 40, y), 'west gallery', fill=(255, 235, 200), font=f)
x, y = P((0.80, 0.30)); d.text((x - 30, y), 'east gallery', fill=(255, 235, 200), font=f)
x, y = P((0.50, 0.70)); d.text((x - 20, y), 'nave', fill=(255, 235, 200), font=f)
d.text((10, 8), 'W5-L3 Obsidian Hall, sketch. Two rifts high on the walls. Each road loops through its side gallery; they join at the head of the nave and wind down to the dais.', fill=(255, 255, 255), font=f)
d.text((10, 28), 'Coverage 0.96, roads 2,309 and 2,300 px at 1400 wide (sim units), 57% shared, longest straight 20%. Dark ovals: obsidian pillars (no towers).', fill=(255, 255, 255), font=f)
im.save(sys.argv[1])
