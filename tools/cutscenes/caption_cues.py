"""Record of how the S-586 clips and the S-587 caption table were made (Dec 30, 2026). Paths inside point at the session that ran it; set S, D and O before running again."""
import json,subprocess,os,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/826219089893/scratchpad'
D='/home/user/jimmaoscott-lang/rift-runners-studio/public/assets/audio/tts-cache/'
O='/home/user/rift-runners/studio-code/S-586/'
beats=json.load(open(S+'/beats.json'))
def env(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)/32768
    n=len(x)//400; return 20*np.log10(np.sqrt((x[:n*400].reshape(n,400)**2).mean(1)+1e-12)), len(x)/16000
F=0.025
norm=lambda s: re.sub(r'[^a-z0-9 ]','',s.lower())
def an(b):
    p=O+'Leda_'+b['id']+'.mp3'
    if not os.path.exists(p): p=D+'Leda_'+b['id']+'.mp3'
    db,dur=env(p); top=np.percentile(db,95); loud=db>top-25
    sp=np.where(loud)[0]; s0=sp[0]*F; s1=(sp[-1]+1)*F
    pauses=[]; i=sp[0]
    while i<sp[-1]:
        if not loud[i]:
            j=i
            while not loud[j]: j+=1
            if (j-i)*F>=0.22: pauses.append((i*F,j*F))
            i=j
        else: i+=1
    c=b['captions']
    if len(c)!=2: return dict(id=b['id'],dur=dur,n=len(c))
    vt=norm(b['voiceText']); c0=norm(c[0])
    exact = vt.startswith(c0[:40]) and c0[-25:] in vt
    frac = (vt.index(c0[-25:])+25)/len(vt) if exact else len(c[0])/(len(c[0])+len(c[1]))
    est=s0+(s1-s0)*frac
    # sentence ends inside caption 1 of the voice text tell which long pause to expect
    cand=sorted(pauses,key=lambda q:abs((q[0]+q[1])/2-est))
    best=cand[0] if cand and abs((cand[0][0]+cand[0][1])/2-est)<2.5 else None
    amb = len(cand)>1 and best is not None and abs((cand[1][0]+cand[1][1])/2-est)<1.2 and (cand[1][1]-cand[1][0])>=0.3
    cue=max(0.5,best[1]-0.08) if best else est
    return dict(id=b['id'],dur=dur,n=2,cue=round(cue,2),est=est,off=(abs((best[0]+best[1])/2-est) if best else None),plen=(best[1]-best[0] if best else 0),amb=amb,exact=exact,lv=b['lv'],k=b['k'])
with ThreadPoolExecutor(8) as ex: res=list(ex.map(an,beats))
json.dump(res,open(S+'/cues.json','w'),default=lambda o: bool(o) if isinstance(o,np.bool_) else float(o))
two=[r for r in res if r['n']==2]
print('scenes',len(res),'with two captions',len(two),'other',[ (r['id'],r['n']) for r in res if r['n']!=2][:12])
print('no pause found',[r['id'] for r in two if r['off'] is None])
offs=[r['off'] for r in two if r['off'] is not None]
print('estimate vs pause: median %.2f, >1s %d, >1.5s %d'%(np.median(offs),sum(o>1 for o in offs),sum(o>1.5 for o in offs)))
print('ambiguous',len([r for r in two if r['amb']]),'not exact text',len([r for r in two if not r['exact']]))
for r in two:
    if r['amb'] or (r['off'] or 0)>1.2: print('  check %-20s cue %.2f est %.2f off %s pause %.2f amb %s exact %s'%(r['id'],r['cue'],r['est'],r['off'] and round(r['off'],2),r['plen'],r['amb'],r['exact']))
old=[r['dur']/2-r['cue'] for r in two]
print('today the switch is off by: median %.1f s, more than 1 s in %d, more than 2 s in %d, more than 3 s in %d of %d'%(np.median(np.abs(old)),sum(abs(o)>1 for o in old),sum(abs(o)>2 for o in old),sum(abs(o)>3 for o in old),len(old)))

# second method: the k-th of the (n-1) longest pauses, k = sentences in caption 1
def pauses_of(b):
    p=O+'Leda_'+b['id']+'.mp3'
    if not os.path.exists(p): p=D+'Leda_'+b['id']+'.mp3'
    db,dur=env(p); top=np.percentile(db,95); loud=db>top-25; sp=np.where(loud)[0]; out=[]; i=sp[0]
    while i<sp[-1]:
        if not loud[i]:
            j=i
            while not loud[j]: j+=1
            if (j-i)*F>=0.15: out.append((i*F,j*F))
            i=j
        else: i+=1
    return out
sent=lambda t: [x for x in re.split(r'(?<=[.!?])\s+',t.strip()) if x]
byid={r['id']:r for r in res}
agree=0; dis=[]
for b in beats:
    r=byid[b['id']]
    if r['n']!=2: continue
    if not r['exact']: r['conf']='rough'; continue
    n=len(sent(b['voiceText'])); k=len(sent(b['captions'][0]))
    ps=sorted(sorted(pauses_of(b),key=lambda q:-(q[1]-q[0]))[:n-1])
    if len(ps)<n-1 or k>len(ps): r['conf']='one'; dis.append((b['id'],'few pauses')); continue
    cue2=round(max(0.5,ps[k-1][1]-0.08),2)
    if abs(cue2-r['cue'])<0.15: agree+=1; r['conf']='both'
    else: r['conf']='one'; r['cue2']=cue2; dis.append((b['id'],r['cue'],cue2,round(r['est'],2),n,k))
print('exact-text scenes where both methods agree:',agree,'disagree:',len(dis))
for d in dis: print('  ',d)
json.dump(res,open(S+'/cues.json','w'),default=lambda o: bool(o) if isinstance(o,np.bool_) else float(o))
