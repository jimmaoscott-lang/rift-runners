# draw.py MAP.json OUT.png ['[[u, v, "label"], ...]']: the Heart of the Rift sketch. Grey brown = open rock (tower ground), dark violet =
# the open rift and the pit (no tower), tan = the two ways in and the last road, pale violet = the Heart's own way out of the pit.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1400, 788
m = json.load(open(sys.argv[1])); im = Image.new('RGB', (W, H), (104, 92, 88)); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
P = lambda p: (p[0] * W, p[1] * H)
RIFT, ROAD, OWN = (38, 20, 52), (214, 186, 146), (196, 160, 214)
for poly in m['noBuildPolys']: d.polygon([P(p) for p in poly['points']], fill=RIFT, outline=(170, 90, 220))
def road(a, c, w):
    d.line([P(p) for p in a], fill=c, width=w, joint='curve')
    for p in a[1:-1]: x, y = P(p); d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=c)
road(m['extraPathsUv'][1][:3], OWN, 30)
for a in (m['pathUv'], m['extraPathsUv'][0]): road(a, ROAD, 34)
for a in (m['pathUv'], m['extraPathsUv'][0][:3], m['extraPathsUv'][1][:2]):
    for i in range(len(a) - 1):
        (x0, y0), (x1, y1) = P(a[i]), P(a[i + 1]); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
        if L < 40: continue
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        d.polygon([(mx + 12 * ux, my + 12 * uy), (mx - 8 * ux - 7 * uy, my - 8 * uy + 7 * ux), (mx - 8 * ux + 7 * uy, my - 8 * uy - 7 * ux)], fill=(120, 90, 60))
def t(u, v, s, c=(255, 255, 255)): d.text(P((u, v)), s, fill=c, font=f)
def ell(p, r, c): x, y = P(p); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
ell(m['pathUv'][0], 17, (140, 50, 190)); ell(m['extraPathsUv'][0][0], 17, (140, 50, 190)); ell(m['campUv'], 18, (40, 160, 90)); ell(m['wardenUv'], 8, (240, 200, 60))
a, b = m['pathUv'][0], m['extraPathsUv'][0][0]
t(a[0] + .02, .055, 'the west rift'); t(b[0] + .02, .055, 'the east rift'); t(m['campUv'][0] - .06, m['campUv'][1] + .03, 'Rift Anchor (camp)'); t(m['wardenUv'][0] + .012, m['wardenUv'][1] - .01, 'Warden')
pc = m['noBuildPolys'][1]['points']; t(sum(p[0] for p in pc) / len(pc) - .075, sum(p[1] for p in pc) / len(pc) + .01, 'the pit: the Heart, no tower')
for (u, v, s) in json.loads(sys.argv[3]) if len(sys.argv) > 3 else []: t(u, v, s, (250, 240, 210))
im.save(sys.argv[2])
