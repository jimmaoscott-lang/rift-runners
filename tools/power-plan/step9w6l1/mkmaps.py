# mkmaps.py: Skyport Docks sketch tries (m1.json). Floating docks in open sky. Rift A on the west dock, rift B on the east
# dock. Each road crosses open sky on a long sky bridge to the central hub, where the roads join; one trunk crosses a
# second sky bridge to the south dock and zigzags to the Rift Anchor. Sky is no-build (no tower of any kind) and every
# sky bridge is a bridge (no trail defender). Variants: hub size, how far the docks sit from the hub (sky width),
# trunk zigzags, and the side docks' height.
import json, itertools, os
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for hub, gap, zz, side in itertools.product([0.10, 0.13], [0.10, 0.16], [1, 2], ['high', 'low']):
    wy0, wy1 = (0.04, 0.42) if side == 'high' else (0.14, 0.52)
    ey0, ey1 = (0.14, 0.52) if side == 'high' else (0.04, 0.42)
    hx0, hx1, hy0, hy1 = 0.5 - hub * 1.3, 0.5 + hub * 1.3, 0.50 - hub, 0.50 + hub
    wx1 = hx0 - gap; ex0 = hx1 + gap
    sy0 = hy1 + gap * 0.9  # south dock top
    # road A
    a = [[0.03, wy0 + 0.06], [wx1 - 0.06, wy0 + 0.06], [wx1 - 0.06, wy1 - 0.06], [hx0 + 0.04, 0.50]]
    b = [[0.97, ey0 + 0.06], [ex0 + 0.06, ey0 + 0.06], [ex0 + 0.06, ey1 - 0.06], [hx1 - 0.04, 0.50]]
    trunk = [[0.50, 0.50], [0.50, sy0 + 0.05]]
    if zz == 1:
        trunk += [[0.36, sy0 + 0.05], [0.36, 0.90], [0.50, 0.90]]
    else:
        trunk += [[0.64, sy0 + 0.05], [0.64, sy0 + 0.13], [0.36, sy0 + 0.13], [0.36, 0.92], [0.50, 0.92]]
    A = [[round(u, 3), round(v, 3)] for u, v in a + trunk]
    B = [[round(u, 3), round(v, 3)] for u, v in b + trunk]
    sky = [
        rect(wx1, 0.0, hx0, 1.0, 'sky west'), rect(hx1, 0.0, ex0, 1.0, 'sky east'),
        rect(hx0, 0.0, hx1, hy0, 'sky north'), rect(hx0, hy1, hx1, sy0, 'sky south'),
        rect(0.0, wy1, wx1, 1.0, 'sky southwest'), rect(ex0, ey1, 1.0, 1.0, 'sky southeast'),
        rect(0.0, 0.0, wx1, wy0, 'sky northwest') if wy0 > 0.05 else None,
        rect(ex0, 0.0, 1.0, ey0, 'sky northeast') if ey0 > 0.05 else None,
    ]
    sky = [s for s in sky if s]
    bridges = [rect(wx1 - 0.02, 0.38, hx0 + 0.02, 0.56, 'west sky bridge') if False else None]
    # bridges: boxes around each road's sky crossing
    def seg_box(p, q, pad=0.03):
        return rect(min(p[0], q[0]) - pad, min(p[1], q[1]) - pad, max(p[0], q[0]) + pad, max(p[1], q[1]) + pad, 'sky bridge')
    bridges = [seg_box(A[2], A[3]), seg_box(B[2], B[3]), seg_box([0.5, hy1], [0.5, sy0])]
    cands.append({'name': f'Skyport Docks sketch: hub {hub}, sky {gap}, zigzag {zz}, west dock {side}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [0.58, 0.80], 'noBuildPolys': sky, 'bridgePolys': bridges})
json.dump(cands, open(os.environ.get('OUT', 'm1.json'), 'w'))
print(len(cands), 'candidates')
