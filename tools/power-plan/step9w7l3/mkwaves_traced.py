"""mkwaves_traced.py (stage 1b, Dec 23, 2026): waves_draft.json with more Hornet Drones (they jam a tower for 2 seconds, which
hurts a small bunched plan most). Env SET = comma list of WAVE:TYPE:N (that creature becomes N creatures in that wave; 0
takes it out; a type not in the wave yet is added at the end). Easy gets half of N. Every group is dealt round the three
doors in turn, as in mkwaves.py. Env H "e,n,h,x", OUT, XC, CHRONO (the Chrono Tower's harm on this level, trapPower.chrono).
The final waves_traced.json is the draft waves with no SET at all and CHRONO=0.4: more hornets hurt the full plans as much
as the compact plan (brief, section 1b)."""
import json, os
w = json.load(open('waves_draft.json'))
HP = {'gildedbeetle': 560, 'crystalspider': 500, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
GAP = {'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7}
tot = lambda ws, ts=None: sum(x['hp'] * sum(g['count'] * HP[g['type']] for g in x['groups'] if not ts or g['type'] in ts) for x in ws)
b0 = tot(w['waves'])
def put(wave, t, n):
    old = [g for g in wave['groups'] if g['type'] == t]
    if old: d = min(g.get('delay', 0) for g in old); first = old[0]['path']; at = wave['groups'].index(old[0])
    else: d = max(g.get('delay', 0) for g in wave['groups']); first = 0; at = len(wave['groups'])
    rest = [g for g in wave['groups'] if g['type'] != t]; new = []
    for j in range(3):
        c = n // 3 + (1 if j < n % 3 else 0)
        if c:
            g = {'type': t, 'count': c, 'gap': round(GAP[t] * 3, 2), 'path': (first + j) % 3}; dl = round(d + j * GAP[t], 1)
            if dl: g['delay'] = dl
            new.append(g)
    wave['groups'] = rest[:at] + new + rest[at:]
for s in filter(None, os.environ.get('SET', '').split(',')):
    i, t, n = s.split(':'); i = int(i) - 1; n = int(n)
    put(w['waves'][i], t, n); put(w['wavesEasy'][i], t, 0 if n == 0 else max(1, round(n / 2)))
if os.environ.get('H'): w['balance'] = dict(zip(('easy', 'normal', 'hard', 'expert'), map(float, os.environ['H'].split(','))))
if os.environ.get('XC'): w['countScale'] = {'expert': float(os.environ['XC'])}
if os.environ.get('CHRONO'): w['trapPower'] = {'chrono': float(os.environ['CHRONO'])}
json.dump(w, open(os.environ.get('OUT', 'waves_traced.json'), 'w'), indent=1)
a = tot(w['waves']); print(os.environ.get('OUT', ''), 'health', round(b0), '->', round(a), {t: round(tot(w['waves'], [t]) / a, 2) for t in HP})
def c(x):
    r = {}
    for g in x['groups']: r[g['type']] = r.get(g['type'], 0) + g['count']
    return r
if not os.environ.get('Q'):
    for k in ('waves', 'wavesEasy'):
        for i, x in enumerate(w[k]): print(k, i + 1, c(x))
