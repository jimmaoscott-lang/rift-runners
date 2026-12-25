# mkwalls.py: ground-hold walls for the Rift Edge sketch (Dec 25). Shooters first (Wave 1), traps after. The traps sit on both
# lanes of the shared upright stretch (u 0.537 and 0.583) and the run after it. plan.mts FIX=1 moves them to legal ground.
import json, os
os.makedirs('results/gh/raw', exist_ok=True)
TR = [('shocktrap', .537, .38, 'b'), ('fog', .583, .38, 'b'), ('spike', .537, .45, 'a'), ('shocktrap', .583, .45, 'b'), ('fog', .537, .52, 'b'), ('spike', .583, .51, 'a')]
SH = [(.48, .40), (.64, .40), (.48, .48), (.64, .46)]
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens):
    out = [tw(i + 1, t, *SH[i], 1, 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'lens', .69, .43, 2, None))
    return out + [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(TR)]
W = {t: [t] * 4 for t in ['photon', 'ion', 'prism', 'laser', 'arclance', 'gammaray', 'tesla', 'flame', 'phasesniper']}
W.update({'chrono2': ['chrono'] * 2, 'chrono2_photon2': ['chrono'] * 2 + ['photon'] * 2, 'chrono2_ion2': ['chrono'] * 2 + ['ion'] * 2, 'chrono2_arc2': ['chrono'] * 2 + ['arclance'] * 2, 'photon2_ion2': ['photon'] * 2 + ['ion'] * 2, 'photon2_arc2': ['photon'] * 2 + ['arclance'] * 2})
for name, sh in W.items():
    for lens in (0, 1): json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_lens' if lens else ''), 'w'))
print(len(W) * 2)
