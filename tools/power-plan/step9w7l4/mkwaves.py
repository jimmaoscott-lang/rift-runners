# mkwaves.py: Shifting Sands draft waves (Claude, Dec 24; from the Gilded Crypt tool). Hand mix; every count that is not a
# lone scout is scaled by K2 (default 1). Two ends: 0 the west end, 1 the east end. A plain group splits at the fork, one
# creature west, the next east ('both'). Wave 1 ends with one Sand Wraith alone down the west end; Wave 2 ends with two
# Shadow Twins alone down the east end.
# Env K2, FLY (flier count scale), EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert
# count scale), OUT, MIX, START.
import json, os
HP = {'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
FLY = float(os.environ.get('FLY', 1))
MIXES = {'v1': [
 [('tombswarm', 8), ('jettrooper', 5), ('sandwraith', 1, 'alone', 0)],
 [('gildedbeetle', 2), ('gundrone', 5), ('glyphwisp', 3), ('shadowtwin', 2, 'alone', 1)],
 [('sandwraith', 3), ('runegolem', 1), ('jettrooper', 6), ('shadowtwin', 2)],
 [('shadowtwin', 4), ('sandwraith', 4), ('gildedbeetle', 3), ('gundrone', 7)],
 [('sandwraith', 5), ('tombswarm', 10), ('crystalspider', 3), ('runegolem', 1), ('jettrooper', 8), ('shadowtwin', 3)],
 [('shadowtwin', 5), ('sandwraith', 6), ('gildedbeetle', 3), ('glyphwisp', 4), ('gundrone', 10)],
 [('sandwraith', 8), ('shadowtwin', 6), ('crystalspider', 4), ('runegolem', 2), ('gildedbeetle', 4), ('jettrooper', 8), ('gundrone', 7), ('tombswarm', 10)],
]}
MIXES['v2'] = [[g for g in w if g[0] != 'crystalspider'] for w in MIXES['v1']]  # no spiders
mix = MIXES[os.environ.get('MIX', 'v1')]
K = float(os.environ.get('K2', 1))
def build(scale_easy=None):
    out = []
    for i, w in enumerate(mix):
        groups = []; d = 0.0
        for g in w:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t in ('jettrooper', 'gundrone'): n *= FLY
            if tag == 'alone':
                gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'path': g[3], 'delay': round(d + 6.0, 1)}
            else:
                gg = {'type': t, 'count': max(1, round(n * K * (scale_easy if scale_easy else 1))), 'gap': GAP[t], 'path': 'both'}
                if d: gg['delay'] = round(d, 1)
            groups.append(gg); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out
waves = build()
res = {'waves': waves, 'start': int(os.environ.get('START', 760))}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
sh = lambda ts: round(sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] in ts) for i, w in enumerate(waves)) / al, 2)
print('total', round(al), 'fliers', sh(('jettrooper', 'gundrone')), 'wraiths', sh(('sandwraith',)), 'twins', sh(('shadowtwin',)), 'beetles', sh(('gildedbeetle',)), 'spiders', sh(('crystalspider',)), 'golems', sh(('runegolem',)), 'wisps', sh(('glyphwisp',)), 'swarm', sh(('tombswarm',)))
for i, w in enumerate(waves):
    tot = {}
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + g['count']
    print(i + 1, tot)
