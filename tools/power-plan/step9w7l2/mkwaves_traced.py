"""mkwaves_traced.py (stage 1b, Dec 22, 2026): waves_draft.json with Hornet Drones moved into Waves 5 and 6. Wave 5: the 12
Jet Troopers become 11 Hornet Drones. Wave 6: the 2 Vault Guardians become 6 more Hornet Drones (14 to 20). Every other group
and count is the draft's; total creature health stays within half a percent. Easy keeps 0.6 of the counts. Env H, OUT."""
import json, os
w = json.load(open('waves_draft.json')); HP = {'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'hoverbot': 300, 'jettrooper': 200, 'stormmech': 480, 'gundrone': 220}
tot = lambda ws, ts=None: sum(x['hp'] * sum(g['count'] * HP[g['type']] for g in x['groups'] if not ts or g['type'] in ts) for x in ws)
before = tot(w['waves'])
for key, a, b in (('waves', 11, 20), ('wavesEasy', 7, 12)):
    g5, g6 = w[key][4]['groups'], w[key][5]['groups']
    for g in g5:
        if g['type'] == 'jettrooper': g.update(type='gundrone', count=a, gap=0.7)
    d = [g['delay'] for g in g6 if g.get('delay')]; g6[:] = [g for g in g6 if g['type'] != 'vaultguardian']
    for g, dd in zip(g6[1:], d): g['delay'] = dd
    for g in g6:
        if g['type'] == 'gundrone': g['count'] = b
if os.environ.get('H'): w['balance'] = dict(zip(('easy', 'normal', 'hard', 'expert'), map(float, os.environ['H'].split(','))))
json.dump(w, open(os.environ.get('OUT', 'waves_traced.json'), 'w'), indent=1)
a = tot(w['waves']); print('health', before, '->', a, {t: round(tot(w['waves'], [t]) / a, 2) for t in HP})
for k in ('waves', 'wavesEasy'):
    for i, x in enumerate(w[k]): print(k, i + 1, [(g['type'], g['count'], g['path'], g.get('delay')) for g in x['groups']])
