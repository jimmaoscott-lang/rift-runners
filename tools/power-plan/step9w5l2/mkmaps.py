# mkmaps.py OUT.json: W5-L2 Lava Steps sketch families.
# S: one rift, the road zigzags down terraces (steps); two lava falls run down the slope and the road crosses them on bridges.
# J: two rifts on the top edge; the roads join near the top, then one road zigzags down the steps.
import json, sys, itertools
def strip(u, w, v0=0.0, v1=1.0, lean=0.0):
    return [[round(u - w/2, 4), v0], [round(u + w/2, 4), v0], [round(u + w/2 + lean, 4), v1], [round(u - w/2 + lean, 4), v1]]
def bridges(road, fu, w, lean=0.0):
    out = []
    for (a, b) in zip(road, road[1:]):
        if (a[0] - fu) * (b[0] - fu) < 0 and abs(a[1] - b[1]) < 0.06:
            v = a[1] + (b[1] - a[1]) * (fu - a[0]) / (b[0] - a[0]); uu = fu + lean * v
            out.append({'points': [[round(uu - w/2 - 0.02, 4), round(v - 0.05, 4)], [round(uu + w/2 + 0.02, 4), round(v - 0.05, 4)], [round(uu + w/2 + 0.02, 4), round(v + 0.05, 4)], [round(uu - w/2 - 0.02, 4), round(v + 0.05, 4)]]})
    return out
out = []
for legs, left, right, top, fall in itertools.product([3, 4], [0.08, 0.14], [0.86, 0.92], [0.14, 0.20], [(0.36, 0.64), (0.30, 0.70), None]):
    bot = 0.80; vs = [top + (bot - top) * k / legs for k in range(legs + 1)]
    road = [[0.03, round(top, 3)]]
    side = 'R'
    for k in range(legs):
        v = round(vs[k], 3); v2 = round(vs[k + 1], 3)
        if side == 'R': road += [[right, v], [right, v2]]; side = 'L'
        else: road += [[left, v], [left, v2]]; side = 'R'
    end = [0.5, 0.88]
    road += [[end[0] if side == 'L' else end[0], round(vs[-1], 3)], end] if False else [end]
    m = {'name': f'S{legs}_l{left}_r{right}_t{top}_f{fall}', 'pathUv': road, 'riftUv': road[0], 'campUv': end, 'wardenUv': [0.5, 0.76]}
    if fall:
        m['noBuildPolys'] = [{'points': strip(u, 0.035), 'label': 'lava fall'} for u in fall]
        m['bridgePolys'] = sum((bridges(road, u, 0.035) for u in fall), [])
    out.append(m)
for legs, w, top, fall in itertools.product([3, 4], [0.30, 0.38], [0.16, 0.22], [(0.36, 0.64), None]):
    bot = 0.80; jv = top + 0.06
    A = [[0.04, top], [0.30, top], [0.5 - w, jv]]
    B = [[0.96, top], [0.70, top], [0.5 + w, jv]]
    vs = [jv + (bot - jv) * k / legs for k in range(legs + 1)]
    trunk = []; side = 'R'
    for k in range(legs):
        v = round(vs[k], 3); v2 = round(vs[k + 1], 3)
        if k == 0: trunk += [[0.5, jv]]
        u = 0.5 + w if side == 'R' else 0.5 - w
        trunk += [[u, v], [u, v2]]; side = 'L' if side == 'R' else 'R'
    trunk += [[0.5, 0.88]]
    A2 = [[0.04, top], [0.25, top], [0.5, jv]] + trunk[1:]
    B2 = [[0.96, top], [0.75, top], [0.5, jv]] + trunk[1:]
    m = {'name': f'J{legs}_w{w}_t{top}_f{fall}', 'pathUv': A2, 'extraPathsUv': [B2], 'riftUv': A2[0], 'extraRiftsUv': [B2[0]], 'campUv': [0.5, 0.88], 'wardenUv': [0.5, 0.76]}
    if fall:
        m['noBuildPolys'] = [{'points': strip(u, 0.035, v0=jv + 0.03), 'label': 'lava fall'} for u in fall]
        m['bridgePolys'] = sum((bridges(trunk, u, 0.035) for u in fall), [])
    out.append(m)
json.dump(out, open(sys.argv[1], 'w'))
print(len(out))
