# mkwaves.py: Null Field draft waves (Claude, Dec 26; from the Rift Edge tool). Hand mix on one road.
# Wave 1 ends with one Null Swarm alone; Wave 2 ends with one Mirror Knight alone.
# Env EASYDROP=type,type (creatures the Easy list leaves out), EASYLAST=type (one of it in the Easy list's last wave),
# EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert count scale), CHRONO, GAMMA (level-only Gamma Ray glow power), OUT, MIX, START.
import json, os
HP = {'nullswarm': 120, 'mirrorknight': 700, 'riftwraith': 420, 'voidhulk': 1500, 'vaultdrake': 300, 'sandwraith': 300, 'shadowtwin': 280 + 2 * 140, 'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'nullswarm': 0.5, 'mirrorknight': 1.8, 'riftwraith': 1.0, 'voidhulk': 3.0, 'vaultdrake': 0.9, 'sandwraith': 0.9, 'shadowtwin': 1.0, 'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
MIXES = {'v1': [
 [('tombswarm', 8), ('vaultguardian', 2), ('nullswarm', 1, 'alone')],
 [('jettrooper', 5), ('gildedbeetle', 2), ('riftwraith', 2), ('mirrorknight', 1, 'alone')],
 [('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2), ('gundrone', 5), ('runegolem', 1)],
 [('voidhulk', 1), ('mirrorknight', 2), ('nullswarm', 10), ('riftwraith', 2), ('crystalspider', 3)],
 [('nullswarm', 12), ('mirrorknight', 3), ('shadowtwin', 2), ('voidhulk', 1), ('jettrooper', 6), ('vaultdrake', 1)],
 [('voidhulk', 2), ('mirrorknight', 3), ('nullswarm', 14), ('riftwraith', 2), ('crystalspider', 3), ('gundrone', 6)],
 [('mirrorknight', 4), ('nullswarm', 16), ('runegolem', 2), ('riftwraith', 3), ('voidhulk', 2), ('shadowtwin', 3), ('vaultdrake', 2), ('jettrooper', 6)],
]}
# v2: far fewer wraiths and drakes (weak plans with no light lost to them at every health, as on Rift Edge); spiders and beetles fill in.
MIXES['v2'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('nullswarm', 1, 'alone')],
 [('jettrooper', 5), ('gildedbeetle', 2), ('crystalspider', 3), ('mirrorknight', 1, 'alone')],
 [('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2), ('gundrone', 5), ('runegolem', 1)],
 [('voidhulk', 1), ('mirrorknight', 2), ('nullswarm', 10), ('riftwraith', 1), ('crystalspider', 3)],
 [('nullswarm', 12), ('mirrorknight', 3), ('shadowtwin', 2), ('voidhulk', 1), ('jettrooper', 6)],
 [('voidhulk', 2), ('mirrorknight', 3), ('nullswarm', 14), ('riftwraith', 2), ('gildedbeetle', 2), ('gundrone', 6)],
 [('mirrorknight', 4), ('nullswarm', 16), ('runegolem', 2), ('riftwraith', 2), ('voidhulk', 2), ('shadowtwin', 3), ('vaultdrake', 1), ('jettrooper', 6)],
]
# v3: wraiths only in Waves 6 and 7 and no drake (Easy random plans with no light lost to the wraiths of v2 at any health).
MIXES['v3'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('nullswarm', 1, 'alone')],
 [('jettrooper', 5), ('gildedbeetle', 2), ('crystalspider', 3), ('mirrorknight', 1, 'alone')],
 [('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2), ('gundrone', 5), ('runegolem', 1)],
 [('voidhulk', 1), ('mirrorknight', 2), ('nullswarm', 10), ('crystalspider', 3), ('gildedbeetle', 1)],
 [('nullswarm', 12), ('mirrorknight', 3), ('shadowtwin', 2), ('voidhulk', 1), ('jettrooper', 6)],
 [('voidhulk', 2), ('mirrorknight', 3), ('nullswarm', 14), ('riftwraith', 1), ('gildedbeetle', 2), ('gundrone', 6)],
 [('mirrorknight', 4), ('nullswarm', 16), ('runegolem', 2), ('riftwraith', 2), ('voidhulk', 2), ('shadowtwin', 3), ('crystalspider', 3), ('jettrooper', 6)],
]
# v4: three Void Hulks instead of eight and no Gilded Beetles. With v3 the robot lost 15.5 points on Hard when the Gamma Ray was
# taken away (Rule 3 allows 15): too much of the level's health sat behind thick plates. Swarms, spiders and twins fill in.
MIXES['v4'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('nullswarm', 1, 'alone')],
 [('jettrooper', 5), ('crystalspider', 3), ('shadowtwin', 2), ('mirrorknight', 1, 'alone')],
 [('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2), ('gundrone', 5), ('runegolem', 1)],
 [('mirrorknight', 2), ('nullswarm', 10), ('crystalspider', 3), ('voidhulk', 1), ('tombswarm', 6)],
 [('nullswarm', 12), ('mirrorknight', 3), ('shadowtwin', 3), ('jettrooper', 6), ('runegolem', 1)],
 [('voidhulk', 1), ('mirrorknight', 3), ('nullswarm', 14), ('riftwraith', 1), ('crystalspider', 4), ('gundrone', 6)],
 [('mirrorknight', 4), ('nullswarm', 16), ('runegolem', 2), ('riftwraith', 2), ('voidhulk', 1), ('shadowtwin', 4), ('crystalspider', 3), ('jettrooper', 6)],
]
# v5: fewer fliers. Without the Gamma Ray the robot's plans on v4 lost to Jet Troopers and Hornet Drones (the Gamma Ray was its
# main tower that reaches the air), 20 points under control. Jets in Waves 2 and 7 only, drones in Waves 3 and 6, one fewer each.
MIXES['v5'] = [
 [('tombswarm', 8), ('vaultguardian', 2), ('nullswarm', 1, 'alone')],
 [('jettrooper', 4), ('crystalspider', 3), ('shadowtwin', 2), ('mirrorknight', 1, 'alone')],
 [('nullswarm', 8), ('mirrorknight', 1), ('shadowtwin', 2), ('gundrone', 4), ('runegolem', 1)],
 [('mirrorknight', 2), ('nullswarm', 10), ('crystalspider', 3), ('voidhulk', 1), ('tombswarm', 6)],
 [('nullswarm', 12), ('mirrorknight', 3), ('shadowtwin', 3), ('tombswarm', 8), ('runegolem', 1)],
 [('voidhulk', 1), ('mirrorknight', 3), ('nullswarm', 14), ('riftwraith', 1), ('crystalspider', 4), ('gundrone', 5)],
 [('mirrorknight', 4), ('nullswarm', 16), ('runegolem', 2), ('riftwraith', 2), ('voidhulk', 1), ('shadowtwin', 4), ('crystalspider', 3), ('jettrooper', 5)],
]
# v6 and v7 (stage 1b, Dec 26): fewer Shadow Twins (the Intel cards plan lost Hard to them). v6 takes one from Waves 3, 5 and 7 and
# puts Tomb Swarm in; v7 also takes one from Wave 2 and one more from Wave 7.
import copy
def less(base, cuts, adds):
    m = copy.deepcopy(MIXES[base])
    for w, n in cuts.items(): m[w - 1] = [(g[0], g[1] - n) + tuple(g[2:]) if g[0] == 'shadowtwin' else g for g in m[w - 1]]
    for w, (t, n) in adds.items():
        if any(g[0] == t for g in m[w - 1]): m[w - 1] = [(g[0], g[1] + n) + tuple(g[2:]) if g[0] == t else g for g in m[w - 1]]
        else: m[w - 1].append((t, n))
    return m
MIXES['v6'] = less('v5', {3: 1, 5: 1, 7: 1}, {3: ('tombswarm', 4), 5: ('tombswarm', 4), 7: ('nullswarm', 2)})
MIXES['v7'] = less('v5', {2: 1, 3: 1, 5: 1, 7: 2}, {3: ('tombswarm', 4), 5: ('tombswarm', 4), 7: ('nullswarm', 4)})
mix = MIXES[os.environ.get('MIX', 'v1')]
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
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
tot = {}
for i, w in enumerate(waves):
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + WHP[i] * g['count'] * HP[g['type']] / al
print('total', round(al), {k: round(v, 2) for k, v in sorted(tot.items(), key=lambda x: -x[1])}, 'fliers', round(sum(tot.get(k, 0) for k in ('jettrooper', 'gundrone', 'vaultdrake')), 2), 'sand', round(sum(tot.get(k, 0) for k in ('riftwraith', 'sandwraith', 'vaultdrake')), 2))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count'], g.get('delay', 0)) for g in w['groups']])
