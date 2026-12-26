# mkplans.py: hand start plans for Null Field (Dec 26). A with the Photon Spire, C without it, E without the Arc Lance,
# B careless (zap and light towers only, few upgrades, no Radar). planopt.mts improves A, C and E; fixp.sh moves towers to legal ground.
import json
def tw(i, t, u, v, w, spec=None, up=(1, 2), mode='first'):
    ups = [{'level': 2, 'buyBeforeWave': min(8, w + up[0]), 'order': 100 + 3 * i}, {'level': 3, 'buyBeforeWave': min(8, w + up[1]), 'order': 101 + 3 * i}] if up else []
    if spec: ups.append({'spec': spec, 'buyBeforeWave': min(8, w + up[1] + 1), 'order': 102 + 3 * i})
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': ups, 'targetMode': mode, 'order': i}
def plan(rows): return [tw(i + 1, *r[:4], **(r[4] if len(r) > 4 else {})) for i, r in enumerate(rows)]
A = plan([('photonspire', .47, .50, 1, {'spec': 'a'}), ('arclance', .43, .47, 1, {'spec': 'b'}), ('radar', .51, .47, 2, {'up': ()}), ('photon', .47, .57, 2, {'spec': 'a'}),
          ('chrono', .47, .33, 3, {}), ('phasesniper', .53, .56, 4, {}), ('gammaray', .41, .53, 4, {}), ('photonspire', .53, .50, 5, {'spec': 'b'}), ('arclance', .40, .60, 6, {'spec': 'b'}), ('photon', .56, .60, 6, {'spec': 'b'})])
C = plan([('photon', .47, .50, 1, {'spec': 'a'}), ('arclance', .43, .47, 1, {'spec': 'b'}), ('radar', .51, .47, 2, {'up': ()}), ('rocket', .47, .57, 2, {}),
          ('chrono', .47, .33, 3, {}), ('phasesniper', .53, .56, 4, {}), ('gammaray', .41, .53, 4, {}), ('photon', .53, .50, 5, {'spec': 'b'}), ('arclance', .40, .60, 6, {'spec': 'b'}), ('plasma', .56, .60, 6, {})])
E = plan([('photonspire', .47, .50, 1, {'spec': 'a'}), ('photon', .43, .47, 1, {'spec': 'b'}), ('radar', .51, .47, 2, {'up': ()}), ('photonspire', .47, .57, 2, {'spec': 'b'}),
          ('chrono', .47, .33, 3, {}), ('phasesniper', .53, .56, 4, {}), ('gammaray', .41, .53, 4, {}), ('photon', .53, .50, 5, {'spec': 'a'}), ('phasesniper', .40, .60, 6, {}), ('plasma', .56, .60, 6, {})])
B = plan([('tesla', .36, .22, 1, {}), ('laser', .25, .33, 1, {}), ('shocktrap', .36, .31, 2, {'up': ()}), ('drone', .22, .25, 3, {}), ('ion', .40, .26, 4, {}), ('tesla', .28, .40, 5, {'up': ()}), ('prism', .20, .34, 6, {'up': ()}), ('flame', .38, .37, 6, {'up': ()})])
for n, p in (('A_start', A), ('C_start', C), ('E_start', E), ('B_draft', B)): json.dump(p, open('smart/%s.json' % n, 'w'))
