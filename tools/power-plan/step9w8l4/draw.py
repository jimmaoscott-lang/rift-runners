# draw.py MAP.json OUT.png: Leech Hollow sketch. Grey brown = the rim (tower ground, high), lighter brown = the floor of the
# hollow (tower ground, low), dark rust with a pale edge = the slope (no tower), dark violet = the open rift (no tower),
# tan = the one road. A legend sits in the top left corner.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1])); im = Image.new('RGB', (W, H), (104, 92, 88)); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
P = lambda p: (p[0] * W, p[1] * H)
RIM, FLOOR, SLOPE, RIFT, ROAD = (104, 92, 88), (150, 128, 104), (92, 44, 36), (38, 20, 52), (214, 186, 146)
d.polygon([P(p) for p in m['hollowUv']], fill=FLOOR)
for poly in m['noBuildPolys']:
    slope = 'slope' in poly['label']
    d.polygon([P(p) for p in poly['points']], fill=SLOPE if slope else RIFT, outline=(230, 170, 130) if slope else (150, 80, 200))
a = m['pathUv']
# the Lab rounds the road's corners; draw it through the same points with round joints
d.line([P(p) for p in a], fill=ROAD, width=34, joint='curve')
for p in a[1:-1]:
    x, y = P(p); d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=ROAD)
for i in range(len(a) - 1):
    (x0, y0), (x1, y1) = P(a[i]), P(a[i + 1]); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    if L < 70: continue
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    d.polygon([(mx + 12 * ux, my + 12 * uy), (mx - 8 * ux - 7 * uy, my - 8 * uy + 7 * ux), (mx - 8 * ux + 7 * uy, my - 8 * uy - 7 * ux)], fill=(120, 90, 60))
def t(u, v, s, c=(255, 255, 255)): d.text(P((u, v)), s, fill=c, font=f)
def ell(p, r, c):
    x, y = P(p); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
ell(a[0], 17, (140, 50, 190)); ell(a[-1], 18, (40, 160, 90)); ell(m['wardenUv'], 8, (240, 200, 60))
t(a[0][0] + 0.02, 0.105, 'The rift'); t(a[-1][0] - 0.06, a[-1][1] + 0.028, 'Rift Anchor (camp)'); t(m['wardenUv'][0] + 0.01, m['wardenUv'][1] - 0.012, 'Warden')
t(0.70, 0.02, 'The rift edge: no tower')
for (u, v, s) in json.loads(sys.argv[3]) if len(sys.argv) > 3 else []: t(u, v, s, (250, 240, 210))
# legend
lx, ly = 12, 100
d.rectangle([lx - 4, ly - 6, lx + 300, ly + 112], fill=(40, 36, 36), outline=(200, 200, 200))
for k, (c, s) in enumerate([(FLOOR, 'the floor: towers, inside leech reach'), (SLOPE, 'the slope: no tower'), (RIM, 'the rim: towers, safe from leeches'), (ROAD, 'the road'), (RIFT, 'the rift edge: no tower')]):
    d.rectangle([lx, ly + k * 21, lx + 22, ly + k * 21 + 15], fill=c, outline=(230, 230, 230)); d.text((lx + 30, ly + k * 21 - 2), s, fill=(255, 255, 255), font=f)
im.save(sys.argv[2])
