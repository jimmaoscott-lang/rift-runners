# strip.py IN OUT: drop the specialties this level locks from a plan (the Lab never buys them anyway; planopt.mts refuses a plan that lists one).
import json, sys
LOCK = {'arclance': 'a', 'gammaray': 'a', 'ion': 'a', 'phasesniper': 'a'}
p = json.load(open(sys.argv[1]))
for t in p: t['upgrades'] = [u for u in t.get('upgrades', []) if not (u.get('spec') and LOCK.get(t['type']) == u['spec'])]
json.dump(p, open(sys.argv[2], 'w'))
