# mkwalls.py: ground-hold walls for the Hydra Pools sketch (Dec 27). Four shooters first (Wave 1) on the strong ground of the
# east band, traps after. The traps sit on the shore road at the pool's east end and on the way out, next to the shooters.
# fixp.sh (plan.mts FIX=1) moves them to legal ground.
import json, os
os.makedirs('results/gh/raw', exist_ok=True)
TR = [('shocktrap', .7182, .5488, 'b'), ('fog', .7281, .4803, 'b'), ('spike', .6925, .415, 'a'), ('shocktrap', .8300, .50, 'b'), ('fog', .8345, .56, 'b'), ('spike', .8225, .361, 'a')]
SH = [(.78, .49), (.77, .43), (.775, .55), (.80, .46)]
LONG = [(.52, .36), (.46, .36), (.58, .36), (.71, .63)]   # the Starfall's own ground: the north shore, and its best single spot
def tw(i, t, u, v, w, spec='b'):
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': [{'level': 2, 'buyBeforeWave': w + 1}, {'level': 3, 'buyBeforeWave': w + 2}] + ([{'spec': spec, 'buyBeforeWave': w + 3}] if spec else []), 'targetMode': 'first', 'order': i}
def wall(shooters, lens, spots=SH):
    out = [tw(i + 1, t, *spots[i], 1, 'a' if t in ('photonspire', 'starfall', 'gammaray') else 'b') for i, t in enumerate(shooters)]
    if lens: out.append(tw(5, 'radar', .76, .60, 2, None))   # the Radar, so the wall can aim at Shade Lords
    return out + [tw(6 + k, t, u, v, 2 + k // 2, s) for k, (t, u, v, s) in enumerate(TR)]
W = {t: [t] * 4 for t in ['starfall', 'photonspire', 'photon', 'arclance', 'gammaray', 'prism', 'tesla', 'flame', 'phasesniper', 'plasma']}
W.update({'chrono2': ['chrono'] * 2, 'chrono2_star2': ['chrono'] * 2 + ['starfall'] * 2, 'chrono2_spire2': ['chrono'] * 2 + ['photonspire'] * 2, 'star2_sniper2': ['starfall'] * 2 + ['phasesniper'] * 2})
for name, sh in W.items():
    for lens in (0, 1): json.dump(wall(sh, lens), open('results/gh/raw/%s%s.json' % (name, '_radar' if lens else ''), 'w'))
for lens in (0, 1): json.dump(wall(['starfall'] * 4, lens, LONG), open('results/gh/raw/starfall_north%s.json' % ('_radar' if lens else ''), 'w'))
print(len(W) * 2 + 2)
