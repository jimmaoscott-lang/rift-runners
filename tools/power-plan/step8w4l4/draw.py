# draw.py OUT.png : the Barnacle Wreck sketch (map.json) with both feeder roads, the shared road, rifts, Anchor and strong areas.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open('map.json'))
im = Image.new('RGB', (W, H), (196, 214, 220)); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = ImageFont.load_default()
P = lambda p: (p[0] * W, p[1] * H)
d.rectangle([0, H * 0.82, W * 0.28, H], outline=(150, 150, 150), width=2); d.text((10, H * 0.82 + 6), 'Rift Locks bar: keep clear', fill=(90, 90, 90), font=f)
d.polygon([P((0.82, 0.30)), P((0.97, 0.22)), P((0.98, 0.62)), P((0.84, 0.70))], outline=(120, 90, 60), fill=(170, 150, 120)); d.text(P((0.85, 0.45)), 'the wreck (hull)', fill=(60, 40, 20), font=f)
for (x, y, lab) in [(0.49, 0.48, 'strong area 1'), (0.65, 0.40, 'strong area 2')]:
    r = 0.06 * W; d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], outline=(90, 120, 130), width=2)
    d.text((x * W - 42, y * H - 7), lab, fill=(40, 60, 70), font=f)
for road, col in [(m['extraPathsUv'][0], (172, 124, 204)), (m['pathUv'], (204, 162, 90))]:
    d.line([P(p) for p in road], fill=col, width=18, joint='curve')
for p, lab in [(m['pathUv'][0], 'Rift A'), (m['extraPathsUv'][0][0], 'Rift B')]:
    x, y = P(p); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(60, 30, 90)); d.text((x - 6, y + 20), lab, fill=(0, 0, 0), font=f)
x, y = P(m['pathUv'][-1]); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(30, 120, 70)); d.text((x - 30, y + 20), 'Rift Anchor', fill=(0, 0, 0), font=f)
d.text((10, 8), 'W4-L4 Barnacle Wreck, sketch. Road A gold (upper rift mouth), road B violet (lower mouth). They meet early; one shared road then folds up and down three times to the Anchor.', fill=(0, 0, 0), font=f)
d.text((10, 28), 'Coverage 0.90, roads 1,945 and 1,955 px at 1400 wide, shared 86%, longest straight 21%. Circles: the two strong areas (the bigger first).', fill=(0, 0, 0), font=f)
im.save(sys.argv[1])
