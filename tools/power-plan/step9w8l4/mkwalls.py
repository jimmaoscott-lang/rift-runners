# mkwalls.py: ground-hold walls for the Leech Hollow sketch (Dec 27). Four shooters first (Wave 1), traps after.
# Floor walls: the shooters stand in the west pocket (the strongest floor ground) and the traps lie on the west bend and the
# last road beside them. Rim walls (the towers with a long reach): the shooters stand on the north-west rim, out of the
# leeches' reach, and the traps lie on the long middle road under them. fixp.sh (plan.mts FIX=1) moves them to legal ground.
import json, os
os.makedirs('results/gh/raw', exist_ok=True)
TRF = [('shocktrap', .30, .6333, 'b'), ('fog', .26, .6333, 'b'), ('spike', .34, .6333, 'a'), ('shocktrap', .30, .4444, 'b'), ('fog', .34, .4444, 'b'), ('spike', .26, .4444, 'a')]
TRR = [('shocktrap', .40, .4444, 'b'), ('fog', .36, .4444, 'b'), ('spike', .44, .4444, 'a'), ('shocktrap', .30, .4444, 'b'), ('fog', .26, .4444, 'b'), ('spike', .48, .4444, 'a')]
FLOOR = [(.3125, .5333), (.275, .5333), (.35, .5333), (.3875, .5556)]
RIM = [(.45, .2667), (.3875, .2667), (.3125, .2667), (.35, .2667)]
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens, spots=FLOOR, traps=TRF, rad=(.24, .5111)):
    out = [tw(i + 1, t, *spots[i], 1, 'a' if t in ('photonspire', 'starfall', 'gammaray', 'nova') else 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'radar', *rad, 2, None))   # the Radar, so the wall can aim at Shade Lords
    return out + [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(traps)]
W = {t: [t] * 4 for t in ['nova', 'starfall', 'photonspire', 'photon', 'arclance', 'gammaray', 'tesla', 'flame', 'phasesniper', 'plasma']}
W.update({'chrono2': ['chrono'] * 2, 'chrono2_nova2': ['chrono'] * 2 + ['nova'] * 2, 'chrono2_gamma2': ['chrono'] * 2 + ['gammaray'] * 2, 'nova2_star2': ['nova'] * 2 + ['starfall'] * 2})
n = 0
for name, sh in W.items():
    for lens in (0, 1): json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_radar' if lens else ''), 'w')); n += 1
for name in ('nova', 'starfall', 'phasesniper', 'arclance', 'nova2_star2'):
    for lens in (0, 1): json.dump(wall(W[name], lens, RIM, TRR, (.275, .2667)), open('results/gh/raw/%s_rim%s.json' % (name, '_radar' if lens else ''), 'w')); n += 1
print(n)
