# mkwaves.py: Skyport Docks draft waves (Claude, Dec 17). Hand mix, then every count scaled by K so the seven waves carry the
# same total creature health (count x health x wave hp) as the locked Power Plan's W6-L1 waves (waves_plan.json), times K2.
# The first Sky Glider comes alone at the end of Wave 1 (rift A), the first Hover Bot alone at the end of Wave 2 (rift B).
# Each wave starts with a different creature (scout question: sequence). Env K2, GL (Sky Glider count scale), BOT (Hover
# Bot count scale), EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), OUT.
import json, os, math
HP = {'skyglider': 160, 'hoverbot': 300, 'smokephantom': 170, 'rockcharger': 340, 'emberhound': 110, 'fireelemental': 260}
GAP = {'skyglider': 0.5, 'hoverbot': 1.1, 'smokephantom': 0.9, 'rockcharger': 1.4, 'emberhound': 0.45, 'fireelemental': 1.2}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
mix = [
 [('emberhound', 8), ('rockcharger', 3), ('skyglider', 1, 'aloneA')],
 [('skyglider', 6), ('emberhound', 6), ('fireelemental', 3), ('hoverbot', 1, 'aloneB')],
 [('hoverbot', 4), ('skyglider', 8), ('emberhound', 8), ('smokephantom', 3)],
 [('rockcharger', 3), ('skyglider', 10), ('hoverbot', 5), ('fireelemental', 4)],
 [('smokephantom', 4), ('hoverbot', 6), ('emberhound', 10), ('skyglider', 12)],
 [('fireelemental', 5), ('skyglider', 14), ('hoverbot', 7), ('rockcharger', 4), ('emberhound', 10)],
 [('skyglider', 16), ('hoverbot', 9), ('smokephantom', 5), ('rockcharger', 4), ('fireelemental', 6), ('emberhound', 12)],
]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def build(scale_easy=None):
    waves = []
    for i, groups in enumerate(mix):
        gs = []; delay = 0
        for g in groups:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''
            if t == 'skyglider' and not tag: n *= float(os.environ.get('GL', 1))
            if t == 'hoverbot' and not tag: n *= float(os.environ.get('BOT', 1))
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
fl = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] == 'skyglider') for i, w in enumerate(waves))
fe = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] == 'hoverbot') for i, w in enumerate(waves))
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
print('K', round(K, 3), 'fliers', round(fl / al, 2), 'bots', round(fe / al, 2))
for i, w in enumerate(waves): print(i + 1, [(g['type'], g['count']) for g in w['groups']])
