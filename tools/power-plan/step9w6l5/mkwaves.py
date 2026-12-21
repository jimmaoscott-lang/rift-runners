# mkwaves.py: Overlord Spire draft waves (Claude, Dec 21; from the Storm Gantry tool). Hand mix, then every count scaled by K so the seven waves carry
# the same total creature health (count x health x wave hp) as the locked Power Plan's W6-L5 waves (waves_plan.json),
# times K2. An Airship counts with the three Jet Troopers it drops. The first Gun Drone comes alone at the end of Wave 1
# (rift A), the first Airship alone at the end of Wave 2 (rift B). Each wave starts with a different creature than the
# wave before; Waves 2 to 5 carry four kinds. Env K2, SHIP, DRONE (count scales), EASY (Easy count scale for everything
# but the lone scouts), H ("e,n,h,x"), OUT.
import json, os
HP = {'gunship': 600, 'overlord': 6200, 'skyglider': 160, 'hoverbot': 300, 'jettrooper': 200, 'riotmech': 520, 'cloudray': 240, 'stormmech': 480, 'airship': 1300 + 3 * 200, 'gundrone': 220}
GAP = {'gunship': 1.6, 'overlord': 1, 'skyglider': 0.5, 'hoverbot': 1.1, 'jettrooper': 0.6, 'riotmech': 1.6, 'cloudray': 0.7, 'stormmech': 1.4, 'airship': 3.0, 'gundrone': 0.7}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('skyglider', 7), ('hoverbot', 4), ('gunship', 1, 'alone')],
 [('jettrooper', 5), ('riotmech', 2), ('gunship', 2), ('cloudray', 4)],
 [('stormmech', 3), ('gundrone', 5), ('gunship', 2), ('hoverbot', 5)],
 [('cloudray', 5), ('airship', 1), ('riotmech', 3), ('jettrooper', 6)],
 [('gunship', 3), ('stormmech', 3), ('gundrone', 6), ('skyglider', 8)],
 [('airship', 2), ('cloudray', 5), ('riotmech', 3), ('gundrone', 6), ('hoverbot', 5)],
 [('overlord', 1, 'boss'), ('gunship', 3), ('stormmech', 3), ('airship', 1), ('gundrone', 6), ('jettrooper', 6)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for groups in mix:
        gs = []
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t == 'airship' and not tag: n *= float(os.environ.get('SHIP', 1))
            if t == 'gundrone' and not tag: n *= float(os.environ.get('DRONE', 1))
            gs.append([t, n, tag])
        waves.append(gs)
    raw = sum(WHP[i] * sum(n * HP[t] for t, n, _ in w) for i, w in enumerate(waves))
    K = tot_plan / raw * float(os.environ.get('K2', 1))
    out = []
    for i, w in enumerate(waves):
        groups = []; d = 0.0
        for t, n, tag in w:
            c = int(n) if tag in ('alone', 'boss') else max(1, round(n * K * (scale_easy if scale_easy else 1)))
            g = {'type': t, 'count': c, 'gap': GAP[t]}
            if tag == 'alone': g['delay'] = round(d + 6.0, 1)
            elif tag == 'boss': g['finalOnly'] = True; g['delay'] = 3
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
print('K', round(K, 3), 'plan total', round(tot_plan), 'fliers', sh(('skyglider', 'jettrooper', 'cloudray', 'airship', 'gundrone', 'gunship')), 'gunships', sh(('gunship',)), 'overlord', sh(('overlord',)), 'airships', sh(('airship',)), 'gun drones', sh(('gundrone',)), 'rays', sh(('cloudray',)), 'storm mechs', sh(('stormmech',)), 'riot mechs', sh(('riotmech',)))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
