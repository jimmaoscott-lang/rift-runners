# Summarize a node --cpu-prof file made from a bundle.sh bundle: self time by function,
# then the hottest lines with their text.
# Usage: python3 -I prof_summary.py FILE.cpuprofile BUNDLE.mjs [TOP]
import json, sys, collections
p = json.load(open(sys.argv[1])); src = open(sys.argv[2]).read().split('\n')
top = int(sys.argv[3]) if len(sys.argv) > 3 else 30
nodes = {n['id']: n for n in p['nodes']}
dts = p['timeDeltas']; total = sum(dts)
selfus = collections.Counter()
for nid, dt in zip(p['samples'], dts): selfus[nid] += dt
byfn = collections.Counter()
for nid, us in selfus.items():
    cf = nodes[nid]['callFrame']
    byfn[(cf['functionName'] or '(anon)', cf['lineNumber'] + 1)] += us
print(f'total {total/1e6:.2f}s')
for (fn, ln), us in byfn.most_common(top):
    print(f'{us/total*100:5.1f}%  {us/1e6:6.2f}s  {fn}  :{ln}')
ticks = collections.Counter(); tt = 0
for n in p['nodes']:
    for t in n.get('positionTicks', []):
        tt += t['ticks']
        if n['callFrame']['url'].endswith('.mjs'): ticks[t['line']] += t['ticks']
print('--- hottest lines (share of all samples)')
for ln, c in ticks.most_common(top):
    print(f'{c/tt*100:5.1f}%  {ln}: {src[ln-1].strip()[:110]}')
