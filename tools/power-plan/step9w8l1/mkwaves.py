# mkwaves.py: Rift Edge draft waves (Claude, Dec 25; from the Keeper Throne tool). Hand mix; every count that is not a lone
# scout is scaled by K2 (default 1). Two roads side by side: 0 the outside road (north rift), 1 the inside road (west rift).
# A plain group alternates between them ('both'); a group of one takes the roads in turn.
# Wave 1 ends with one Rift Wraith alone on the outside road; Wave 2 ends with one Void Hulk alone on the inside road.
# Env K2, EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert count scale), CHRONO,
# NLESS=type (Normal list: one fewer of that creature in Waves 3 to 7), OUT, MIX, START.
import json, os
HP = {'riftwraith': 420, 'voidhulk': 1500, 'vaultdrake': 300, 'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'riftwraith': 1.0, 'voidhulk': 3.0, 'vaultdrake': 0.9, 'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
MIXES = {'v1': [
 [('tombswarm', 8), ('vaultguardian', 2), ('riftwraith', 1, 'alone', 0)],
 [('jettrooper', 5), ('gildedbeetle', 2), ('sandwraith', 2), ('voidhulk', 1, 'alone', 1)],
 [('riftwraith', 3), ('runegolem', 1), ('shadowtwin', 2), ('gundrone', 5)],
 [('voidhulk', 1), ('crystalspider', 3), ('riftwraith', 2), ('vaultdrake', 2), ('gildedbeetle', 2)],
 [('riftwraith', 4), ('tombswarm', 10), ('shadowtwin', 2), ('voidhulk', 1), ('jettrooper', 6)],
 [('voidhulk', 2), ('sandwraith', 3), ('crystalspider', 3), ('vaultguardian', 2), ('shadowtwin', 3), ('gundrone', 6)],
 [('runegolem', 2), ('riftwraith', 5), ('crystalspider', 3), ('voidhulk', 2), ('shadowtwin', 3), ('vaultdrake', 3), ('jettrooper', 6)],
]}
# v2: one Rift Wraith and one Vault Drake fewer in each wave that has them (less of the level is sand); beetles and golems fill in.
MIXES['v2'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('riftwraith', 1, 'alone', 0)],
 [('jettrooper', 5), ('gildedbeetle', 2), ('sandwraith', 2), ('voidhulk', 1, 'alone', 1)],
 [('riftwraith', 2), ('runegolem', 1), ('shadowtwin', 2), ('gundrone', 5), ('gildedbeetle', 1)],
 [('voidhulk', 1), ('crystalspider', 3), ('riftwraith', 2), ('vaultdrake', 1), ('gildedbeetle', 2)],
 [('riftwraith', 3), ('tombswarm', 10), ('shadowtwin', 2), ('voidhulk', 1), ('jettrooper', 6)],
 [('voidhulk', 2), ('sandwraith', 2), ('crystalspider', 3), ('vaultguardian', 2), ('shadowtwin', 3), ('gundrone', 6)],
 [('runegolem', 2), ('riftwraith', 4), ('crystalspider', 3), ('voidhulk', 2), ('shadowtwin', 3), ('vaultdrake', 2), ('jettrooper', 6)],
]
mix = MIXES[os.environ.get('MIX', 'v2')]
K = float(os.environ.get('K2', 1))
def build(se=None, base=None):
    out = []; turn = 0
    for i, w in enumerate(base or mix):
        groups = []; d = 0.0
        for g in w:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if tag == 'alone':
                gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'path': g[3], 'delay': round(d + 6.0, 1)}
            else:
                c = max(1, round(n * K * (se or 1))); p = 'both'
                if c == 1: p = turn % 2; turn += 1
                gg = {'type': t, 'count': c, 'gap': GAP[t], 'path': p}
                if d: gg['delay'] = round(d, 1)
            groups.append(gg); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out
waves = build()
res = {'waves': waves, 'start': int(os.environ.get('START', 820))}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))
if os.environ.get('NLESS'):
    less = os.environ['NLESS'].split(',')
    res['wavesNormal'] = build(None, [[(g[0], g[1] - 1, *g[2:]) if i >= 2 and g[0] in less and g[1] > 1 else g for g in w] for i, w in enumerate(mix)])
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
if os.environ.get('CHRONO'): res['trapPower'] = {'chrono': float(os.environ['CHRONO'])}
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
tot = {}
for i, w in enumerate(waves):
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + WHP[i] * g['count'] * HP[g['type']] / al
print('total', round(al), {k: round(v, 2) for k, v in sorted(tot.items(), key=lambda x: -x[1])}, 'fliers', round(sum(tot.get(k, 0) for k in ('jettrooper', 'gundrone', 'vaultdrake')), 2), 'sand', round(sum(tot.get(k, 0) for k in ('riftwraith', 'sandwraith', 'vaultdrake')), 2))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count'], g['path'], g.get('delay', 0)) for g in w['groups']])
