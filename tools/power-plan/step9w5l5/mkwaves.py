# mkwaves.py: Titan Forge draft waves (Claude, Dec 17). Hand mix, then every count scaled by K so the seven waves carry the
# same total creature health (count x health x wave hp) as the locked Power Plan's W5-L5 waves (waves_plan.json), times K2.
# The Titan comes once, in the Final Wave only. Env K2 (default 1), FE (Fire Elemental count scale), EASY (Easy count
# scale for everything but the Titan and the first scouts), H (health "e,n,h,x"), OUT.
import json, os, math
HP = {'ashtitan': 4600, 'fireelemental': 260, 'obsidianknight': 420, 'smokephantom': 170, 'rockcharger': 340, 'emberhound': 110,
      'magmaslug': 380, 'ashimp': 70, 'lavadrake': 320, 'cinderswarm': 60}
GAP = {'ashtitan': 1, 'fireelemental': 1.2, 'obsidianknight': 1.3, 'smokephantom': 0.9, 'rockcharger': 1.4, 'emberhound': 0.45,
       'magmaslug': 1.4, 'ashimp': 0.5, 'lavadrake': 1.3, 'cinderswarm': 0.4}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('obsidianknight', 4), ('cinderswarm', 12), ('fireelemental', 1, 'alone')],
 [('magmaslug', 4), ('smokephantom', 3), ('emberhound', 6), ('fireelemental', 2), ('ashimp', 8)],
 [('rockcharger', 3), ('fireelemental', 5), ('lavadrake', 3), ('emberhound', 8), ('obsidianknight', 3)],
 [('smokephantom', 4), ('fireelemental', 8), ('magmaslug', 4), ('cinderswarm', 14)],
 [('obsidianknight', 4), ('fireelemental', 8), ('rockcharger', 4), ('emberhound', 12), ('ashimp', 10)],
 [('lavadrake', 4), ('fireelemental', 10), ('smokephantom', 5), ('magmaslug', 4), ('cinderswarm', 16)],
 [('ashtitan', 1, 'final'), ('fireelemental', 6), ('obsidianknight', 4), ('rockcharger', 4), ('emberhound', 10), ('lavadrake', 4)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for i, groups in enumerate(mix):
        gs = []; delay = 0
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t == 'fireelemental': n *= float(os.environ.get('FE', 1))
            gs.append([t, n, tag])
        waves.append(gs)
    raw = sum(WHP[i] * sum(n * HP[t] for t, n, _ in w) for i, w in enumerate(waves))
    K = tot_plan / raw * float(os.environ.get('K2', 1))
    out = []
    for i, w in enumerate(waves):
        groups = []; d = 0.0
        for t, n, tag in w:
            c = int(n) if tag in ('alone', 'final') else max(1, round(n * K * (scale_easy if scale_easy else 1)))
            g = {'type': t, 'count': c, 'gap': GAP[t]}
            if tag == 'final': g['finalOnly'] = True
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
fl = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] in ('ashimp', 'lavadrake')) for i, w in enumerate(waves))
fe = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] == 'fireelemental') for i, w in enumerate(waves))
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
print('K', round(K, 3), 'fliers', round(fl / al, 2), 'elementals', round(fe / al, 2))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
