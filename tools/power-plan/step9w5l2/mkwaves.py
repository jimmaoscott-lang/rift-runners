# mkwaves.py: W5-L2 Lava Steps draft waves. One road. From the planned waves (waves_plan.json):
# Pirate Wraiths cut (camo is W5-L3's lesson; W5-L1 cut them for the same reason) and their health given to Tide Runners
# and Barnacle Brutes (so fire still has a job); new creatures come alone first (Lava Drake end of Wave 1, a small
# group of Cinder Swarms end of Wave 2). VARIANT env picks a try.
import json, os
HPC = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
GAP = {'tiderunner': 0.9, 'barnaclebrute': 1.3, 'magmaslug': 1.3, 'ashimp': 0.5, 'jellydrifter': 0.9, 'gullswarm': 0.5,
       'lavadrake': 1.3, 'cinderswarm': 0.4}
def W(i, groups, tail=False):
    out, d = [], 0
    for k, g in enumerate(groups):
        t, n = g[0], g[1]
        e = {'type': t, 'count': n, 'gap': GAP[t], 'path': 'both'}
        if k: e['delay'] = round(d, 1)
        d += 2.2
        out.append(e)
    if tail: out[-1]['delay'] = round(d - 2.2 + 3.8, 1)
    return {'hp': HPC[i], 'groups': out}
V = os.environ.get('VARIANT', 'v1')
if V.startswith('v3'):
    # v3 (scout reports): each wave leads with a different creature, so the report and its question matter.
    k = {'v3': 1.0, 'v3s': 0.85}[V]
    c = lambda n: max(1, round(n * k))
    waves = [
        W(0, [('tiderunner', 8), ('jellydrifter', 4), ('lavadrake', 1)], tail=True),
        W(1, [('magmaslug', 2), ('tiderunner', 6), ('ashimp', 6), ('lavadrake', 2), ('barnaclebrute', 2), ('cinderswarm', 4)], tail=True),
        W(2, [('cinderswarm', c(12)), ('lavadrake', 2), ('tiderunner', 5), ('barnaclebrute', 2), ('jellydrifter', 3), ('ashimp', 6)]),
        W(3, [('lavadrake', 2), ('magmaslug', 2), ('cinderswarm', c(15)), ('jellydrifter', 4), ('tiderunner', 6), ('barnaclebrute', 2), ('ashimp', 7)]),
        W(4, [('magmaslug', 2), ('barnaclebrute', 3), ('lavadrake', 3), ('cinderswarm', c(18)), ('jellydrifter', 5), ('ashimp', 8), ('tiderunner', 7)]),
        W(5, [('ashimp', 10), ('lavadrake', 3), ('cinderswarm', c(20)), ('jellydrifter', 6), ('tiderunner', 8), ('barnaclebrute', 3), ('magmaslug', 3)]),
        W(6, [('lavadrake', 4), ('cinderswarm', c(22)), ('barnaclebrute', 4), ('magmaslug', 3), ('jellydrifter', 7), ('tiderunner', 9), ('ashimp', 12)]),
    ]
    S = None
else:
    S = None
S2 = {  # cinder swarm, jelly, imp, drake, slug, runner, brute counts for waves 3 to 7
 'v1': dict(sw=[12, 15, 18, 20, 22], je=[3, 4, 5, 6, 7], im=[6, 7, 8, 10, 12], dr=[2, 2, 3, 3, 4], sl=[1, 2, 2, 3, 3], ru=[5, 6, 7, 8, 9], br=[2, 2, 3, 3, 4]),
 'v2': dict(sw=[10, 12, 14, 16, 18], je=[3, 4, 5, 6, 7], im=[5, 6, 7, 8, 9], dr=[2, 3, 3, 4, 5], sl=[1, 2, 2, 3, 3], ru=[5, 6, 7, 8, 9], br=[2, 2, 3, 3, 4]),
}.get(V)
if S2:
  S = S2
  waves = [
    W(0, [('tiderunner', 8), ('jellydrifter', 4), ('lavadrake', 1)], tail=True),
    W(1, [('magmaslug', 2), ('tiderunner', 6), ('ashimp', 6), ('lavadrake', 2), ('barnaclebrute', 2), ('cinderswarm', 4)], tail=True),
  ]
  for k in range(5):
    waves.append(W(k + 2, [('lavadrake', S['dr'][k]), ('cinderswarm', S['sw'][k]), ('jellydrifter', S['je'][k]), ('tiderunner', S['ru'][k]),
                           ('barnaclebrute', S['br'][k]), ('magmaslug', S['sl'][k]), ('ashimp', S['im'][k])]))
easy = json.loads(json.dumps(waves))
for w in easy:
    for g in w['groups']:
        if g['type'] in ('cinderswarm', 'ashimp') and g['count'] > 4: g['count'] = (g['count'] + 1) // 2
json.dump({'waves': waves, 'wavesEasy': easy, 'start': 640}, open(f'waves_{V}.json', 'w'), indent=1)
print(V, [sum(g['count'] for g in w['groups']) for w in waves])
