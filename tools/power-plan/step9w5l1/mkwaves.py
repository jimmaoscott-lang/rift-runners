# mkwaves.py: W5-L1 draft waves. v1: the planned creature set (Tide Runner, Barnacle Brute, Magma Slug, Ash Imp,
# Jelly Drifter, Pirate Wraith), fliers cut from 48% to about a quarter, scouts first, both roads (groups alternate).
import json
HPC = [1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6]
GAP = {'tiderunner': 0.9, 'barnaclebrute': 1.3, 'magmaslug': 1.3, 'ashimp': 0.5, 'jellydrifter': 0.9, 'piratewraith': 0.9}
def W(i, groups):
    out, d = [], 0
    for k, g in enumerate(groups):
        t, n = g[0], g[1]; path = g[2] if len(g) > 2 else 'both'
        e = {'type': t, 'count': n, 'gap': GAP[t], 'path': path}
        if k: e['delay'] = round(d, 1)
        d += 2.2 if k < len(groups) - 1 else 0
        out.append(e)
    if groups[-1][1] == 1 or (len(groups[-1]) > 2): out[-1]['delay'] = round(d + 3.8, 1)
    return {'hp': HPC[i], 'groups': out}
v1 = [
    W(0, [('tiderunner', 8), ('barnaclebrute', 3), ('magmaslug', 1, 0)]),
    W(1, [('magmaslug', 3), ('tiderunner', 6), ('barnaclebrute', 2), ('jellydrifter', 3), ('ashimp', 4, 1)]),
    W(2, [('magmaslug', 4), ('ashimp', 8), ('tiderunner', 6), ('barnaclebrute', 2), ('jellydrifter', 3), ('piratewraith', 2)]),
    W(3, [('magmaslug', 5), ('ashimp', 10), ('tiderunner', 8), ('barnaclebrute', 3), ('jellydrifter', 4), ('piratewraith', 2)]),
    W(4, [('magmaslug', 6), ('ashimp', 12), ('tiderunner', 9), ('barnaclebrute', 3), ('jellydrifter', 4), ('piratewraith', 3)]),
    W(5, [('magmaslug', 7), ('ashimp', 14), ('tiderunner', 10), ('barnaclebrute', 4), ('jellydrifter', 5), ('piratewraith', 3)]),
    W(6, [('magmaslug', 8), ('ashimp', 16), ('tiderunner', 12), ('barnaclebrute', 4), ('jellydrifter', 6), ('piratewraith', 4)]),
]
json.dump({'waves': v1}, open('waves_v1.json', 'w'), indent=1)
