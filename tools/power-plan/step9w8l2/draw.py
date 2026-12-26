# draw.py MAP.json OUT.png: Null Field sketch. Grey brown = rock (tower ground), dark violet = the open rift (no tower),
# black with a pale edge = the null glass (no tower), tan = the one road. The road crosses over itself once.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1])); im = Image.new('RGB', (W, H), (104, 92, 88)); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']:
    glass = 'glass' in poly['label']
    d.polygon([P(p) for p in poly['points']], fill=(14, 12, 22) if glass else (38, 20, 52), outline=(200, 190, 255) if glass else (150, 80, 200))
a = m['pathUv']
d.line([P(p) for p in a], fill=(214, 186, 146), width=34, joint='curve')
# small arrows: which way creatures walk
for i in range(len(a) - 1):
    (x0, y0), (x1, y1) = P(a[i]), P(a[i + 1]); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    if L < 90: continue
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    d.polygon([(mx + 12 * ux, my + 12 * uy), (mx - 8 * ux - 7 * uy, my - 8 * uy + 7 * ux), (mx - 8 * ux + 7 * uy, my - 8 * uy - 7 * ux)], fill=(120, 90, 60))
def t(u, v, s, c=(255, 255, 255)): d.text(P((u, v)), s, fill=c, font=f)
def ell(p, r, c):
    x, y = P(p); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
ell(a[0], 17, (140, 50, 190)); ell(a[-1], 18, (40, 160, 90)); ell(m['wardenUv'], 8, (240, 200, 60))
t(0.325, 0.105, 'The rift'); t(0.845, 0.44, 'Rift Anchor (camp)'); t(0.895, 0.55, 'Warden')
t(0.62, 0.02, 'The rift edge: no tower'); t(0.02, 0.92, 'The rift: no tower. Rift Locks bar here, keep clear')
t(0.425, 0.12, 'null glass:', (225, 220, 255)); t(0.432, 0.15, 'no tower', (225, 220, 255))
t(0.428, 0.335, 'the crossing', (255, 255, 255)); t(0.405, 0.56, 'strong ground', (250, 240, 210)); t(0.40, 0.71, 'the south road')
t(0.29, 0.395, 'good ground', (250, 240, 210)); t(0.59, 0.395, 'good ground', (250, 240, 210))
t(0.345, 0.225, 'first slanted run'); t(0.515, 0.225, 'second slanted run')
im.save(sys.argv[2])
