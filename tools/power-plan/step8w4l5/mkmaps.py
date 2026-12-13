# mkmaps.py OUT.json: W4-L5 map sketches. Two roads that never meet, Rift Anchor near the middle.
# Family WE: road A from the west edge, road B from the east edge (point-symmetric), each folding up and down in
# its half; optional deep-water lagoon around the Anchor (only Net Boats there; causeways carry the roads across).
import json, math, sys, itertools
def ellipse(cx, cy, rx, ry, n=20):
    return [[round(cx + rx * math.cos(2 * math.pi * k / n), 4), round(cy + ry * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
def road_west(n, x0, x1, top, bot, a0, flat, ax, ay, approach):
    pts = [[0.04, a0]]
    xs = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)] if n > 1 else [x0]
    ys = [top if i % 2 == 0 else bot for i in range(n)]
    if a0 < 0.5: ys = [bot if i % 2 == 0 else top for i in range(n)]
    for x, y in zip(xs, ys):
        pts += [[round(x - flat / 2, 3), y], [round(x + flat / 2, 3), y]] if flat else [[round(x, 3), y]]
    pts += [[approach, ay], [ax, ay]]
    return pts
out = []
for n, (top, bot), flat, lag, a0 in itertools.product([2, 3, 4], [(0.18, 0.74), (0.22, 0.70)], [0.0, 0.05], [0, 1, 2], [0.30, 0.70]):
    ax, ay = 0.50, 0.50
    A = road_west(n, 0.10, 0.36, top, bot, a0, flat, ax - 0.015, ay, 0.42)
    B = [[round(1 - x, 3), round(1 - y, 3)] for x, y in road_west(n, 0.10, 0.36, top, bot, a0, flat, ax - 0.015, ay, 0.42)]
    B[-1] = [ax + 0.015, ay]; A[-1] = [ax - 0.015, ay]
    # both roads must end at the same Anchor point
    A.append([ax, ay]); B.append([ax, ay])
    water = []
    if lag == 1: water = [{'points': ellipse(ax, ay, 0.07, 0.12)}]
    if lag == 2: water = [{'points': ellipse(ax, ay, 0.10, 0.17)}]
    out.append({'name': f'WE_n{n}_t{top}_b{bot}_f{flat}_lag{lag}_a{a0}', 'pathUv': A, 'extraPathsUv': [B], 'waterPolys': water, 'wardenUv': [ax, ay + 0.07]})
json.dump(out, open(sys.argv[1], 'w'), indent=0)
print(len(out))
