# draw.py OUT.png : the Siren Reef sketch (map.json) with both roads, the rifts, the Anchor and the two strong areas.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (196, 214, 220)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
for (x, y, lab) in [(0.40, 0.50, 'strong area 1'), (0.64, 0.51, 'strong area 2')]:
    r = 0.06 * W; d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], outline=(90, 120, 130), width=2)
    d.text((x * W - 42, y * H - 7), lab, fill=(40, 60, 70), font=f)
for road, col in [(m['extraPathsUv'][0], (172, 124, 204)), (m['pathUv'], (204, 162, 90))]:
    d.line([P(p) for p in road], fill=col, width=18, joint='curve')
for p, lab in [(m['pathUv'][0], 'Rift A'), (m['extraPathsUv'][0][0], 'Rift B')]:
    x, y = P(p); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(60, 30, 90)); d.text((x - 6, y + 20), lab, fill=(0, 0, 0), font=f)
x, y = P(m['pathUv'][-1]); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(30, 120, 70)); d.text((x - 30, y + 20), 'Rift Anchor', fill=(0, 0, 0), font=f)
d.text((10, 8), 'W4-L3 Siren Reef, sketch. Road A gold (upper rift mouth), road B violet (lower mouth). The channels braid: they cross four times, then meet and run together to the Anchor.', fill=(0, 0, 0), font=f)
d.text((10, 28), 'Coverage 0.86, roads 1,864 and 1,869 px at 1400 wide, shared 21%, longest straight 26% (the last run to the Anchor). Circles: the two equal strong areas.', fill=(0, 0, 0), font=f)
im.save(sys.argv[1])
