import json,collections
T={'easy':(95,80),'normal':(65,50),'hard':(50,36),'expert':(27,21)}
cur={'w1-l1':(1,1,1,1),'w1-l2':(1,.8,.7,1),'w1-l3':(.4,)*4,'w1-l4':(.4,.4,.44,.4),'w1-l5':(.4,.4,.45,.4),
 'w2-l1':(.25,)*4,'w2-l2':(.25,)*4,'w2-l3':(.25,)*4,'w2-l4':(.25,)*4,'w2-l5':(.15,.25,.25,.25),'w3-l1':(.58,.54,.49,.43),'w3-l2':(.58,.54,.49,.43)}
D=['easy','normal','hard','expert']
rows=[json.loads(l) for f in ['refA.jsonl','refB.jsonl'] for l in open(f) if l.startswith('{')]
g=collections.defaultdict(lambda: collections.defaultdict(dict))
for r in rows: g[(r['levelId'],r['diff'])][r['bal']][r['seed']]=r
res={}
for L in cur:
  for d in D:
    w,n=int(L[1]),int(L[-1]); i=5*(w-1)+n-1; top,bot=T[d]; t=top-(top-bot)*i/39
    need=100 if d in('easy','normal') else 90
    cands=[]
    for b,s in g[(L,d)].items():
      if len(s)<2: continue
      if all(x['win']>=need for x in s.values()):
        a=sum(x['any'] for x in s.values())/2; an=sum(x['anchor'] for x in s.values())/2
        cands.append((abs(a-t),b,a,an,min(x['win'] for x in s.values())))
    if not cands: print(L,d,'NO CANDIDATE', {b:[(x['win'],x['any']) for x in s.values()] for b,s in sorted(g[(L,d)].items())}); continue
    c=min(cands,key=lambda c:(c[0],c[1]))
    res.setdefault(L,{})[d]=c[1]
    print(f"{L} {d:7} {cur[L][D.index(d)]:<5}-> {c[1]:<5} minwin {c[4]:3} anchor {c[3]:5.1f} any {c[2]:5.1f} target {t:4.1f}")
json.dump(res,open('choice.json','w'))
