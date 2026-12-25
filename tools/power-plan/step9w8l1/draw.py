# draw.py MAP.json OUT.png: Rift Edge sketch. Dark brown = basalt (tower ground), black purple = the rift (no tower),
# tan = the two roads, thin violet line between them = the crack.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1])); im = Image.new('RGB', (W, H), (104, 92, 88)); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
P = lambda p: (p[0] * W, p[1] * H)
for poly in m['noBuildPolys']: d.polygon([P(p) for p in poly['points']], fill=(38, 20, 52), outline=(150, 80, 200))
a, b = m['pathUv'], m['extraPathsUv'][0]
for r, c in ((a, (214, 186, 146)), (b, (190, 156, 112))): d.line([P(p) for p in r], fill=c, width=34, joint='curve')
crack = [(0.24, 0.30), (0.56, 0.30), (0.56, 0.56), (0.78, 0.56), (0.78, 0.82), (0.605, 0.82)]
d.line([P(p) for p in crack], fill=(170, 70, 230), width=7, joint='curve')
def t(u, v, s, c=(255, 255, 255)): d.text(P((u, v)), s, fill=c, font=f)
def ell(p, r, c):
    x, y = P(p); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
ell(a[0], 17, (140, 50, 190)); ell(b[0], 17, (140, 50, 190)); ell(a[-1], 18, (40, 160, 90)); ell(m['wardenUv'], 8, (240, 200, 60))
t(0.26, 0.055, 'North rift (outside road)'); t(0.005, 0.385, 'West rift (inside road)'); t(0.42, 0.88, 'Rift Anchor (camp)'); t(0.555, 0.885, 'Warden')
t(0.62, 0.02, 'The rift edge: no tower'); t(0.02, 0.92, 'The rift: no tower. Rift Locks bar here, keep clear')
t(0.27, 0.165, 'Outside road'); t(0.27, 0.375, 'Inside road'); t(0.30, 0.285, 'the crack', (255, 220, 255))
t(0.635, 0.68, 'strong ground', (250, 240, 210)); t(0.62, 0.42, 'good ground', (250, 240, 210)); t(0.40, 0.47, 'good ground', (250, 240, 210))
im.save(sys.argv[2])
