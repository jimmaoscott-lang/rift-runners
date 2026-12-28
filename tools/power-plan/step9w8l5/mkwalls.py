# mkwalls.py: ground-hold walls for the Heart of the Rift sketch (Dec 28). Four shooters first (Wave 1), traps after.
# West walls stand between the pit and the last road; south walls between its last two legs; long-reach walls stand in the middle south
# of the pit. The traps lie on the last road beside them. fixp.sh (plan.mts FIX=1) moves them to legal ground.
import json, os
os.makedirs('results/gh/walls', exist_ok=True)
W_SH, W_TR, W_R = [(.35, .39), (.35, .44), (.35, .49), (.35, .54)], [('shocktrap', .3125, .40, 'b'), ('fog', .3125, .46, 'b'), ('spike', .3125, .52, 'a'), ('shocktrap', .36, .6111, 'b'), ('fog', .42, .6111, 'b'), ('spike', .48, .6111, 'a')], (.40, .3833)
S_SH, S_TR, S_R = [(.60, .71), (.56, .71), (.64, .71), (.52, .71)], [('shocktrap', .60, .6111, 'b'), ('fog', .64, .6111, 'b'), ('spike', .56, .6111, 'a'), ('shocktrap', .60, .8111, 'b'), ('fog', .64, .8111, 'b'), ('spike', .56, .8111, 'a')], (.48, .71)
A = ('photonspire', 'starfall', 'gammaray', 'nova', 'fortress')
def tw(i, t, p, w, spec='b'): return {'id': 't%d' % i, 'type': t, 'position': {'u': p[0], 'v': p[1]}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(sh, radar, g):
    S, T, R = g; out = [tw(i + 1, t, S[i], 1, 'a' if t in A else 'b') for i, t in enumerate(sh)]
    if radar: out.append(tw(5, 'radar', R, 2, None))
    return out + [tw(6 + k, t, (u, v), 2 + k // 2, s) for k, (t, u, v, s) in enumerate(T)]
W = {t: [t] * 4 for t in ['nova', 'starfall', 'photonspire', 'photon', 'arclance', 'gammaray', 'tesla', 'flame', 'plasma']}
W.update({'phasesniper3': ['phasesniper'] * 3, 'chrono2_nova2': ['chrono'] * 2 + ['nova'] * 2, 'chrono2_star2': ['chrono'] * 2 + ['starfall'] * 2, 'chrono2_gamma2': ['chrono'] * 2 + ['gammaray'] * 2, 'fort_nova2': ['fortress', 'nova', 'nova', 'chrono'], 'fort_star2': ['fortress', 'starfall', 'starfall', 'chrono']})
n = 0
for name, sh in W.items():
    for g, G in (('west', (W_SH, W_TR, W_R)), ('south', (S_SH, S_TR, S_R))):
        for r in (0, 1): json.dump(wall(sh, r, G), open(f'results/gh/walls/{name}_{g}{"_radar" if r else ""}.json', 'w')); n += 1
print(n)
