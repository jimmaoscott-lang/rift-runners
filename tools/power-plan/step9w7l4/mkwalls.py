# mkwalls.py: ground-hold walls for the Shifting Sands sketch (Dec 24). Shooters first (Wave 1), traps after, all on the
# shared road before the fork, where every creature passes. raw/ holds them before plan.mts FIX=1 moves them to legal ground.
import json
TR = [('shocktrap', 0.40, 0.22, 'b'), ('fog', 0.46, 0.16, 'b'), ('spike', 0.52, 0.16, 'a'), ('shocktrap', 0.58, 0.16, 'b'), ('fog', 0.62, 0.24, 'b'), ('spike', 0.62, 0.34, 'a')]
SH = [(0.47, 0.24), (0.54, 0.24), (0.47, 0.31), (0.54, 0.31)]
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens):
    out = [tw(i + 1, t, *SH[i], 1, 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'lens', 0.51, 0.38, 2, None))
    out += [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(TR)]
    return out
W = {t: [t] * 4 for t in ['ion', 'prism', 'laser', 'arclance', 'gammaray', 'tesla', 'flame']}
W.update({'chrono2': ['chrono', 'chrono'], 'chrono2_prism2': ['chrono', 'chrono', 'prism', 'prism'], 'chrono2_ion2': ['chrono', 'chrono', 'ion', 'ion'], 'chrono2_arc2': ['chrono', 'chrono', 'arclance', 'arclance'], 'prism2_ion2': ['prism', 'prism', 'ion', 'ion'], 'prism2_arc2': ['prism', 'prism', 'arclance', 'arclance']})
for name, sh in W.items():
    for lens in (0, 1):
        json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_lens' if lens else ''), 'w'))
print(len(W) * 2)
