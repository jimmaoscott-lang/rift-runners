# mkmaps2.py: Titan Forge round 2 (m2.json). A square spiral that fills the caldera: the rift in the forge at the middle,
# the road winds out one and a quarter turns and ends at the Rift Anchor on a ledge at the upper west edge. Corners cut 30 px.
# Variants: lap gap and the first lap's size.
import json, itertools, os
W, H = 1600, 900
def chamfer(pts, c=30):
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        import math
        d0 = math.hypot(x1 - x0, y1 - y0); d2 = math.hypot(x2 - x1, y2 - y1)
        a = min(c, d0 / 2, d2 / 2)
        out.append([x1 - (x1 - x0) / d0 * a, y1 - (y1 - y0) / d0 * a]); out.append([x1 + (x2 - x1) / d2 * a, y1 + (y2 - y1) / d2 * a])
    out.append(pts[-1]); return out
cands = []
for gap, first, top in itertools.product([120, 140, 160], [110, 140], [150, 190]):
    cx, cy = 820, 460
    p = [[cx, cy], [cx + first, cy], [cx + first, cy + gap], [cx - gap, cy + gap], [cx - gap, cy - gap],
         [cx + first + gap, cy - gap], [cx + first + gap, cy + 2 * gap], [cx - 2 * gap, cy + 2 * gap], [cx - 2 * gap, top], [150, top], [150, 300]]
    p = chamfer(p)
    ok = all(40 <= x <= W - 40 and 40 <= y <= H - 60 for x, y in p) and not any(x < 530 and y > 730 for x, y in p)
    uv = [[round(x / W, 4), round(y / H, 4)] for x, y in p]
    r = 70
    forge = {'label': 'forge', 'points': [[round((cx - 40 + r * 1.2 * __import__('math').cos(k / 12 * 6.2832)) / W, 4), round((cy - 40 + r * __import__('math').sin(k / 12 * 6.2832)) / H, 4)] for k in range(12)]}
    cands.append({'name': f'Titan Forge square spiral: gap {gap}, first {first}, top {top}, ok {ok}', 'pathUv': uv, 'riftUv': uv[0], 'campUv': uv[-1],
                  'wardenUv': [0.14, 0.40], 'noBuildPolys': [forge], 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm2.json'), 'w')); print(len(cands))
