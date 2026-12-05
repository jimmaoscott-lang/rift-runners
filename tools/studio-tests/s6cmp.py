import re,sys
def load(p):
    d={}
    for l in open(p):
        f=[x.strip() for x in l.split('|')]
        if len(f)<9: continue
        k=(f[0],f[1]); g=lambda n:[x for x in f if x.startswith(n)][0]
        any_=int(g('any ').split()[1]); b=g('best ').split()[1].split('/'); gd=g('good ').split()[1].split('/')
        d[k]=dict(tgt=int(f[2][3:]),any=any_,bw=int(b[0]),ba=int(b[1]),gw=int(gd[0]),ga=int(gd[1]),left=int(g('left ').split()[1]),nrb=g('nrb ').split()[1],t=int(f[-1].rstrip('s')))
    return d
R='/home/claude/rift-runners/docs/balance-sweeps/step5-raw/'
o1,o2=load(R+'studio_v27_101.txt'),load(R+'studio_v27_202.txt')
n1,n2=load('/home/claude/tests/s6out/sp08_101.txt'),load('/home/claude/tests/s6out/sp08_202.txt')
gapo=[];gapn=[];mv=[];rows=[]
for k in o1:
    gapo.append(abs(o1[k]['any']-o2[k]['any'])); gapn.append(abs(n1[k]['any']-n2[k]['any']))
    ao=(o1[k]['any']+o2[k]['any'])/2; an=(n1[k]['any']+n2[k]['any'])/2; mv.append(an-ao)
    rows.append(f"| {k[0].upper()} {k[1]} | {o1[k]['tgt']} | {o1[k]['any']} / {o2[k]['any']} | {n1[k]['any']} / {n2[k]['any']} | {an-ao:+.1f} | {o1[k]['bw']}/{o1[k]['ba']} | {n1[k]['bw']}/{n1[k]['ba']} | {o1[k]['gw']}/{o1[k]['ga']} | {n1[k]['gw']}/{n1[k]['ga']} | {o1[k]['nrb']} | {n1[k]['nrb']} |")
print('\n'.join(rows))
import statistics as s
print('seed gap old avg %.2f max %d; new avg %.2f max %d'%(s.mean(gapo),max(gapo),s.mean(gapn),max(gapn)))
print('move avg %+.2f  abs avg %.2f  min %+.1f max %+.1f'%(s.mean(mv),s.mean(map(abs,mv)),min(mv),max(mv)))
ba_o=s.mean([o1[k]['ba'] for k in o1]+[o2[k]['ba'] for k in o2]); ba_n=s.mean([n1[k]['ba'] for k in n1]+[n2[k]['ba'] for k in n2])
print('best anchor avg old %.1f new %.1f'%(ba_o,ba_n))
lose_o=sum(1 for k in o1 if o1[k]['bw']<100 or o2[k]['bw']<100); lose_n=sum(1 for k in n1 if n1[k]['bw']<100 or n2[k]['bw']<100)
print('cells best loses a roll old %d new %d'%(lose_o,lose_n))
ga_o=[abs(o1[k]['ga']-o2[k]['ga']) for k in o1]; ga_n=[abs(n1[k]['ga']-n2[k]['ga']) for k in n1]
print('good anchor seed gap old %.1f new %.1f'%(s.mean(ga_o),s.mean(ga_n)))
print('time old %d new %d'%(sum(v['t'] for v in o1.values()),sum(v['t'] for v in n1.values())))
big=sorted(zip(mv,o1.keys()),key=lambda x:-abs(x[0]))[:8]; print('biggest moves',[(k[0]+' '+k[1],round(m,1)) for m,k in big])
