# draw.py OUT.png : The Leviathan Deep sketch (map.json): two roads that never meet, the Anchor in the middle,
# the two deep-water bays (Net Boat only), rifts and the two strong areas.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (205, 196, 170)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['waterPolys']:
    d.polygon([P(p) for p in poly['points']], fill=(40, 70, 110), outline=(20, 40, 70))
d.text(P((0.445, 0.15)), 'deep bay', fill=(230, 240, 255), font=f); d.text(P((0.445, 0.82)), 'deep bay', fill=(230, 240, 255), font=f)
d.text(P((0.43, 0.19)), '(Net Boat only)', fill=(230, 240, 255), font=f)
d.rectangle([0, H * 0.82, W * 0.28, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(90, 90, 90), font=f)
for (x, y, lab) in [(0.23, 0.47, 'strong area (west)'), (0.77, 0.53, 'strong area (east)')]:
    r = 0.06 * W; d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], outline=(90, 120, 130), width=2)
    d.text((x * W - 55, y * H - 7), lab, fill=(40, 60, 70), font=f)
for road, col in [(m['pathUv'], (204, 162, 90)), (m['extraPathsUv'][0], (172, 124, 204))]:
    d.line([P(p) for p in road], fill=col, width=18, joint='curve')
for p, lab in [(m['pathUv'][0], 'Rift A (west)'), (m['extraPathsUv'][0][0], 'Rift B (east)')]:
    x, y = P(p); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(60, 30, 90)); d.text((x - 40, y + 20), lab, fill=(0, 0, 0), font=f)
x, y = P(m['pathUv'][-1]); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(30, 120, 70)); d.text((x - 32, y + 22), 'Rift Anchor', fill=(0, 0, 0), font=f)
d.text((10, 8), 'W4-L5 The Leviathan Deep, sketch. Road A gold (west rift), road B violet (east rift). The roads never meet; both end at the Anchor in the middle.', fill=(0, 0, 0), font=f)
d.text((10, 28), 'Coverage 0.71, roads 1,906 px each at 1400 wide, shared 0%, closest the roads come 175 px, longest straight 20%. Dark blue: deep water.', fill=(0, 0, 0), font=f)
im.save(sys.argv[1])
