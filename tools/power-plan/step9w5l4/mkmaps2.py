# mkmaps2.py: Charger Ridge tries, round 2 (m2.json). The first round (m1.json) scored 0.51 to 0.65: with the roads far
# apart, no spot sees both. Here the charge run hugs the gorge edge (crest close to the gorge), the gorge ends higher
# (gorge_end), and after the switchbacks both roads come back to run down beside the gorge's narrow tail to the Anchor,
# so spots on the saddle below the tail see the end of both roads. The roads still meet only at the Anchor.
import json, itertools, os
cands = []
for gw, off, gend, run_end, sw in itertools.product([0.04, 0.06], [0.03, 0.06], [0.58, 0.66], [0.40, 0.50], [1, 2]):
    crest = round(0.5 - gw - off, 4)
    top = [[0.04, 0.10], [crest, 0.10]]
    if sw == 1:
        bends = [[0.10, run_end], [0.10, 0.74], [crest, 0.74], [crest, 0.80], [0.45, 0.80]]
    else:
        m = round((run_end + 0.74) / 2, 3)
        bends = [[0.10, run_end], [0.10, m], [crest - 0.12, m], [crest - 0.12, 0.74], [crest, 0.74], [crest, 0.80], [0.45, 0.80]]
    west = top + [[crest, run_end]] + bends + [[0.50, 0.86]]
    west = [[round(u, 4), round(v, 4)] for u, v in west]
    east = [[round(1 - u, 4), v] for u, v in west]; east[-1] = [0.50, 0.86]
    gorge = {'points': [[0.5 - gw, 0.0], [0.5 + gw, 0.0], [0.5 + gw, gend], [0.5 + 0.012, gend + 0.06], [0.5 + 0.012, 0.78], [0.5 - 0.012, 0.78], [0.5 - 0.012, gend + 0.06], [0.5 - gw, gend]], 'label': 'gorge and its tail'}
    cands.append({'name': f'Charger Ridge 2: gorge {gw}, crest {off} from it, gorge to {gend}, run to {run_end}, {sw} switchback(s)',
                  'pathUv': west, 'extraPathsUv': [east], 'riftUv': west[0], 'extraRiftsUv': [east[0]],
                  'campUv': [0.50, 0.86], 'wardenUv': [0.58, 0.90], 'noBuildPolys': [gorge], 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm2.json'), 'w'))
print(len(cands), 'candidates')
