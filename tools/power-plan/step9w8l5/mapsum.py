# mapsum.py FILE: one line a sketch from runc.sh output (JSON lines), best first, with the targets it misses.
import json, sys
R = [json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]
def miss(r):
    m = []
    if not .9 <= r['score'] <= 1.1: m.append('score')
    if r['star']['best'] >= .60: m.append('star')
    if r['straight'][0] > .34: m.append('straight')
    return m
for r in sorted(R, key=lambda r: (len(miss(r)), -r['score']))[:int(sys.argv[2]) if len(sys.argv) > 2 else 99]:
    print(r['name'], 'score', r['score'], 'med', r['med']['best'], 'star', r['star']['best'], r['starBest'][:2], 'roads', r['roads'], 'trunk', r['trunk'], 'spots', r['spots'], 'zones', r['zones'], 'MISS', miss(r))
