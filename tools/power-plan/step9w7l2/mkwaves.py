# mkwaves.py: Rune Hall draft waves (Claude, Dec 22; from the Vault Gate tool). Hand mix, then every count scaled by K so
# the seven waves carry the same total creature health (count x health x wave hp) as the locked Power Plan's W7-L2 waves
# (waves_plan.json), times K2. The first Rune Golem comes alone at the end of Wave 1 from the west door (road 0); the
# first Glyph Wisps (a pack of 5) alone at the end of Wave 2 from the north door (road 1). Every other group is split
# between the doors, one creature west, the next north. Each wave starts with a different creature than the wave before.
# Env K2, GOLEM, WISP (count scales), EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), OUT.
import json, os
HP = {'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'hoverbot': 300, 'jettrooper': 200, 'riotmech': 520, 'cloudray': 240, 'stormmech': 480, 'airship': 1300 + 3 * 200, 'gundrone': 220, 'gunship': 600}
GAP = {'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'hoverbot': 1.1, 'jettrooper': 0.6, 'riotmech': 1.6, 'cloudray': 0.7, 'stormmech': 1.4, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('hoverbot', 5), ('jettrooper', 9), ('runegolem', 1, 'alone', 0)],
 [('tombswarm', 9), ('vaultguardian', 2), ('gundrone', 9), ('glyphwisp', 5, 'alone', 1)],
 [('runegolem', 2), ('glyphwisp', 6), ('stormmech', 3), ('jettrooper', 11)],
 [('vaultguardian', 2), ('tombswarm', 12), ('runegolem', 3), ('gundrone', 13)],
 [('glyphwisp', 9), ('stormmech', 4), ('runegolem', 3), ('jettrooper', 14), ('hoverbot', 4)],
 [('runegolem', 4), ('tombswarm', 14), ('vaultguardian', 2), ('glyphwisp', 9), ('gundrone', 16)],
 [('jettrooper', 14), ('runegolem', 6), ('glyphwisp', 10), ('stormmech', 5), ('gundrone', 12), ('vaultguardian', 3), ('tombswarm', 14)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for groups in mix:
        gs = []
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''; path = g[3] if len(g) > 3 else 'both'
            if t == 'runegolem' and not tag: n *= float(os.environ.get('GOLEM', 1))
            if t == 'glyphwisp' and not tag: n *= float(os.environ.get('WISP', 1))
            gs.append([t, n, tag, path])
        waves.append(gs)
    raw = sum(WHP[i] * sum(n * HP[t] for t, n, _, _ in w) for i, w in enumerate(waves))
    K = tot_plan / raw * float(os.environ.get('K2', 1))
    out = []
    for i, w in enumerate(waves):
        groups = []; d = 0.0
        for t, n, tag, path in w:
            c = int(n) if tag == 'alone' else max(1, round(n * K * (scale_easy if scale_easy else 1)))
            g = {'type': t, 'count': c, 'gap': GAP[t], 'path': path}
            if tag == 'alone': g['delay'] = round(d + 6.0, 1)
            elif d: g['delay'] = round(d, 1)
            groups.append(g); d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out, K
waves, K = build()
res = {'waves': waves, 'start': plan['start']}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))[0]
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
sh = lambda ts: round(sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] in ts) for i, w in enumerate(waves)) / al, 2)
print('K', round(K, 3), 'plan total', round(tot_plan), 'fliers', sh(('jettrooper', 'gundrone')), 'golems', sh(('runegolem',)), 'wisps', sh(('glyphwisp',)), 'giants', sh(('vaultguardian',)), 'swarm', sh(('tombswarm',)), 'mechs', sh(('stormmech', 'hoverbot')))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
