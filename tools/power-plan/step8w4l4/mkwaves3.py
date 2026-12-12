# mkwaves3.py: v4 = v3 with fewer Barnacle Brutes (rule 3: Poison Fog was a must-have on Hard, gap 30).
# Brutes 1,2,4,5,6,7,10 -> 1,2,3,4,4,5,6; the health goes to Tide Runners, Mirror Crabs and one Deep Lurker.
import json, copy
v = copy.deepcopy(json.load(open('waves_v3.json'))['waves'])
cut = {2: 3, 3: 4, 4: 4, 5: 5, 6: 6}
add = {2: [('tiderunner', 4, 0.6, 12)], 3: [('tiderunner', 4, 0.6, 14)], 4: [('mirrorcrab', 2, 2.0, 17), ('tiderunner', 2, 0.6, 19)],
       5: [('mirrorcrab', 2, 2.0, 17), ('tiderunner', 2, 0.6, 19)], 6: [('deeplurker', 1, 1, 9), ('tiderunner', 4, 0.6, 15)]}
for i, n in cut.items():
    [g for g in v[i]['groups'] if g['type'] == 'barnaclebrute'][0]['count'] = n
    for t, c, gap, d in add[i]:
        v[i]['groups'].append({'type': t, 'count': c, 'gap': gap, 'delay': d, 'path': 'both'})
json.dump({'waves': v}, open('waves_v4.json', 'w'), indent=1)
for i, x in enumerate(v): print(i + 1, x['hp'], ', '.join(f"{g['count']} {g['type']}" for g in x['groups']))
