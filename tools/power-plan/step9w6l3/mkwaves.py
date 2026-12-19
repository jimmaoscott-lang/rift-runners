# mkwaves.py: Cloud Deck draft waves (Claude, Dec 19). Hand mix, then every count scaled by K so the seven waves carry the
# same total creature health (count x health x wave hp) as the locked Power Plan's W6-L3 waves (waves_plan.json), times K2.
# The first Cloud Ray comes alone at the end of Wave 1 (rift A), the first Storm Mech alone at the end of Wave 2 (rift B).
# Each wave starts with a different creature than the wave before. Env K2, RAY, MECH (count scales), EASY (Easy count
# scale for everything but the lone scouts), H ("e,n,h,x"), OUT.
import json, os
HP = {'skyglider': 160, 'hoverbot': 300, 'jettrooper': 200, 'riotmech': 520, 'cloudray': 240, 'stormmech': 480}
GAP = {'skyglider': 0.5, 'hoverbot': 1.1, 'jettrooper': 0.6, 'riotmech': 1.6, 'cloudray': 0.7, 'stormmech': 1.4}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('skyglider', 8), ('hoverbot', 4), ('cloudray', 1, 'aloneA')],
 [('jettrooper', 4), ('hoverbot', 3), ('cloudray', 4), ('stormmech', 1, 'aloneB')],
 [('stormmech', 2), ('cloudray', 5), ('skyglider', 6), ('riotmech', 1)],
 [('cloudray', 6), ('jettrooper', 5), ('stormmech', 3), ('hoverbot', 3)],
 [('riotmech', 2), ('stormmech', 3), ('cloudray', 7), ('skyglider', 7)],
 [('hoverbot', 4), ('cloudray', 8), ('stormmech', 4), ('jettrooper', 6), ('riotmech', 2)],
 [('stormmech', 5), ('skyglider', 8), ('cloudray', 9), ('riotmech', 3), ('jettrooper', 7), ('hoverbot', 4)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for groups in mix:
        gs = []
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t == 'cloudray' and not tag: n *= float(os.environ.get('RAY', 1))
            if t == 'stormmech' and not tag: n *= float(os.environ.get('MECH', 1))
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
print('K', round(K, 3), 'fliers', sh(('skyglider', 'jettrooper', 'cloudray')), 'rays', sh(('cloudray',)), 'storm mechs', sh(('stormmech',)), 'riot mechs', sh(('riotmech',)))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
