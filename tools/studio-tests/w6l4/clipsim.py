# W6-L4 stage 6 (Dec 21). Usage: python3 -I clipsim.py [STUDIO] [KEY ...]  (keys = Mr. Scott's listening list)
# Compare each flagged clip with the real word beside it: log-spectrum DTW distance (lower = more alike),
# plus a baseline of the same measure for every other real word / choice pair in Storm Gantry.
import json, subprocess, numpy as np, sys
ST=sys.argv[1] if len(sys.argv)>1 else '/home/user/rift-runners-studio'
S=ST+'/public/assets/audio/words2/'
m=json.load(open(S+'manifest.json'))['en']
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',S+'sprite.mp3','-f','s16le','-ac','1','-ar','24000','-'],capture_output=True).stdout,dtype=np.int16).astype(np.float32)/32768
def clip(k): st,du=m[k][:2]; return pcm[int(st*24000):int((st+du)*24000)]
def feat(x):
  n=480;h=240;w=np.hanning(n); fr=[np.abs(np.fft.rfft(x[i:i+n]*w)) for i in range(0,len(x)-n,h)]
  F=np.log(np.array(fr)+1e-4); F=F[:, :160]  # up to 8 kHz
  # 24 band average
  B=np.stack([F[:,i*160//24:(i+1)*160//24].mean(1) for i in range(24)],1); e=B.max(1); B=B[e>e.max()-6]
  return (B-B.mean(0))
def dtw(a,b):
  D=np.full((len(a)+1,len(b)+1),np.inf);D[0,0]=0
  C=np.sqrt(((a[:,None,:]-b[None,:,:])**2).sum(2))
  for i in range(1,len(a)+1):
    for j in range(1,len(b)+1): D[i,j]=C[i-1,j-1]+min(D[i-1,j],D[i,j-1],D[i-1,j-1])
  return D[-1,-1]/(len(a)+len(b))
import os
html=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','word-sound-check.html')).read()
import re
seg=html[html.index('["w6-l4"'):]
rows=re.findall(r'\["([a-z]+)", \["([a-z]+)", "([a-z]+)"\], "(real|rune)"\]', seg)
res=[]
for w,c1,c2,kind in rows:
  if w not in m: continue
  for c in (c1,c2):
    if c in m: res.append((dtw(feat(clip(w)),feat(clip(c))),w,c))
res.sort()
flag=set(sys.argv[2:]) or {'volpano','anergy','prasident','hosfital','vaolin','volcano','cruntifesp'}
print(len(res),'pairs; median',round(float(np.median([r[0] for r in res])),2))
for i,(d,w,c) in enumerate(res):
  if i<15 or w in flag or c in flag: print(i+1, round(d,2), w, c, '<== his list' if (w in flag or c in flag) else '')
