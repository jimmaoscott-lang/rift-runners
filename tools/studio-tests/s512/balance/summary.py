# summary.py : tables from out/*.jsonl
import json,collections
O='/home/claude/tests/w5rune/out/'
def load(f): return [json.loads(l) for l in open(O+f) if l.startswith('{')]
print("== Robot search (Lab main settings, speak): mean over Lab seeds of winAll% / random-plan win% / best plan win% , best Anchor% ; random plans' reading income")
g=collections.defaultdict(list)
for r in load('bot_all.jsonl'): g[(r['levelId'],r['diff'],r['tag'])].append(r)
m=lambda xs:sum(xs)/len(xs)
for k in sorted(g):
    rs=g[k]; print(k[0],f"{k[1]:6}",f"{k[2]:6}",'labseeds',len(rs),'winAll',round(100*m([r['winAll'] for r in rs]),1),'rnd',round(100*m([r['winRnd'] for r in rs]),1),'bestWin',round(100*m([r['bestWin'] for r in rs])),'bestAnchor%',round(100*m([r['bestAnchorPct'] for r in rs])),'rndReadInc',round(m([r['rndReadInc'] for r in rs])), 'bySeed',[round(100*r['winAll']) for r in sorted(rs,key=lambda r:r['labSeed'])])
def table(rows,title,tags):
    print("\n== "+title)
    d={}
    for r in rows: d[(r['levelId'],r['diff'],r['mode'],r['n'],r['label'][:6],r['tag'])]=d.get((r['levelId'],r['diff'],r['mode'],r['n'],r['label'][:6],r['tag']),[])+[r]
    keys=sorted({k[:-1] for k in d})
    for k in keys:
        s=f"{k[0]} {k[1]:6} {k[2]:5} n={k[3]:2} {k[4]}"
        for t in tags:
            rs=d.get(k+(t,))
            if not rs: s+=f" | {t}: -"; continue
            N=sum(r['n'] for r in rs); s+=f" | {t}: {sum(r['wins'] for r in rs)}/{N} A{m([r['anchor'] for r in rs]):.1f} read{round(m([r['read']+r['locks'] for r in rs]))} tot{round(m([r['total'] for r in rs]))} w{m([r['wavesRun'] for r in rs]):.2f}"
        print(s)
sm=load('smart.jsonl')
for r in sm:
    if r['tag']=='after': r['tag']='after1'
table(sm+load('smart2.jsonl'),"Smart plan A (wins/n, mean Anchor of 20, reading+lock crystals, total income, waves run)",['before','after1','after2'])
rb=load('robot.jsonl')
table([r for r in rb if r['label'].startswith('robotB')],"Robot's best BEFORE plans (Lab seeds 101+202 pooled) replayed, 64 word rolls each",['before','after2'])
ra=[r for r in rb if r['label'].startswith('robotA')]
for r in ra: r['label']='robotB'; r['tag']='after2own'
table([r for r in rb if r['label'].startswith('robotB')],"Robot best plans: BEFORE plans on before / on after2 / robot's own after2 plans on after2",['before','after2','after2own'])
print("\n== Health sweep on after2, smart plan A, 64 rolls")
for r in load('sweep_after.jsonl'): print(r['levelId'],f"{r['diff']:6}",f"{r['mode']:5}",'h',r['h'],f"wins {r['wins']}/64 A{r['anchor']}")
