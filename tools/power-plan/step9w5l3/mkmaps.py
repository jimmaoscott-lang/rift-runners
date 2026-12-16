# mkmaps.py: Obsidian Hall sketch candidates (m1.json). A great hall seen from above. Two rifts high on the west and
# east walls. Each road winds down its own side gallery between rows of obsidian pillars, and the two roads join at
# the head of the nave (the "join"). One road then runs down the nave, around the pillars, to the Anchor (the throne
# dais) at (0.50, 0.86). Pillars are no-build. Families vary where the roads join (JV), how far the wings wind and the
# nave shape (straight, one S, two S).
import json, math, itertools
def ell(cx, cy, rx, ry, n=10):
    return [[round(cx + rx * math.cos(2 * math.pi * k / n), 4), round(cy + ry * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
def pillar(u, v, r=0.018):
    return {'points': ell(u, v, r, r * 1.78), 'label': 'obsidian pillar'}
cands = []
for jv, wing, nave, pil in itertools.product([0.36, 0.44, 0.52], ['u', 'z', 'long'], ['straight', 's1', 's2'], [0, 1]):
    # west wing road
    if wing == 'u':
        west = [[0.04, 0.22], [0.20, 0.22], [0.20, 0.10], [0.36, 0.10], [0.36, jv - 0.06], [0.50, jv]]
    elif wing == 'z':
        west = [[0.04, 0.22], [0.14, 0.22], [0.14, 0.52], [0.28, 0.52], [0.28, 0.14], [0.40, 0.14], [0.40, jv], [0.50, jv]]
    else:
        west = [[0.04, 0.22], [0.12, 0.22], [0.12, 0.62], [0.24, 0.62], [0.24, 0.12], [0.38, 0.12], [0.38, jv], [0.50, jv]]
    east = [[round(1 - u, 4), v] for u, v in west]
    if nave == 'straight':
        trunk = [[0.50, jv], [0.50, 0.86]]
    elif nave == 's1':
        trunk = [[0.50, jv], [0.50, jv + 0.08], [0.64, jv + 0.08], [0.64, 0.72], [0.50, 0.72], [0.50, 0.86]]
    else:
        trunk = [[0.50, jv], [0.36, jv], [0.36, (jv + 0.86) / 2], [0.64, (jv + 0.86) / 2], [0.64, 0.80], [0.50, 0.80], [0.50, 0.86]]
    pa = west + trunk[1:]; pb = east + trunk[1:]
    polys = []
    if pil:
        for v in [0.30, 0.48, 0.66]:
            for u in [0.44, 0.56]:
                polys.append(pillar(u, v))
    cands.append({'name': f'join {jv} wing {wing} nave {nave} pillars {pil}', 'pathUv': pa, 'extraPathsUv': [pb],
                  'noBuildPolys': polys, 'wardenUv': [0.42, 0.80]})
json.dump(cands, open('m1.json', 'w'))
print(len(cands))
