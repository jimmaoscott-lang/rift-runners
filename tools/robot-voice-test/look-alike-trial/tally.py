import json,sys,collections
from lookalikes import make
W={w['w']:w for w in json.load(open('levels.json'))['w7-l4']}
rows=[r for r in json.load(open('scored.json')) if not r.get('error')]
voices=set(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 else None
by=collections.defaultdict(dict)
for r in rows:
    if voices and r['voice'] not in voices: continue
    by[(r['voice'],r['set'],r['target'],r['said'],r['ok'])][r['mode']]=r
def lv(r,mode):   # the list check's verdict: another word picked, or none = miss; else today's rules on the target
    return r['v'] if mode=='check' else (r['rules'] if r['only'] else 'miss')
modes=[m for m in('check','short','full') if any(m in d for d in by.values())]
full=[ (k,d) for k,d in by.items() if all(m in d for m in modes)]
R=[x for x in full if x[0][4]==1]; X=[x for x in full if x[0][4]==0]
print(len(R),'right,',len(X),'wrong')
for m in modes:
    c=collections.Counter(lv(d[m],m) for k,d in R); w=collections.Counter(lv(d[m],m) for k,d in X)
    print(f'{m:6} right: {dict(c)} | wrong: {dict(w)}')
P=[(k,d) for k,d in X if lv(d['check'],'check')=='pass']
print('wrong readings that pass today:',len(P))
on=lambda k:k[3] in make(k[2],[t.lower() for t in W[k[2]]['tiles']],W[k[2]]['options'])
for m in modes[1:]:
    g=[(k,d) for k,d in P if lv(d[m],m)!='pass']
    print(f'{m}: catches {len(g)} of {len(P)} (on the list {sum(on(k) for k,d in g)}/{sum(on(k) for k,d in P)}); by picking another word {sum(not d[m]["only"] for k,d in g)}; new passes (caught today, pass now)',sum(lv(d["check"],"check")!="pass" and lv(d[m],m)=="pass" for k,d in X))
    print('   right: picked another word',sum(not d[m]['only'] for k,d in R),'| rules on new sounds refuse',sum(d[m]['only'] and d[m]['rules'] not in('pass','check') for k,d in R),'| new refusals',[(k[2],k[0],d[m]['picks'],(d[m].get('note') or '')[:90]) for k,d in R if lv(d[m],m) in('miss','again') and lv(d['check'],'check') in('pass','check')][:40])
print('right refused today:',[(k[2],k[0]) for k,d in R if lv(d['check'],'check') in('miss','again')])
