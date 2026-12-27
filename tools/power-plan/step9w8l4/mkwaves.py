# mkwaves.py: Leech Hollow draft waves (Claude, Dec 27; from the Hydra Pools tool). Hand mix on one road.
# Wave 1 ends with one Rift Leech alone; Wave 2 ends with one Prism Drake alone. Rift Leeches come in packs, 0.6 s apart.
# Env EASYDROP=type,type (creatures the Easy list leaves out), EASYLAST=type (one of it in the Easy list's last wave),
# EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert count scale), CHRONO, GAMMA (level-only
# Gamma Ray glow power), TRAPS="spike:0.8,fog:0.8" (other level-only rows), OUT, MIX, START.
import json, os
HP = {'riftleech': 380, 'prismdrake': 560, 'rifthydra': 900 + 3 * 120, 'shadelord': 600, 'nullswarm': 120, 'mirrorknight': 700, 'riftwraith': 420, 'voidhulk': 1500, 'vaultdrake': 300, 'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'riftleech': 0.6, 'prismdrake': 1.3, 'rifthydra': 2.2, 'shadelord': 1.4, 'nullswarm': 0.5, 'mirrorknight': 1.8, 'riftwraith': 1.0, 'voidhulk': 3.0, 'vaultdrake': 0.9, 'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
# L1: the first hand mix. Leeches in every wave (a lone scout, then packs of 4 to 6; two packs in the last wave), Prism Drakes
# from Wave 2 (a lone scout, then 2 to 4 a wave). Rift Hydras and Shade Lords from Hydra Pools, Mirror Knights and Null Swarm from
# Null Field, one Void Hulk in the last wave. No Rift Wraith anywhere (the extra waves repeat the last wave).
MIXES = {'L1': [
 [('tombswarm', 10), ('riftleech', 1, 'alone')],
 [('jettrooper', 4), ('riftleech', 4), ('nullswarm', 4), ('prismdrake', 1, 'alone')],
 [('riftleech', 5), ('prismdrake', 2), ('rifthydra', 1), ('nullswarm', 6), ('gundrone', 3)],
 [('riftleech', 5), ('shadelord', 2), ('prismdrake', 3), ('mirrorknight', 1), ('rifthydra', 1)],
 [('riftleech', 5), ('prismdrake', 3), ('shadelord', 2), ('nullswarm', 8), ('mirrorknight', 1), ('rifthydra', 1)],
 [('riftleech', 6), ('prismdrake', 3), ('rifthydra', 2), ('shadelord', 2), ('mirrorknight', 2), ('nullswarm', 8), ('gundrone', 4)],
 [('riftleech', 6), ('prismdrake', 4), ('rifthydra', 2), ('shadelord', 3), ('mirrorknight', 2), ('voidhulk', 1), ('riftleech', 4), ('nullswarm', 8), ('jettrooper', 4)],
]}
# Stage 1b (Dec 27, painted map): lighter Wave 2 tries for the student who only follows the Intel cards.
L1 = MIXES['L1']
MIXES['L2'] = [L1[0], [('jettrooper', 3), ('riftleech', 3), ('nullswarm', 4), ('prismdrake', 1, 'alone')]] + L1[2:]
MIXES['L3'] = [L1[0], [('jettrooper', 2), ('riftleech', 3), ('nullswarm', 4), ('prismdrake', 1, 'alone')]] + L1[2:]
MIXES['L4'] = [L1[0], [('riftleech', 4), ('nullswarm', 6), ('prismdrake', 1, 'alone')]] + L1[2:]
MIXES['L5'] = [L1[0], L1[1][:0] + [('jettrooper', 2), ('riftleech', 3), ('nullswarm', 4), ('prismdrake', 1, 'alone')], [('riftleech', 5), ('prismdrake', 1), ('rifthydra', 1), ('nullswarm', 6), ('gundrone', 2)]] + L1[3:]
mix = MIXES[os.environ.get('MIX', 'L1')]
def build(se=None, drop=()):
    out = []
    for i, w in enumerate(mix):
        groups = []; d = 0.0
        for g in w:
            if g[0] in drop: continue
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if tag == 'alone': gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'delay': round(d + 6.0, 1)}
            else:
                gg = {'type': t, 'count': max(1, round(n * (se or 1))), 'gap': GAP[t]}
                if d: gg['delay'] = round(d, 1)
            groups.append(gg); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out
waves = build()
res = {'waves': waves, 'start': int(os.environ.get('START', 820))}
if os.environ.get('EASY'):
    res['wavesEasy'] = build(float(os.environ['EASY']), tuple(os.environ.get('EASYDROP', '').split(',')))
    if os.environ.get('EASYLAST'):  # one creature of this type in the Easy list's last wave only (it comes again in the extra waves)
        t = os.environ['EASYLAST']; res['wavesEasy'][-1]['groups'].insert(3, {'type': t, 'count': 1, 'gap': GAP[t], 'delay': 6.6})
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
if os.environ.get('CHRONO'): res['trapPower'] = {'chrono': float(os.environ['CHRONO'])}
if os.environ.get('GAMMA'): res.setdefault('trapPower', {})['gammaray'] = float(os.environ['GAMMA'])
for kv in filter(None, os.environ.get('TRAPS', '').split(',')): res.setdefault('trapPower', {})[kv.split(':')[0]] = float(kv.split(':')[1])
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
tot = {}
for i, w in enumerate(waves):
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + WHP[i] * g['count'] * HP[g['type']] / al
print('total', round(al), {k: round(v, 2) for k, v in sorted(tot.items(), key=lambda x: -x[1])}, 'new', round(tot.get('riftleech', 0) + tot.get('prismdrake', 0), 2), 'fliers', round(sum(tot.get(k, 0) for k in ('jettrooper', 'gundrone', 'prismdrake')), 2))
KILLS = {'rifthydra': 4, 'crystalspider': 4, 'shadowtwin': 3}
print('kills a wave (Expert x1.1 in brackets)', [(sum(g['count'] * KILLS.get(g['type'], 1) for g in w['groups']), sum(round(g['count'] * 1.1) * KILLS.get(g['type'], 1) for g in w['groups'])) for w in waves])
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count'], g.get('delay', 0)) for g in w['groups']])
