"""Can re-tuned rules on the one-check answer meet both gates? Each voice is judged with settings chosen on the other voices."""
import json,itertools,collections,contextlib,io,sys
with contextlib.redirect_stdout(io.StringIO()):
    from tally import by,lv,on
D=[(k,d) for k,d in by.items() if 'check' in d and 'full' in d and k[4] in(0,1)]
def feats(r):
    ph=r.get('ph') or []; s=[p['score'] or 0 for p in ph]
    slip=0
    for p in ph:
        b=(p.get('best') or [{}])[0]
        if b.get('p') and b['p']!=p['p']: slip=max(slip,(b.get('score') or 0)-(p['score'] or 0))
    return (r.get('acc') or 0, min(s) if s else 0, slip)
F={k:feats(d['full']) for k,d in D}
def verdict(k,d,cfg):
    """cfg: what a different pick does; whether today's rules still refuse; extra Sound check when a sound's first guess beats it by > slip or word score < acc"""
    pick,rules,slip,acc=cfg; r=d['full']
    if not r['only']: return pick
    v=r['rules'] if rules=='keep' else {'miss':'check'}.get(r['rules'],r['rules'])
    if v=='pass' and (F[k][2]>slip or F[k][0]<acc): v='check'
    return v
today=lambda d:lv(d['check'],'check')
def stat(rows,cfg):
    R=[(k,d) for k,d in rows if k[4]==1]; P=[(k,d) for k,d in rows if k[4]==0 and today(d)=='pass']; X=[(k,d) for k,d in rows if k[4]==0]
    v=lambda k,d: verdict(k,d,cfg) if cfg else today(d)
    c=collections.Counter(v(k,d) for k,d in R)
    return dict(right=len(R),refused=c['miss']+c['again'],taps=c['check'],left=len(P),caught=sum(v(k,d)!='pass' for k,d in P),wrong_pass=sum(v(k,d)=='pass' for k,d in X),wrong=len(X))
print('today      ',stat(D,None))
for name,cfg in {'as is (another pick = miss)':('miss','keep',999,0),'another pick = Sound check':('check','keep',999,0)}.items(): print(name,stat(D,cfg))
slips=(999,95,90,80,70,60,50,40,30,15,5); accs=(0,50,60,70,75,80,85,90,93,95)
FC={k:feats(d['check']) for k,d in D}
def ctl(k,d,cfg):
    v=today(d); return 'check' if v=='pass' and (FC[k][2]>cfg[0] or FC[k][0]<cfg[1]) else v
def stat2(rows,f):
    R=[f(k,d) for k,d in rows if k[4]==1]; P=[f(k,d) for k,d in rows if k[4]==0 and today(d)=='pass']
    return dict(right=len(R),refused=sum(v in('miss','again') for v in R),taps=R.count('check'),left=len(P),caught=sum(v!='pass' for v in P))
A=[('one check',lambda c:(lambda k,d:verdict(k,d,c)),[(p,r,x,y) for p in('miss','check') for r in('keep','soft') for x in slips for y in accs]),
   ('today, stricter',lambda c:(lambda k,d:ctl(k,d,c)),[(x,y) for x in slips for y in accs])]
voices=sorted({k[0] for k,_ in D})
for extra in (.02,.05,.10,.20):      # extra Sound checks allowed on right readings
    for name,mk,grid in A:
        tot=collections.Counter(); picks=[]
        for v in voices:
            tr=[x for x in D if x[0][0]!=v]; te=[x for x in D if x[0][0]==v]; T0=stat2(tr,lambda k,d:today(d)); best=None
            for cfg in grid:
                s=stat2(tr,mk(cfg))
                if s['refused']>T0['refused'] or s['taps']>T0['taps']+extra*s['right']: continue
                key=(s['caught'],-s['taps'])
                if best is None or key>best[0]: best=(key,cfg)
            if best: tot.update(stat2(te,mk(best[1]))); picks.append(best[1])
            else: picks.append(None); tot.update(stat2(te,lambda k,d:today(d)))
        print(f'extra taps up to {extra:.0%} | {name:16}',dict(tot),picks)
