# mkwaves.py: Keeper Throne draft waves (Claude, Dec 24; from the Shifting Sands tool). Hand mix; every count that is not a
# lone scout or the boss is scaled by K2 (default 1). One road. Wave 1 ends with one Vault Drake alone. The Vault Keeper
# comes in the Final Wave only, fifth of six groups, with a pack of Vault Drakes right behind it (Mr. Scott's Dec 21 order).
# Env K2, EASY (Easy count scale for everything but the lone scout and the boss), H ("e,n,h,x"), XC (Expert count scale),
# NLESS=type (Normal list: one fewer of that creature in Waves 3 to 7), OUT, MIX, START, KHP (the Keeper's health, for the printed shares only).
import json, os
KHP = float(os.environ.get('KHP', 4400))
HP = {'vaultkeeper': KHP, 'vaultdrake': 300, 'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'vaultkeeper': 1, 'vaultdrake': 0.9, 'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
MIXES = {'v1': [
 [('tombswarm', 6), ('vaultguardian', 2), ('vaultdrake', 1, 'alone')],
 [('sandwraith', 2), ('jettrooper', 3), ('glyphwisp', 2), ('vaultdrake', 2)],
 [('runegolem', 1), ('shadowtwin', 2), ('vaultdrake', 3), ('gildedbeetle', 2)],
 [('sandwraith', 3), ('crystalspider', 2), ('gundrone', 4), ('vaultguardian', 2), ('vaultdrake', 3)],
 [('vaultdrake', 4), ('shadowtwin', 2), ('gildedbeetle', 2), ('tombswarm', 8), ('runegolem', 1)],
 [('sandwraith', 3), ('shadowtwin', 3), ('crystalspider', 2), ('vaultdrake', 5), ('vaultguardian', 2), ('jettrooper', 4)],
 [('gildedbeetle', 3), ('sandwraith', 4), ('runegolem', 1), ('shadowtwin', 3), ('vaultkeeper', 1, 'boss'), ('vaultdrake', 5, 'behind')],
]}
# v2 (Rule 3 fix): fewer Vault Drakes and Sand Wraiths, so less of the level is sand; Jet Troopers and Hornet Drones fill in as fliers.
MIXES['v2'] = [
 [('tombswarm', 6), ('vaultguardian', 2), ('vaultdrake', 1, 'alone')],
 [('sandwraith', 2), ('jettrooper', 4), ('glyphwisp', 2), ('gildedbeetle', 1)],
 [('runegolem', 1), ('shadowtwin', 2), ('vaultdrake', 2), ('gildedbeetle', 2)],
 [('sandwraith', 2), ('crystalspider', 2), ('gundrone', 5), ('vaultguardian', 2), ('vaultdrake', 2)],
 [('vaultdrake', 3), ('shadowtwin', 2), ('gildedbeetle', 2), ('tombswarm', 8), ('runegolem', 1), ('jettrooper', 4)],
 [('sandwraith', 3), ('shadowtwin', 3), ('crystalspider', 2), ('vaultdrake', 3), ('vaultguardian', 2), ('gundrone', 5)],
 [('gildedbeetle', 3), ('sandwraith', 3), ('runegolem', 1), ('shadowtwin', 3), ('vaultkeeper', 1, 'boss'), ('vaultdrake', 4, 'behind'), ('jettrooper', 4)],
]
mix = MIXES[os.environ.get('MIX', 'v1')]
K = float(os.environ.get('K2', 1))
def build(scale_easy=None):
    out = []
    for i, w in enumerate(mix):
        groups = []; d = 0.0
        for g in w:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if tag == 'alone':
                gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'delay': round(d + 6.0, 1)}
            elif tag == 'boss':
                gg = {'type': t, 'count': 1, 'gap': 1, 'delay': round(d, 1), 'finalOnly': True}
            else:
                gg = {'type': t, 'count': max(1, round(n * K * (scale_easy if scale_easy else 1))), 'gap': GAP[t]}
                if d: gg['delay'] = round(d, 1)
                if tag == 'behind': gg['delay'] = round(d - 0.2, 1)
            groups.append(gg); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out
waves = build()
res = {'waves': waves, 'start': int(os.environ.get('START', 880))}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))
if os.environ.get('NLESS'):
    # Normal gets its own list: one Vault Drake fewer in Waves 3 to 7 (the Shifting Sands fix for simple plans).
    wn = json.loads(json.dumps(waves))
    for w in wn[2:]:
        for g in w['groups']:
            if g['type'] == os.environ['NLESS'] and g['count'] > 1: g['count'] -= 1
    res['wavesNormal'] = wn
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
if os.environ.get('CHRONO'): res['trapPower'] = {'chrono': float(os.environ['CHRONO'])}
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
sh = lambda ts: round(sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] in ts) for i, w in enumerate(waves)) / al, 2)
print('total', round(al), 'keeper', sh(('vaultkeeper',)), 'fliers', sh(('jettrooper', 'gundrone', 'vaultdrake')), 'drakes', sh(('vaultdrake',)), 'wraiths', sh(('sandwraith',)), 'twins', sh(('shadowtwin',)), 'beetles', sh(('gildedbeetle',)), 'spiders', sh(('crystalspider',)), 'golems', sh(('runegolem',)), 'guardians', sh(('vaultguardian',)), 'wisps', sh(('glyphwisp',)), 'swarm', sh(('tombswarm',)))
for i, w in enumerate(waves):
    print(i + 1, [(g['type'], g['count'], g.get('delay', 0)) for g in w['groups']])
