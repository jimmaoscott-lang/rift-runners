# mkwaves.py: Heart of the Rift draft waves (Claude, Dec 28). Two rifts and the pit. Every group names its road: W = the west rift
# (road 0), E = the east rift (road 1), P = the pit (road 2, the Heart only). Waves 1 to 5 come from one rift each, and the scout report
# says which. A group with a number of its own ('x', k) has that delay after the group before it.
# Env MIX, EASY (count scale), H ("e,n,h,x"), XC (Expert count scale), CHRONO, GAMMA, TRAPS, START, OUT.
import json, os
HP = {'heartrift': float(os.environ.get('HEART_HP', 6000)), 'riftchampion': 900, 'gloommoth': 380, 'prismdrake': 560, 'rifthydra': 900 + 3 * 120, 'shadelord': 600, 'nullswarm': 120, 'mirrorknight': 700, 'voidhulk': 1500, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'heartrift': 1, 'riftchampion': 1.6, 'gloommoth': 0.6, 'prismdrake': 1.3, 'rifthydra': 2.2, 'shadelord': 1.4, 'nullswarm': 0.5, 'mirrorknight': 1.8, 'voidhulk': 3.0, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
ROAD = {'W': 0, 'E': 1, 'P': 2}
M, D, HY, SL, NS, MK, VH, TS, JT, GD, C = 'gloommoth', 'prismdrake', 'rifthydra', 'shadelord', 'nullswarm', 'mirrorknight', 'voidhulk', 'tombswarm', 'jettrooper', 'gundrone', 'riftchampion'
MIXES = {'H1': [
 [('W', TS, 8), ('W', NS, 4), ('W', C, 1, 'alone')],
 [('E', M, 4), ('E', JT, 4), ('E', C, 1), ('E', NS, 4)],
 [('W', D, 2), ('W', HY, 1), ('W', C, 1), ('W', M, 4), ('W', GD, 3)],
 [('E', C, 2), ('E', SL, 2), ('E', D, 2), ('E', MK, 1), ('E', NS, 6)],
 [('W', M, 5), ('W', C, 2), ('W', HY, 1), ('W', D, 3), ('W', MK, 1), ('W', JT, 4)],
 [('W', C, 2), ('E', VH, 1), ('W', M, 5), ('E', SL, 3), ('E', D, 3), ('W', HY, 1), ('E', NS, 8), ('W', GD, 3)],
 [('W', M, 5), ('E', MK, 2), ('E', D, 3), ('W', HY, 1), ('P', 'heartrift', 1, 'boss'), ('W', C, 1), ('E', C, 1), ('W', SL, 2), ('E', NS, 8), ('E', JT, 4)],
]}
# H2: a lighter start. The first champion comes alone at the end of Wave 2, when a board stands.
MIXES['H2'] = [
 [('W', TS, 10), ('W', NS, 4), ('W', JT, 2)],
 [('E', M, 4), ('E', JT, 3), ('E', NS, 4), ('E', C, 1, 'alone')],
] + MIXES['H1'][2:]
mix = MIXES[os.environ.get('MIX', 'H2')]
def build(se=None):
    out = []
    for i, w in enumerate(mix):
        groups = []; d = 0.0
        for g in w:
            r, t, n = ROAD[g[0]], g[1], g[2]; tag = g[3] if len(g) > 3 else ''
            if tag == 'alone': gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'delay': round(d + 6.0, 1), 'path': r}
            elif tag == 'boss': gg = {'type': t, 'count': 1, 'gap': 1, 'delay': round(d, 1), 'path': r, 'finalOnly': True}
            else:
                gg = {'type': t, 'count': max(1, round(n * (se or 1) - 1e-9)), 'gap': GAP[t], 'path': r}
                if d: gg['delay'] = round(d, 1)
            groups.append(gg); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out
waves = build(); res = {'waves': waves, 'start': int(os.environ.get('START', 940))}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))
if os.environ.get('H'): res['balance'] = dict(zip(('easy', 'normal', 'hard', 'expert'), map(float, os.environ['H'].split(','))))
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
res['trapPower'] = {'chrono': float(os.environ.get('CHRONO', .4)), 'gammaray': float(os.environ.get('GAMMA', .5))}
for kv in filter(None, os.environ.get('TRAPS', '').split(',')): res['trapPower'][kv.split(':')[0]] = float(kv.split(':')[1])
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves)); tot = {}
for i, w in enumerate(waves):
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + WHP[i] * g['count'] * HP[g['type']] / al
print('total', round(al), {k: round(v, 2) for k, v in sorted(tot.items(), key=lambda x: -x[1])}, 'fliers', round(sum(tot.get(k, 0) for k in (JT, GD, D)), 2))
K = {HY: 4}
print('kills a wave (Expert x1.1)', [sum(round(g['count'] * 1.1) * K.get(g['type'], 1) for g in w['groups']) for w in waves])
for i, w in enumerate(waves): print(i + 1, 'health', round(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'])), [('WEP'[g['path']], g['type'], g['count'], g.get('delay', 0)) for g in w['groups']])
