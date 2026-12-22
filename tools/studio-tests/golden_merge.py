"""Joins golden_plans.ts parts saved with DIFFS, in the order given. Usage: python3 -I golden_merge.py OUT.json PART.json ..."""
import json, sys
rows = [r for p in sys.argv[2:] for r in json.load(open(p))]
keys = [(r['levelId'], r['diff'], r['name']) for r in rows]
assert len(keys) == len(set(keys)), 'a plan appears twice'
open(sys.argv[1], 'w').write(json.dumps(rows, separators=(',', ':'), ensure_ascii=False)); print(len(rows), 'plans')
