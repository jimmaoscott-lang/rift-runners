# mkwalls.py: ground-hold walls for the Keeper Throne sketch (Dec 24). Shooters first (Wave 1), traps after, all on the
# long stretch across the throne room, where every creature passes. raw/ holds them before plan.mts FIX=1 moves them to legal ground.
import json
TR = [('shocktrap', 0.34, 0.46, 'b'), ('fog', 0.42, 0.46, 'b'), ('spike', 0.50, 0.46, 'a'), ('shocktrap', 0.58, 0.46, 'b'), ('fog', 0.66, 0.46, 'b'), ('spike', 0.74, 0.54, 'a')]
SH = [(0.44, 0.37), (0.52, 0.37), (0.60, 0.37), (0.52, 0.56)]
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens):
    out = [tw(i + 1, t, *SH[i], 1, 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'lens', 0.44, 0.56, 2, None))
    out += [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(TR)]
    return out
W = {t: [t] * 4 for t in ['ion', 'prism', 'laser', 'arclance', 'gammaray', 'tesla', 'flame', 'phasesniper']}
W.update({'chrono2': ['chrono', 'chrono'], 'chrono2_prism2': ['chrono', 'chrono', 'prism', 'prism'], 'chrono2_ion2': ['chrono', 'chrono', 'ion', 'ion'], 'chrono2_arc2': ['chrono', 'chrono', 'arclance', 'arclance'], 'prism2_ion2': ['prism', 'prism', 'ion', 'ion'], 'prism2_arc2': ['prism', 'prism', 'arclance', 'arclance']})
for name, sh in W.items():
    for lens in (0, 1):
        json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_lens' if lens else ''), 'w'))
print(len(W) * 2)
