# mkmaps2.py OUT.json: stair-step sketches. V: two rifts in the top corners; each road steps down toward the middle
# (alternating level runs and short drops) and both reach the Anchor at the bottom middle. Z: one rift; the road steps
# down to the right, turns, and steps back down to the left (two flights, towers between them reach both).
import json, sys, itertools
def stairs(p0, p1, n, first='h'):
    (u0, v0), (u1, v1) = p0, p1; du, dv = (u1 - u0) / n, (v1 - v0) / n; pts = [[u0, v0]]; u, v = u0, v0
    for k in range(n):
        if first == 'h': u += du; pts.append([round(u, 4), round(v, 4)]); v += dv; pts.append([round(u, 4), round(v, 4)])
        else: v += dv; pts.append([round(u, 4), round(v, 4)]); u += du; pts.append([round(u, 4), round(v, 4)])
    return pts
out = []
for n, top, mid, inner, pool in itertools.product([3, 4, 5], [0.12, 0.2], [0.72, 0.8], [0.40, 0.44], [0, 1]):
    A = stairs([0.04, top], [inner, mid], n) + [[0.5, 0.86]]
    B = [[round(1 - u, 4), v] for u, v in A]
    m = {'name': f'V{n}_t{top}_m{mid}_i{inner}_p{pool}', 'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': [0.5, 0.86], 'wardenUv': [0.5, 0.74]}
    if pool:
        m['noBuildPolys'] = [{'points': [[0.42, 0.22], [0.58, 0.22], [0.56, 0.58], [0.44, 0.58]], 'label': 'lava lake'}]
    out.append(m)
for n, top, right, turnv, left, pool in itertools.product([3, 4], [0.1, 0.16], [0.84, 0.9], [0.42, 0.5], [0.42, 0.5], [0, 1]):
    A = stairs([0.04, top], [right, turnv], n) + stairs([right, turnv], [left, 0.84], n, first='v')[1:] + [[0.5, 0.86]]
    m = {'name': f'Z{n}_t{top}_r{right}_tv{turnv}_l{left}_p{pool}', 'pathUv': A, 'riftUv': A[0], 'campUv': A[-1], 'wardenUv': [0.62, 0.86]}
    if pool:
        m['noBuildPolys'] = [{'points': [[0.45, 0.30], [0.75, 0.40], [0.75, 0.52], [0.55, 0.60]], 'label': 'lava lake'}]
    out.append(m)
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
