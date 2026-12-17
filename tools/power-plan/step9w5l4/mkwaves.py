# mkwaves.py: W5-L4 Charger Ridge draft waves. Two rifts, two roads that meet only at the Anchor. From the planned
# waves (waves_plan.json): same creature types and counts, reordered so each wave leads with a different creature (the
# scout question). One Rock Charger comes alone at the end of Wave 1; the first Ember Hound pack (4, planned 1) at the
# back of Wave 2. Every group splits across both roads ('both'). Easy: EMI, EHO, EDR, ECH, ESH scale the Spark Mite
# flocks, hound packs, drakes, chargers and shades (default: mites and hounds halved).
# Env: H1 hounds in Wave 2 (default 4), K scales mite flocks, HK scales hound packs, CK scales chargers, OUT.
import json, os
HPC = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
GAP = {'rockcharger': 1.4, 'emberhound': 0.45, 'obsidianknight': 1.3, 'smokephantom': 0.9, 'lavadrake': 1.3, 'cinderswarm': 0.4}
K = float(os.environ.get('K', 1.0)); HK = float(os.environ.get('HK', 1.0)); CK = float(os.environ.get('CK', 1.0))
def sc(t, n):
    f = K if t == 'cinderswarm' else HK if t == 'emberhound' else CK if t == 'rockcharger' else 1.0
    return max(1, round(n * f))
def W(i, groups, tail=False):
    out, d = [], 0
    for k, (t, n) in enumerate(groups):
        e = {'type': t, 'count': sc(t, n) if i > 0 else n, 'gap': GAP[t], 'path': 'both'}
        if k: e['delay'] = round(d, 1)
        d += 2.2
        out.append(e)
    if tail: out[-1]['delay'] = round(d - 2.2 + 3.8, 1)
    return {'hp': HPC[i], 'groups': out}
H1 = int(os.environ.get('H1', 4))
waves = [
    W(0, [('lavadrake', 3), ('cinderswarm', 19), ('rockcharger', 1)], tail=True),
    W(1, [('cinderswarm', 13), ('obsidianknight', 2), ('smokephantom', 5), ('rockcharger', 4), ('emberhound', H1)], tail=True),
    W(2, [('rockcharger', 3), ('emberhound', 10), ('lavadrake', 2), ('cinderswarm', 11), ('obsidianknight', 2), ('smokephantom', 4)]),
    W(3, [('emberhound', 13), ('rockcharger', 4), ('smokephantom', 5), ('lavadrake', 3), ('cinderswarm', 15), ('obsidianknight', 2)]),
    W(4, [('smokephantom', 6), ('rockcharger', 5), ('emberhound', 15), ('obsidianknight', 3), ('cinderswarm', 18), ('lavadrake', 3)]),
    W(5, [('obsidianknight', 3), ('emberhound', 18), ('rockcharger', 6), ('lavadrake', 4), ('smokephantom', 7), ('cinderswarm', 21)]),
    W(6, [('rockcharger', 7), ('emberhound', 11), ('smokephantom', 9), ('obsidianknight', 4), ('emberhound', 10), ('lavadrake', 5), ('cinderswarm', 24)]),
]
easy = json.loads(json.dumps(waves))
EF = {'cinderswarm': float(os.environ.get('EMI', 0.5)), 'emberhound': float(os.environ.get('EHO', 0.5)),
      'lavadrake': float(os.environ.get('EDR', 1)), 'rockcharger': float(os.environ.get('ECH', 1)),
      'smokephantom': float(os.environ.get('ESH', 1)), 'obsidianknight': 1.0}
for w in easy:
    for g in w['groups']:
        f = EF[g['type']]
        if f < 1 and g['count'] > 1: g['count'] = max(1, round(g['count'] * f + 0.01))
    w['groups'] = [g for g in w['groups'] if g['count'] > 0]
name = os.environ.get('OUT', 'waves_v1.json')
bal = json.loads(os.environ.get('BAL', 'null'))
d = {'waves': waves, 'wavesEasy': easy, 'start': 640}
if bal: d['balance'] = bal
json.dump(d, open(name, 'w'), indent=1)
print(name, [sum(g['count'] for g in w['groups']) for w in waves], [sum(g['count'] for g in w['groups']) for w in easy])
