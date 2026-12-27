# mkwaves.py: Hydra Pools draft waves (Claude, Dec 27; from the Null Field tool). Hand mix on one road.
# Wave 1 ends with one Rift Hydra alone; Wave 2 ends with one Shade Lord alone.
# Env EASYDROP=type,type (creatures the Easy list leaves out), EASYLAST=type (one of it in the Easy list's last wave),
# EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert count scale), CHRONO, GAMMA (level-only
# Gamma Ray glow power), TRAPS="spike:0.8,fog:0.8" (other level-only rows), OUT, MIX, START.
import json, os
HP = {'rifthydra': 900 + 3 * 120, 'shadelord': 600, 'nullswarm': 120, 'mirrorknight': 700, 'riftwraith': 420, 'voidhulk': 1500, 'vaultdrake': 300, 'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'rifthydra': 2.2, 'shadelord': 1.4, 'nullswarm': 0.5, 'mirrorknight': 1.8, 'riftwraith': 1.0, 'voidhulk': 3.0, 'vaultdrake': 0.9, 'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
MIXES = {'h1': [
 [('tombswarm', 8), ('vaultguardian', 2), ('rifthydra', 1, 'alone')],
 [('jettrooper', 4), ('crystalspider', 3), ('nullswarm', 4), ('shadelord', 1, 'alone')],
 [('rifthydra', 1), ('shadelord', 2), ('nullswarm', 6), ('gundrone', 4), ('runegolem', 1)],
 [('rifthydra', 2), ('shadelord', 2), ('mirrorknight', 1), ('crystalspider', 3), ('tombswarm', 6)],
 [('rifthydra', 2), ('shadelord', 3), ('nullswarm', 8), ('mirrorknight', 1), ('voidhulk', 1), ('shadowtwin', 2)],
 [('rifthydra', 3), ('shadelord', 3), ('mirrorknight', 2), ('riftwraith', 1), ('nullswarm', 8), ('gundrone', 4)],
 [('rifthydra', 4), ('shadelord', 4), ('mirrorknight', 2), ('riftwraith', 2), ('voidhulk', 1), ('nullswarm', 10), ('runegolem', 2), ('crystalspider', 3), ('jettrooper', 4)],
]}
# h2: one Rift Hydra fewer in Waves 6 and 7 and no Void Hulk in Wave 5 (h1 came to 103,720 health, Null Field has 89,910).
MIXES['h2'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('rifthydra', 1, 'alone')],
 [('jettrooper', 4), ('crystalspider', 3), ('nullswarm', 4), ('shadelord', 1, 'alone')],
 [('rifthydra', 1), ('shadelord', 2), ('nullswarm', 6), ('gundrone', 4), ('runegolem', 1)],
 [('rifthydra', 2), ('shadelord', 2), ('mirrorknight', 1), ('crystalspider', 3), ('tombswarm', 6)],
 [('rifthydra', 2), ('shadelord', 3), ('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2)],
 [('rifthydra', 2), ('shadelord', 3), ('mirrorknight', 2), ('riftwraith', 1), ('nullswarm', 8), ('gundrone', 4)],
 [('rifthydra', 3), ('shadelord', 4), ('mirrorknight', 2), ('riftwraith', 2), ('voidhulk', 1), ('nullswarm', 10), ('runegolem', 2), ('crystalspider', 3), ('jettrooper', 4)],
]
# h3: Rift Wraiths in the last wave only (two). With h2 the robot's lost plans on Easy and Normal lost to wraiths (5 to 7 through
# a battle) and Normal hardly moved with health (52.5% at 0.28, 45.5% at 0.34). One more Shadow Twin in Wave 6 in the wraith's place.
MIXES['h3'] = [list(w) for w in MIXES['h2']]
MIXES['h3'][5] = [('rifthydra', 2), ('shadelord', 3), ('mirrorknight', 2), ('shadowtwin', 1), ('nullswarm', 8), ('gundrone', 4)]
# h4: the Rift Wraiths come in Wave 6 only (two) and never in the last wave. The Lab's extra waves (played until the Rift Locks are
# open) repeat the LAST wave, so a wraith in Wave 7 came back in every extra wave: with h3 a lost Easy plan let 6.8 wraiths through
# with one wraith on its list. Now the wave that repeats holds this level's own creatures.
MIXES['h4'] = [list(w) for w in MIXES['h3']]
MIXES['h4'][5] = [('rifthydra', 2), ('shadelord', 3), ('mirrorknight', 2), ('riftwraith', 2), ('nullswarm', 8), ('gundrone', 4)]
MIXES['h4'][6] = [('rifthydra', 3), ('shadelord', 4), ('mirrorknight', 2), ('shadowtwin', 2), ('voidhulk', 1), ('nullswarm', 10), ('runegolem', 2), ('crystalspider', 3), ('jettrooper', 4)]
# h5: a lighter Wave 1 (10 Tomb Swarm and the lone Rift Hydra; no Vault Guardians). With h4 Wave 1 held 3,140 health against
# Null Field's 2,000, because the lone scout is a Hydra (900 plus three Null Swarm) where Null Field's was one Null Swarm. The fixed
# Test Plans let both Vault Guardians and the Hydra through in Wave 1 on Normal and Hard, whatever they built later.
MIXES['h5'] = [list(w) for w in MIXES['h4']]
MIXES['h5'][0] = [('tombswarm', 10), ('rifthydra', 1, 'alone')]
# h6 (a what-if, not the draft): four Shade Lords fewer (11 in place of 15: one fewer in Waves 3, 5, 6 and 7), with a Mirror Knight
# or Crystal Spiders in their place. Asked: is it the number of Shade Lords that beats the fixed Test Plans on Normal?
MIXES['h6'] = [list(w) for w in MIXES['h5']]
MIXES['h6'][2] = [('rifthydra', 1), ('shadelord', 1), ('nullswarm', 6), ('gundrone', 4), ('runegolem', 1), ('crystalspider', 1)]
MIXES['h6'][4] = [('rifthydra', 2), ('shadelord', 2), ('nullswarm', 8), ('mirrorknight', 2), ('shadowtwin', 2)]
MIXES['h6'][5] = [('rifthydra', 2), ('shadelord', 2), ('mirrorknight', 2), ('riftwraith', 2), ('nullswarm', 8), ('gundrone', 4), ('crystalspider', 1)]
MIXES['h6'][6] = [('rifthydra', 3), ('shadelord', 3), ('mirrorknight', 2), ('shadowtwin', 2), ('voidhulk', 1), ('nullswarm', 10), ('runegolem', 2), ('crystalspider', 4), ('jettrooper', 4)]
# Stage 1b (Dec 27), on the traced map: the Intel cards plan loses Hard in Waves 2 and 3 (at 0.52 its best version loses 4.3 of
# the Anchor's 20 in Wave 2 and 15.0 in Wave 3: Hornet Drones 3.3 of 4 get through, Shade Lords 1.6, Null Swarm 1.8). Tries:
# t1: two Jet Troopers in Wave 2 (4 before; 2 Null Swarm in their place). t2: t1 and two Hornet Drones in Wave 3 (4 before; 4 Tomb
# Swarm in their place). t3: t2 and one Shade Lord in Wave 3 (2 before; 1 Crystal Spider in its place). t4: t3 with no Hornet Drones
# in Wave 3 at all (6 Tomb Swarm in their place) and 6 in Wave 6.
T = {k: [list(w) for w in MIXES['h5']] for k in ('t1', 't2', 't3', 't4', 't5', 't6')}
for k in T: T[k][1] = [('jettrooper', 2), ('crystalspider', 3), ('nullswarm', 6), ('shadelord', 1, 'alone')]
T['t2'][2] = [('rifthydra', 1), ('shadelord', 2), ('nullswarm', 6), ('gundrone', 2), ('tombswarm', 4), ('runegolem', 1)]
T['t3'][2] = [('rifthydra', 1), ('shadelord', 1), ('nullswarm', 6), ('gundrone', 2), ('tombswarm', 4), ('runegolem', 1), ('crystalspider', 1)]
T['t4'][2] = [('rifthydra', 1), ('shadelord', 1), ('nullswarm', 6), ('tombswarm', 6), ('runegolem', 1), ('crystalspider', 1)]
T['t4'][5] = [('rifthydra', 2), ('shadelord', 3), ('mirrorknight', 2), ('riftwraith', 2), ('nullswarm', 8), ('gundrone', 6)]
T['t5'][2] = [('rifthydra', 1), ('shadelord', 2), ('nullswarm', 6), ('tombswarm', 6), ('runegolem', 1)]
T['t5'][5] = T['t4'][5]
T['t6'][1] = list(MIXES['h5'][1]); T['t6'][2] = T['t5'][2]; T['t6'][5] = T['t4'][5]
MIXES.update(T)
# h7 = t2, the stage 1b mix: Wave 2 has 2 Jet Troopers (4 before) and 6 Null Swarm (4 before); Wave 3 has 2 Hornet Drones (4 before)
# and 4 Tomb Swarm more. On the traced map at Hard 0.52 the Intel cards plan then loses 0.6 of the Anchor in Wave 2 and 6.1 in
# Wave 3 (h5: 4.3 and 15.0) and lasts to Wave 6 or 7. It still wins 0 of 8 there: no early-wave change got it to 4 of 8 (t3 and
# t4, which also take a Shade Lord and every Hornet Drone out of Wave 3, win 0 of 8 at 0.46 and up, 2 of 8 at 0.42). On Normal 0.42
# it goes from 7 of 8 to 8 of 8. The best plan's Hard headroom moves by 0.03. t5 and t6 change Wave 3 only.
MIXES['h7'] = T['t2']
mix = MIXES[os.environ.get('MIX', 'h1')]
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
print('total', round(al), {k: round(v, 2) for k, v in sorted(tot.items(), key=lambda x: -x[1])}, 'fliers', round(sum(tot.get(k, 0) for k in ('jettrooper', 'gundrone', 'vaultdrake')), 2), 'sand', round(sum(tot.get(k, 0) for k in ('riftwraith', 'sandwraith', 'vaultdrake')), 2))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count'], g.get('delay', 0)) for g in w['groups']])
