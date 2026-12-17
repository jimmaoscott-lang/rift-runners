# mkmaps.py: Charger Ridge sketch tries (m1.json). Two rifts at the top of two ridges; a gorge between them (no towers);
# each road runs down its own ridge crest in one long straight run (the charge run), then switchbacks, and both reach the
# Rift Anchor on the saddle at (0.50, 0.86). The roads meet only there. Variants: where the switchbacks start (run end),
# how many switchbacks (1 or 2), gorge half-width, and where the rift sits (outer corner or inner top).
import json, itertools, os
cands = []
for run_end, sw, gw, rift in itertools.product([0.46, 0.54, 0.62], [1, 2], [0.05, 0.08], ['outer', 'inner']):
    crest = 0.5 - gw - 0.10           # the charge run's x on the west ridge
    outer = 0.08
    if rift == 'outer':
        top = [[0.04, 0.10], [crest, 0.10]]
    else:
        top = [[crest - 0.10, 0.03], [crest - 0.10, 0.10], [crest, 0.10]]
    run = [[crest, run_end]]
    if sw == 1:
        bends = [[outer + 0.06, run_end], [outer + 0.06, 0.76], [0.44, 0.76]]
    else:
        mid = round((run_end + 0.78) / 2, 3)
        bends = [[outer + 0.04, run_end], [outer + 0.04, mid], [crest, mid], [crest, 0.78], [0.44, 0.78]]
    west = top + run + bends + [[0.50, 0.86]]
    west = [[round(u, 4), round(v, 4)] for u, v in west]
    east = [[round(1 - u, 4), v] for u, v in west]
    east[-1] = [0.50, 0.86]
    gorge = {'points': [[0.5 - gw, 0.0], [0.5 + gw, 0.0], [0.5 + gw, 0.70], [0.5, 0.74], [0.5 - gw, 0.70]], 'label': 'gorge'}
    cands.append({'name': f'Charger Ridge sketch: run to {run_end}, {sw} switchback(s), gorge {gw}, rift {rift}',
                  'pathUv': west, 'extraPathsUv': [east], 'riftUv': west[0], 'extraRiftsUv': [east[0]],
                  'campUv': [0.50, 0.86], 'wardenUv': [0.58, 0.88], 'noBuildPolys': [gorge], 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm1.json'), 'w'))
print(len(cands), 'candidates')
