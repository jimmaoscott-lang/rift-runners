# mkwalls.py: ground-hold walls for the Null Field sketch (Dec 26). Shooters first (Wave 1), traps after. The traps sit on
# and next to the crossing, where every creature walks over them twice. plan.mts FIX=1 (fixp.sh) moves them to legal ground.
import json, os
os.makedirs('results/gh/raw', exist_ok=True)
TR = [('shocktrap', .455, .397, 'b'), ('fog', .485, .423, 'b'), ('spike', .455, .423, 'a'), ('shocktrap', .485, .397, 'b'), ('fog', .43, .375, 'b'), ('spike', .51, .445, 'a')]
SH = [(.47, .33), (.47, .49), (.40, .41), (.54, .41)]
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens):
    out = [tw(i + 1, t, *SH[i], 1, 'a' if t == 'photonspire' else 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'lens', .52, .50, 2, None))
    return out + [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(TR)]
W = {t: [t] * 4 for t in ['photonspire', 'photon', 'arclance', 'gammaray', 'prism', 'tesla', 'flame', 'phasesniper', 'plasma']}
W.update({'chrono2': ['chrono'] * 2, 'chrono2_spire2': ['chrono'] * 2 + ['photonspire'] * 2, 'chrono2_photon2': ['chrono'] * 2 + ['photon'] * 2, 'chrono2_arc2': ['chrono'] * 2 + ['arclance'] * 2, 'spire2_arc2': ['photonspire'] * 2 + ['arclance'] * 2, 'spire2_photon2': ['photonspire'] * 2 + ['photon'] * 2})
for name, sh in W.items():
    for lens in (0, 1): json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_lens' if lens else ''), 'w'))
print(len(W) * 2)
