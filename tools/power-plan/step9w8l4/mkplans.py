# mkplans.py: hand start plans for Leech Hollow (Dec 27). F = every tower on the floor of the hollow, R = every tower on the rim,
# B = careless (close to the road, few upgrades, no Radar, no Nova Bomb, a Laser that cannot hurt a Prism Drake).
# planopt.mts improves F and R (SPOTSET=floor or rim keeps them there); fixp.sh moves towers to legal ground.
import json
def tw(i, t, u, v, w, spec=None, up=(1, 2), mode='first'):
    ups = [{'level': 2, 'buyBeforeWave': min(8, w + up[0]), 'order': 100 + 3 * i}, {'level': 3, 'buyBeforeWave': min(8, w + up[1]), 'order': 101 + 3 * i}] if up else []
    if spec: ups.append({'spec': spec, 'buyBeforeWave': min(8, w + up[1] + 1), 'order': 102 + 3 * i})
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': ups, 'targetMode': mode, 'order': i}
def plan(rows): return [tw(i + 1, *r[:4], **(r[4] if len(r) > 4 else {})) for i, r in enumerate(rows)]
F = plan([('gammaray', .3125, .5333, 1, {'spec': 'a'}), ('mortar', .35, .5333, 1, {}), ('tesla', .70, .3556, 1, {}), ('radar', .6625, .3333, 1, {'up': ()}), ('chrono', .275, .5333, 2, {}),
          ('photonspire', .625, .3333, 3, {'spec': 'a'}), ('arclance', .3875, .5556, 3, {'spec': 'b'}), ('plasma', .7375, .3556, 4, {}), ('phasesniper', .2375, .5111, 4, {}),
          ('gammaray', .5875, .3556, 5, {'spec': 'a'}), ('photon', .50, .525, 5, {'spec': 'a'}), ('nova', .44, .5333, 6, {'spec': 'a'})])
R = plan([('starfall', .45, .2667, 1, {'spec': 'a'}), ('mortar', .3875, .2667, 1, {}), ('missile', .6125, .6222, 1, {}), ('radar', .3125, .2667, 1, {'up': ()}), ('nova', .275, .2667, 2, {'spec': 'a'}),
          ('phasesniper', .675, .6222, 3, {}), ('arclance', .7375, .6222, 3, {'spec': 'b'}), ('starfall', .35, .2667, 4, {'spec': 'b'}), ('nova', .225, .2667, 5, {'spec': 'a'}),
          ('drone', .7875, .6222, 5, {}), ('mortar', .4125, .2, 6, {}), ('rocket', .45, .2, 6, {})])
B = plan([('tesla', .70, .3556, 1, {}), ('laser', .3125, .5333, 1, {}), ('flame', .6625, .3333, 1, {'up': ()}), ('shocktrap', .50, .4444, 2, {'up': ()}), ('drone', .35, .5333, 3, {}), ('mortar', .625, .3333, 4, {'up': ()}), ('tesla', .275, .5333, 5, {'up': ()}), ('plasma', .3875, .5556, 6, {'up': ()})])
for n, p in (('tries/F_start', F), ('tries/R_start', R), ('B_draft', B)): json.dump(p, open('smart/%s.json' % n, 'w'))
