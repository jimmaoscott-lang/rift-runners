# mkmaps.py: Titan Forge sketch tries (m1.json). The rift opens in the great forge in the middle of the caldera; one road
# spirals OUT around the forge and then runs to the Rift Anchor on the west edge. Square-ish spiral drawn as a polyline in
# pixels (1600 x 900) so laps stay evenly spaced. Variants: turns, lap gap (px), forge radius, direction.
import json, itertools, math, os
W, H = 1600, 900
cands = []
for turns, gap, r0, cw in itertools.product([1.0, 1.25, 1.5], [95, 120, 150], [70, 95], [True, False]):
    cx, cy = 820, 430
    pts = []
    steps = int(turns * 16) + 1
    for i in range(steps):
        t = i / 16 * 2 * math.pi
        r = r0 + gap * (i / 16)
        a = t if cw else -t
        a += math.pi / 2  # start below the forge
        x = cx + r * math.cos(a) * 1.25
        y = cy + r * math.sin(a) * 0.95
        pts.append([x, y])
    # leave the spiral toward the west edge anchor
    end = pts[-1]
    anchor = [110, 430]
    if end[0] > 400:
        pts.append([end[0], end[1]])
    pts.append([anchor[0] + 70, anchor[1] if abs(end[1] - anchor[1]) < 40 else end[1]])
    pts.append(anchor)
    ok = all(40 <= x <= W - 40 and 40 <= y <= H - 60 for x, y in pts)
    uv = [[round(x / W, 4), round(y / H, 4)] for x, y in pts]
    forge = {'label': 'forge', 'points': [[round((cx + (r0 - 25) * 1.25 * math.cos(k / 12 * 2 * math.pi)) / W, 4), round((cy + (r0 - 25) * 0.95 * math.sin(k / 12 * 2 * math.pi)) / H, 4)] for k in range(12)]}
    cands.append({'name': f'Titan Forge spiral: turns {turns}, lap gap {gap}, forge {r0}, {"cw" if cw else "ccw"}, inside {ok}',
                  'pathUv': uv, 'riftUv': uv[0], 'campUv': uv[-1], 'wardenUv': [0.12, 0.56], 'noBuildPolys': [forge], 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm1.json'), 'w'))
print(len(cands), 'candidates')
