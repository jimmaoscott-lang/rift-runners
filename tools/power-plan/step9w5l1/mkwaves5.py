# mkwaves5.py (Dec 15, stage 2): rule 3 tries for the Tesla, from waves_draft.json. Writes waves_s2<name>.json.
# a: smaller Ash Imp flocks (4,5,6,7,8,10). b: Ash Imps spaced 0.9 s apart (was 0.5). c: each Imp flock of 6+ comes as
# two halves, the second after the Gulls. d: a and b. e: a, and Gulls spaced 0.8. Easy list: half of the new flocks.
import json, copy, sys
D = json.load(open('waves_draft.json'))
def imps(w): return [g for g in w['groups'] if g['type'] == 'ashimp']
def var(name, counts=None, gap=None, split=False, gullgap=None, gulls=None):
    X = copy.deepcopy(D)
    for key in ('waves', 'wavesEasy'):
        for i, w in enumerate(X[key]):
            for g in w['groups']:
                if g['type'] == 'ashimp':
                    if counts and i >= 1: g['count'] = counts[i - 1] if key == 'waves' else max(2, (counts[i - 1] + 1) // 2)
                    if gap: g['gap'] = gap
                if g['type'] == 'gullswarm':
                    if gullgap: g['gap'] = gullgap
                    if gulls and i >= 1: g['count'] = gulls[i - 1] if key == 'waves' else max(3, (gulls[i - 1] + 1) // 2)
            if split and key == 'waves':
                out = []
                for g in w['groups']:
                    if g['type'] == 'ashimp' and g['count'] >= 6:
                        h = g['count'] // 2; g2 = dict(g); g['count'] = g['count'] - h; g2['count'] = h
                        g2['delay'] = max(x.get('delay', 0) for x in w['groups']) + 4.0
                        out.append(g); tail = g2
                    else: out.append(g)
                if len(out) == len(w['groups']) and any(g['type'] == 'ashimp' and g['count'] >= 3 for g in out) and 'tail' in dir(): pass
                w['groups'] = out + ([tail] if any(g is not None and g['type'] == 'ashimp' for g in out) and 'tail' in locals() and tail.get('_w', i) == i else [])
                if 'tail' in locals(): tail['_w'] = -1
    for key in ('waves', 'wavesEasy'):
        for w in X[key]:
            for g in w['groups']: g.pop('_w', None)
    json.dump(X, open(f'waves_s2{name}.json', 'w'), indent=1)
var('a', counts=[4, 5, 6, 7, 8, 10])
var('b', gap=0.9)
var('d', counts=[4, 5, 6, 7, 8, 10], gap=0.9)
var('e', counts=[4, 5, 6, 7, 8, 10], gullgap=0.8)
var('f', counts=[4, 5, 6, 7, 8, 10], gulls=[6, 4, 6, 6, 8, 8])
var('g', counts=[3, 4, 5, 6, 7, 8], gulls=[6, 4, 6, 6, 8, 8])
