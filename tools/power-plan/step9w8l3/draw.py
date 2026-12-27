# draw.py MAP.json OUT.png: Hydra Pools sketch. Grey brown = rock (tower ground), dark violet = the open rift (no tower),
# deep teal with a pale edge = the pool (no tower), tan = the one road.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1])); im = Image.new('RGB', (W, H), (104, 92, 88)); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    water = 'pool' in poly['label']
    d.polygon([P(p) for p in poly['points']], fill=(18, 70, 84) if water else (38, 20, 52), outline=(150, 220, 225) if water else (150, 80, 200))
a = m['pathUv']
# the Lab rounds the road's corners; draw it through the same points with round joints
d.line([P(p) for p in a], fill=(214, 186, 146), width=34, joint='curve')
for p in a[1:-1]:
    x, y = P(p); d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=(214, 186, 146))
for i in range(len(a) - 1):
    (x0, y0), (x1, y1) = P(a[i]), P(a[i + 1]); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    if L < 70: continue
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    d.polygon([(mx + 12 * ux, my + 12 * uy), (mx - 8 * ux - 7 * uy, my - 8 * uy + 7 * ux), (mx - 8 * ux + 7 * uy, my - 8 * uy - 7 * ux)], fill=(120, 90, 60))
def t(u, v, s, c=(255, 255, 255)): d.text(P((u, v)), s, fill=c, font=f)
def ell(p, r, c):
    x, y = P(p); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
ell(a[0], 17, (140, 50, 190)); ell(a[-1], 18, (40, 160, 90)); ell(m['wardenUv'], 8, (240, 200, 60))
t(a[0][0] + 0.02, 0.105, 'The rift'); t(a[-1][0] - 0.05, a[-1][1] + 0.03, 'Rift Anchor (camp)'); t(m['wardenUv'][0] + 0.01, m['wardenUv'][1] - 0.012, 'Warden')
t(0.62, 0.02, 'The rift edge: no tower')
t(0.39, 0.49, 'the pool: no tower', (215, 245, 245))
t(0.40, 0.25, 'north shore: open rock,', (250, 240, 210)); t(0.40, 0.28, 'only a long reach crosses the water', (250, 240, 210))
t(0.745, 0.46, 'strong', (250, 240, 210)); t(0.745, 0.49, 'ground', (250, 240, 210))
t(0.40, 0.72, 'the south shore road'); t(0.05, 0.49, 'the west bend'); t(0.865, 0.42, 'the way out')
t(0.70, 0.235, 'the round bend')
im.save(sys.argv[2])
