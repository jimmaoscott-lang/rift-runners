"""The clips: every reading in the three Shifting Sands gen.py files. python3 gen.py 12 87 203 415 640, in a folder that holds voices/ (see ../README.md)."""
import json,os,re,subprocess,sys,wave,warnings
warnings.simplefilter('ignore')
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
P=[]
for d in ('w7l4','w7l4-first-part','w7l4-r-vowel'):
    src=open(V+d+'/gen.py').read(); body=src[src.index('\nP = ['):]; body=body[:body.index('\n]')+2]
    ns={}; exec(body,ns)
    for t in ns['P']: P.append((d,)+tuple(t[:4]))
seen=set(); Q=[]
for p in P:
    if p[1:4] in seen: continue
    seen.add(p[1:4]); Q.append(p)
if '--list' in sys.argv: print(len(P),len(Q)); sys.exit()
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load('voices/en-us-libritts-high.onnx'); os.makedirs('clips',exist_ok=True)
for spk in map(int,sys.argv[1:]):
    man=[]
    for i,(d,tgt,said,ph,ok) in enumerate(Q):
        out=f'clips/{spk}_{i}.wav'; raw=f'clips/raw{spk}.wav'
        with wave.open(raw,'wb') as wf: v.synthesize_wav(f'[[ {ph} ]]',wf,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.15))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','adelay=250,apad=pad_dur=0.35','-ar','16000','-ac','1','-c:a','pcm_s16le',out],check=True)
        man.append(dict(set=d,target=tgt,said=said,ok=ok,phon=ph,voice=spk,file=out))
    json.dump(man,open(f'man{spk}.json','w'),ensure_ascii=False)
