# mkwaves.py: Hangar Nine draft waves (Claude, Dec 19). Hand mix, then every count scaled by K so the seven waves carry the
# same total creature health (count x health x wave hp) as the locked Power Plan's W6-L2 waves (waves_plan.json), times K2.
# The first Jet Trooper comes alone at the end of Wave 1 (rift A), the first Riot Mech alone at the end of Wave 2 (rift B).
# Each wave starts with a different creature than the wave before. Env K2, JET, MECH (count scales), EASY (Easy count
# scale for everything but the lone scouts), H ("e,n,h,x"), OUT.
import json, os
HP = {'skyglider': 160, 'hoverbot': 300, 'emberhound': 110, 'fireelemental': 260, 'jettrooper': 200, 'riotmech': 520}
GAP = {'skyglider': 0.5, 'hoverbot': 1.1, 'emberhound': 0.45, 'fireelemental': 1.2, 'jettrooper': 0.6, 'riotmech': 1.6}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('emberhound', 10), ('fireelemental', 4), ('jettrooper', 1, 'aloneA')],
 [('skyglider', 5), ('hoverbot', 3), ('jettrooper', 6), ('riotmech', 1, 'aloneB')],
 [('riotmech', 2), ('jettrooper', 6), ('emberhound', 8), ('fireelemental', 3)],
 [('jettrooper', 8), ('hoverbot', 4), ('riotmech', 3), ('skyglider', 6)],
 [('fireelemental', 4), ('riotmech', 4), ('jettrooper', 10), ('emberhound', 10)],
 [('hoverbot', 5), ('jettrooper', 11), ('riotmech', 5), ('skyglider', 8), ('emberhound', 10)],
 [('riotmech', 6), ('skyglider', 10), ('fireelemental', 6), ('jettrooper', 13), ('hoverbot', 6), ('emberhound', 12)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for groups in mix:
        gs = []
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t == 'jettrooper' and not tag: n *= float(os.environ.get('JET', 1))
            if t == 'riotmech' and not tag: n *= float(os.environ.get('MECH', 1))
            gs.append([t, n, tag])
        waves.append(gs)
    raw = sum(WHP[i] * sum(n * HP[t] for t, n, _ in w) for i, w in enumerate(waves))
    K = tot_plan / raw * float(os.environ.get('K2', 1))
    out = []
    for i, w in enumerate(waves):
        groups = []; d = 0.0
        for t, n, tag in w:
            c = int(n) if tag.startswith('alone') else max(1, round(n * K * (scale_easy if scale_easy else 1)))
            g = {'type': t, 'count': c, 'gap': GAP[t]}
            if tag.startswith('alone'):
                g['delay'] = round(d + 6.0, 1); g['path'] = 0 if tag == 'aloneA' else 1
            else:
                g['path'] = 'both'
                if d: g['delay'] = round(d, 1)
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
print('K', round(K, 3), 'fliers', sh(('skyglider', 'jettrooper')), 'jets', sh(('jettrooper',)), 'mechs', sh(('riotmech',)), 'bots', sh(('hoverbot',)))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
