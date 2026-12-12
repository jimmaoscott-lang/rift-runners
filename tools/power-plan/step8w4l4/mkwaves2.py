# mkwaves2.py: v2 = planned waves, but the first Jelly Drifter comes alone at the end of Wave 2 (the other 2 join Wave 3).
# v3 = v2 plus Mist Stalkers so the Sentinel Lens has a job before the boss: 1 alone at the end of Wave 3, 3 in Wave 5, 3 in Wave 6.
import json, copy
w = json.load(open('waves_v1.json'))['waves']
v2 = copy.deepcopy(w)
g = [x for x in v2[1]['groups'] if x['type'] == 'jellydrifter'][0]; v2[1]['groups'].remove(g)
v2[1]['groups'].append({'type': 'jellydrifter', 'count': 1, 'gap': 1, 'delay': 16, 'path': 'both'})
[x for x in v2[2]['groups'] if x['type'] == 'jellydrifter'][0]['count'] += 2
json.dump({'waves': v2}, open('waves_v2.json', 'w'), indent=1)
v3 = copy.deepcopy(v2)
v3[2]['groups'].append({'type': 'miststalker', 'count': 1, 'gap': 1, 'delay': 18, 'path': 'both'})
v3[4]['groups'].append({'type': 'miststalker', 'count': 3, 'gap': 1.4, 'delay': 15, 'path': 'both'})
v3[5]['groups'].append({'type': 'miststalker', 'count': 3, 'gap': 1.4, 'delay': 15, 'path': 'both'})
json.dump({'waves': v3}, open('waves_v3.json', 'w'), indent=1)
for n, v in (('v2', v2), ('v3', v3)):
    print(n); [print(' ', i + 1, x['hp'], ', '.join(f"{g['count']} {g['type']}" for g in x['groups'])) for i, x in enumerate(v)]
