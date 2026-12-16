# mkwaves.py: W5-L3 Obsidian Hall draft waves. Two rifts, one shared nave. From the planned waves (waves_plan.json):
# same creature counts, reordered so each wave leads with a different creature (the scout question), and each new
# creature comes alone first: one Obsidian Knight at the end of Wave 1, two Smoke Phantoms scouting at the back of
# Wave 2 (Mr. Scott, Nov 22: the first camo creature scouts alone early as a warning). VARIANT env picks a try:
# v1 = planned counts; v1k (K env) scales the Spark Mite and Ash Imp flocks; v1p (P env) scales the phantoms.
import json, os
HPC = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
GAP = {'obsidianknight': 1.3, 'smokephantom': 0.9, 'magmaslug': 1.3, 'ashimp': 0.5, 'lavadrake': 1.3, 'cinderswarm': 0.4}
V = os.environ.get('VARIANT', 'v1')
K = float(os.environ.get('K', 1.0)); PH = float(os.environ.get('P', 1.0)); KN = float(os.environ.get('KN', 1.0))
def sc(t, n):
    f = K if t in ('cinderswarm', 'ashimp') else PH if t == 'smokephantom' else KN if t == 'obsidianknight' else 1.0
    return max(1, round(n * f))
def W(i, groups, tail=False):
    out, d = [], 0
    for k, (t, n) in enumerate(groups):
        e = {'type': t, 'count': sc(t, n) if i > 1 else n, 'gap': GAP[t], 'path': 'both'}
        if k: e['delay'] = round(d, 1)
        d += 2.2
        out.append(e)
    if tail: out[-1]['delay'] = round(d - 2.2 + 3.8, 1)
    return {'hp': HPC[i], 'groups': out}
waves = [
    W(0, [('magmaslug', 2), ('ashimp', int(os.environ.get('I1', 10))), ('obsidianknight', 1)], tail=True),
    W(1, [('ashimp', int(os.environ.get('I2', 8))), ('lavadrake', 2), ('cinderswarm', 9), ('obsidianknight', 2), ('smokephantom', 2)], tail=True),
    W(2, [('smokephantom', 6), ('obsidianknight', 2), ('magmaslug', 2), ('ashimp', 9), ('lavadrake', 2), ('cinderswarm', 10)]),
    W(3, [('obsidianknight', 3), ('magmaslug', 2), ('smokephantom', 7), ('cinderswarm', 13), ('lavadrake', 2), ('ashimp', 11)]),
    W(4, [('cinderswarm', 16), ('obsidianknight', 4), ('smokephantom', 9), ('lavadrake', 3), ('magmaslug', 3), ('ashimp', 14)]),
    W(5, [('lavadrake', 3), ('smokephantom', 10), ('obsidianknight', 4), ('ashimp', 16), ('magmaslug', 3), ('cinderswarm', 18)]),
    W(6, [('obsidianknight', 5), ('smokephantom', 12), ('lavadrake', 4), ('cinderswarm', 22), ('magmaslug', 4), ('ashimp', 19)]),
]
easy = json.loads(json.dumps(waves))
for w in easy:
    for g in w['groups']:
        if g['type'] in ('cinderswarm', 'ashimp') and g['count'] > 4: g['count'] = (g['count'] + 1) // 2
        if g['type'] == 'ashimp' and os.environ.get('EASYIMP') == '3': g['count'] = max(3, round(g['count'] * 2 / 3))
name = os.environ.get('OUT', f'waves_{V}.json')
json.dump({'waves': waves, 'wavesEasy': easy, 'start': 640}, open(name, 'w'), indent=1)
print(name, [sum(g['count'] for g in w['groups']) for w in waves])
