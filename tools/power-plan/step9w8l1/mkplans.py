# mkplans.py: hand start plans for Rift Edge (Dec 25). A with the Photon Cannon, C without it, B careless. planopt.mts improves A and C.
import json
def tw(i, t, u, v, w, spec=None, up=(1, 2), mode='first'):
    ups = [{'level': 2, 'buyBeforeWave': min(8, w + up[0]), 'order': 100 + 3 * i}, {'level': 3, 'buyBeforeWave': min(8, w + up[1]), 'order': 101 + 3 * i}] if up else []
    if spec: ups.append({'spec': spec, 'buyBeforeWave': min(8, w + up[1] + 1), 'order': 102 + 3 * i})
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': ups, 'targetMode': mode, 'order': i}
def plan(rows): return [tw(i + 1, *r[:4], **(r[4] if len(r) > 4 else {})) for i, r in enumerate(rows)]
A = plan([('photon', .68, .69, 1, {'spec': 'a'}), ('ion', .46, .43, 1, {'spec': 'b'}), ('radar', .66, .42, 2, {'up': ()}), ('arclance', .50, .47, 2, {'spec': 'b'}),
          ('chrono', .67, .45, 3, {}), ('phasesniper', .42, .45, 4, {}), ('gammaray', .63, .69, 4, {}), ('photon', .47, .50, 5, {'spec': 'b'}), ('radar', .70, .72, 5, {'up': ()}), ('ion', .72, .45, 6, {})])
C = plan([('gammaray', .68, .69, 1, {'spec': 'b'}), ('ion', .46, .43, 1, {'spec': 'b'}), ('radar', .66, .42, 2, {'up': ()}), ('arclance', .50, .47, 2, {'spec': 'b'}),
          ('chrono', .67, .45, 3, {}), ('phasesniper', .42, .45, 4, {}), ('ion', .63, .69, 4, {}), ('arclance', .47, .50, 5, {'spec': 'b'}), ('radar', .70, .72, 5, {'up': ()}), ('phasesniper', .72, .45, 6, {})])
B = plan([('photon', .10, .50, 1, {}), ('laser', .20, .55, 2, {}), ('tesla', .30, .52, 3, {}), ('cryo', .12, .58, 4, {}), ('flame', .22, .43, 5, {}), ('rail', .33, .60, 6, {})])
E = plan([('prism', .68, .70, 1, {'spec': 'a'}), ('arclance', .50, .47, 1, {'spec': 'a'}), ('radar', .66, .42, 2, {'up': ()}), ('prism', .46, .43, 2, {'spec': 'b'}), ('chrono', .69, .45, 2, {}),
          ('gammaray', .63, .69, 3, {'spec': 'b'}), ('prism', .50, .39, 3, {'spec': 'a'}), ('photon', .47, .50, 4, {'spec': 'b'}), ('arclance', .51, .38, 5, {'spec': 'b'}), ('phasesniper', .42, .45, 5, {}), ('laser', .66, .47, 6, {'spec': 'b'})])
E2 = [dict(t, type='prism') if t['type'] == 'ion' else t for t in json.load(open('smart/C_draft.json'))] if __import__('os').path.exists('smart/C_draft.json') else C
for n, p in (('E_start', E), ('E2_start', E2), ('A_start', A), ('C_start', C), ('B_draft', B)): json.dump(p, open('smart/%s.json' % n, 'w'))
