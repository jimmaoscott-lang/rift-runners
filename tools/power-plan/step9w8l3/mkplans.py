# mkplans.py: hand start plans for Hydra Pools (Dec 27). A with the Starfall Array, C without it, B careless (few upgrades, no
# Radar, Sentinel Lens or Phase Sniper, no Starfall). planopt.mts improves A and C; fixp.sh moves towers to legal ground.
import json
def tw(i, t, u, v, w, spec=None, up=(1, 2), mode='first'):
    ups = [{'level': 2, 'buyBeforeWave': min(8, w + up[0]), 'order': 100 + 3 * i}, {'level': 3, 'buyBeforeWave': min(8, w + up[1]), 'order': 101 + 3 * i}] if up else []
    if spec: ups.append({'spec': spec, 'buyBeforeWave': min(8, w + up[1] + 1), 'order': 102 + 3 * i})
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': ups, 'targetMode': mode, 'order': i}
def plan(rows): return [tw(i + 1, *r[:4], **(r[4] if len(r) > 4 else {})) for i, r in enumerate(rows)]
A = plan([('gammaray', .78, .49, 1, {'spec': 'a'}), ('mortar', .77, .43, 1, {}), ('radar', .76, .54, 1, {'up': ()}), ('chrono', .80, .47, 2, {}), ('starfall', .71, .63, 2, {'spec': 'a'}),
          ('phasesniper', .80, .40, 3, {}), ('photonspire', .79, .55, 3, {'spec': 'a'}), ('plasma', .60, .72, 4, {}), ('gammaray', .45, .74, 4, {'spec': 'a'}), ('ion', .775, .36, 5, {}),
          ('starfall', .52, .36, 5, {'spec': 'b'}), ('arclance', .74, .64, 6, {'spec': 'b'}), ('mortar', .30, .72, 6, {})])
C = plan([('gammaray', .78, .49, 1, {'spec': 'a'}), ('mortar', .77, .43, 1, {}), ('radar', .76, .54, 1, {'up': ()}), ('chrono', .80, .47, 2, {}), ('photon', .71, .63, 2, {'spec': 'a'}),
          ('phasesniper', .80, .40, 3, {}), ('photonspire', .79, .55, 3, {'spec': 'a'}), ('plasma', .60, .72, 4, {}), ('gammaray', .45, .74, 4, {'spec': 'a'}), ('ion', .775, .36, 5, {}),
          ('photon', .74, .64, 5, {'spec': 'b'}), ('arclance', .30, .72, 6, {'spec': 'b'}), ('mortar', .62, .26, 6, {})])
B = plan([('tesla', .27, .28, 1, {}), ('laser', .11, .50, 1, {}), ('flame', .30, .72, 1, {'up': ()}), ('shocktrap', .4663, .6697, 2, {'up': ()}), ('drone', .45, .74, 3, {}), ('mortar', .60, .72, 4, {'up': ()}), ('tesla', .78, .49, 5, {'up': ()}), ('plasma', .86, .25, 6, {'up': ()})])
for n, p in (('tries/A_start', A), ('tries/C_start', C), ('B_draft', B)): json.dump(p, open('smart/%s.json' % n, 'w'))
