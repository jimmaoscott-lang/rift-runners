# mkwaves.py: Gilded Crypt draft waves (Claude, Dec 23; from the Rune Hall tool). Hand mix, then every count scaled by K so
# the seven waves carry the same total creature health (count x health x wave hp) as the locked Power Plan's W7-L3 waves
# (waves_plan.json), times K2. Three roads: 0 west door, 1 north door, 2 east door. Wave 1 uses the west and north doors
# only and ends with one Gilded Beetle alone from the west door. Wave 2 ends with Crystal Spiders alone from the east
# door, the first creatures to use it. From Wave 3 every group is dealt round the three doors in turn (the sim's 'both'
# only knows two roads, so each group is written as one group a road with three times the gap and a staggered delay).
# Env K2, FLY (flier count scale), EASY (Easy count scale for everything but the lone scouts), H ("e,n,h,x"), XC (Expert
# count scale), OUT, MIX (v1...).
import json, os
HP = {'gildedbeetle': 560, 'crystalspider': 260 + 3 * 80, 'runegolem': 700, 'glyphwisp': 140, 'vaultguardian': 620, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220, 'stormmech': 480, 'hoverbot': 300}
GAP = {'gildedbeetle': 1.9, 'crystalspider': 0.9, 'runegolem': 2.0, 'glyphwisp': 0.5, 'vaultguardian': 1.8, 'tombswarm': 0.4, 'jettrooper': 0.6, 'gundrone': 0.7, 'stormmech': 1.4, 'hoverbot': 1.1}
WHP = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
FLY = float(os.environ.get('FLY', 1))
MIXES = {'v1': [
 [('tombswarm', 12, '', 'wn'), ('jettrooper', 8, '', 'wn'), ('gildedbeetle', 1, 'alone', 0)],
 [('vaultguardian', 2, '', 'wn'), ('gundrone', 8, '', 'wn'), ('glyphwisp', 5, '', 'wn'), ('crystalspider', 3, 'alone', 2)],
 [('gildedbeetle', 3), ('crystalspider', 5), ('runegolem', 1), ('jettrooper', 9)],
 [('crystalspider', 7), ('gildedbeetle', 4), ('vaultguardian', 2), ('gundrone', 11), ('glyphwisp', 6)],
 [('gildedbeetle', 5), ('tombswarm', 14), ('crystalspider', 8), ('runegolem', 2), ('jettrooper', 12)],
 [('crystalspider', 10), ('gildedbeetle', 6), ('glyphwisp', 8), ('vaultguardian', 2), ('gundrone', 16)],
 [('gildedbeetle', 8), ('crystalspider', 12), ('runegolem', 3), ('jettrooper', 12), ('gundrone', 10), ('glyphwisp', 8), ('tombswarm', 14), ('vaultguardian', 3)],
],
'v4': [  # more Hornet Drones (they jam a tower for 2 seconds), which a small bunched plan cannot hold
 [('tombswarm', 12, '', 'wn'), ('jettrooper', 8, '', 'wn'), ('gildedbeetle', 1, 'alone', 0)],
 [('vaultguardian', 2, '', 'wn'), ('gundrone', 8, '', 'wn'), ('glyphwisp', 5, '', 'wn'), ('crystalspider', 3, 'alone', 2)],
 [('gildedbeetle', 3), ('crystalspider', 5), ('runegolem', 1), ('gundrone', 10)],
 [('crystalspider', 7), ('gildedbeetle', 4), ('vaultguardian', 2), ('gundrone', 14), ('glyphwisp', 6)],
 [('gildedbeetle', 5), ('tombswarm', 14), ('crystalspider', 8), ('runegolem', 2), ('gundrone', 16)],
 [('crystalspider', 10), ('gildedbeetle', 6), ('glyphwisp', 8), ('gundrone', 22)],
 [('gildedbeetle', 8), ('crystalspider', 12), ('runegolem', 3), ('jettrooper', 10), ('gundrone', 18), ('glyphwisp', 8), ('tombswarm', 14), ('vaultguardian', 3)],
]}
mix = MIXES[os.environ.get('MIX', 'v1')]
plan = json.load(open('waves_plan.json'))
tot_plan = sum(w['hp'] * sum(g['count'] * HP.get(g['type'], 300) for g in w['groups']) for w in plan['waves'])
def deal(t, c, roads, d, first):
    """c creatures dealt round the roads in turn, starting at road `first` (so the heavy end rotates)."""
    k = len(roads); out = []
    for j in range(k):
        n = c // k + (1 if j < c % k else 0)
        if n: 
            g = {'type': t, 'count': n, 'gap': round(GAP[t] * k, 2), 'path': roads[(first + j) % k]}
            dl = round(d + j * GAP[t], 1)
            if dl: g['delay'] = dl
            out.append(g)
    return out
def build(scale_easy=None):
    raw = sum(WHP[i] * sum((g[1] * (FLY if g[0] in ('jettrooper', 'gundrone') else 1)) * HP[g[0]] for g in w) for i, w in enumerate(mix))
    K = tot_plan / raw * float(os.environ.get('K2', 1))
    out = []; first = 0
    for i, w in enumerate(mix):
        groups = []; d = 0.0
        for g in w:
            t, n = g[0], g[1]; tag = g[2] if len(g) > 2 else ''; path = g[3] if len(g) > 3 else 'all'
            if t in ('jettrooper', 'gundrone'): n *= FLY
            if tag == 'alone':
                gg = {'type': t, 'count': int(n), 'gap': GAP[t], 'path': path, 'delay': round(d + 6.0, 1)}; groups.append(gg)
            else:
                c = max(1, round(n * K * (scale_easy if scale_easy else 1)))
                groups += deal(t, c, [0, 1] if path == 'wn' else [0, 1, 2], d, first); first += 1
            d += 2.2
        out.append({'hp': WHP[i], 'groups': groups})
    return out, K
waves, K = build()
res = {'waves': waves, 'start': plan['start']}
if os.environ.get('EASY'): res['wavesEasy'] = build(float(os.environ['EASY']))[0]
if os.environ.get('H'):
    e, n, h, x = map(float, os.environ['H'].split(',')); res['balance'] = {'easy': e, 'normal': n, 'hard': h, 'expert': x}
if os.environ.get('XC'): res['countScale'] = {'expert': float(os.environ['XC'])}
json.dump(res, open(os.environ.get('OUT', 'waves_draft.json'), 'w'), indent=1)
al = sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups']) for i, w in enumerate(waves))
sh = lambda ts: round(sum(WHP[i] * sum(g['count'] * HP[g['type']] for g in w['groups'] if g['type'] in ts) for i, w in enumerate(waves)) / al, 2)
print('K', round(K, 3), 'plan total', round(tot_plan), 'now', round(al), 'fliers', sh(('jettrooper', 'gundrone')), 'beetles', sh(('gildedbeetle',)), 'spiders', sh(('crystalspider',)), 'golems', sh(('runegolem',)), 'wisps', sh(('glyphwisp',)), 'giants', sh(('vaultguardian',)), 'swarm', sh(('tombswarm',)))
for i, w in enumerate(waves):
    tot = {}
    for g in w['groups']: tot[g['type']] = tot.get(g['type'], 0) + g['count']
    print(i + 1, tot)
