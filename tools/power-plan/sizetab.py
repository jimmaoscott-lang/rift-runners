import json, sys, statistics as st
F = sys.argv[1] if len(sys.argv) > 1 else 'size_base.jsonl'
R = [json.loads(l) for l in open(F) if l.startswith('{')]
streams = []; [streams.append(r['crType']) for r in R if r['crType'] not in streams]
towers = []; [towers.append(k.split('.')[0]) for k in R[0]['out'] if k.split('.')[0] not in towers]
tab = {}
for t in towers:
    for s in streams:
        v = [max(r['out'][k]['perC'] for k in r['out'] if k.split('.')[0] == t) for r in R if r['crType'] == s]
        tab[(t, s)] = st.mean(v)
print('tower      ' + ' '.join(f'{s[:9]:>9}' for s in streams))
for t in towers: print(f'{t:10} ' + ' '.join(f'{tab[(t,s)]:9.2f}' for s in streams))
json.dump({f'{t}|{s}': v for (t, s), v in tab.items()}, open(F.replace('.jsonl', '_tab.json'), 'w'))
