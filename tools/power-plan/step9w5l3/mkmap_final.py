# mkmap_final.py: Obsidian Hall final tries (mfinal.json) and the chosen sketch (map.json, set by PICK, default 0).
# Two rifts high on the west and east walls. Each road climbs its side gallery in a U, comes back down and meets the
# other at the head of the nave (the join). One road then winds down the nave in a wide S around obsidian pillars to the
# Anchor (the dais of the hall) at (0.50, 0.86). Pillars are no-build. Variants: join height, nave width, pillar set.
import json, math, os, itertools
def ell(cx, cy, rx, ry, n=12):
    return [[round(cx + rx * math.cos(2 * math.pi * k / n), 4), round(cy + ry * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
def pillar(u, v, r=0.02):
    return {'points': ell(u, v, r, r * 1.78), 'label': 'obsidian pillar'}
cands = []
for jv, nw, pil in itertools.product([0.34, 0.38], [0.13, 0.15], ['few', 'many']):
    west = [[0.04, 0.22], [0.18, 0.22], [0.18, 0.10], [0.34, 0.10], [0.34, jv], [0.50, jv]]
    east = [[round(1 - u, 4), v] for u, v in west]
    a, b = round(0.5 - nw, 4), round(0.5 + nw, 4)
    trunk = [[0.50, jv], [0.50, jv + 0.10], [a, jv + 0.10], [a, 0.64], [b, 0.64], [b, 0.78], [0.50, 0.78], [0.50, 0.86]]
    pa, pb = west + trunk[1:], east + trunk[1:]
    ps = [pillar(0.50, 0.20), pillar(0.44, (jv + 0.10 + 0.64) / 2 + 0.02), pillar(0.56, (jv + 0.10 + 0.64) / 2 + 0.02)]
    if pil == 'many':
        ps += [pillar(0.26, 0.40), pillar(0.74, 0.40), pillar(0.42, 0.71), pillar(0.26, 0.70), pillar(0.74, 0.56)]
    cands.append({'name': f'Obsidian Hall sketch: join {jv}, nave half-width {nw}, pillars {pil}', 'pathUv': pa,
                  'extraPathsUv': [pb], 'riftUv': pa[0], 'extraRiftsUv': [pb[0]], 'campUv': [0.5, 0.86],
                  'wardenUv': [0.42, 0.84], 'noBuildPolys': ps, 'bridgePolys': []})
json.dump(cands, open('mfinal.json', 'w'))
pick = cands[int(os.environ.get('PICK', 0))]
json.dump(pick, open('map.json', 'w'), indent=0)
print(len(cands), 'candidates; map.json =', pick['name'])
