"""The 24 new words (six voices) and the passages (four voices) in more natural offline voices (piper, en-us-libritts-high; see ../README.md).
Run from a scratch folder that has voice/*.onnx. Writes replies-natural-words.jsonl and replies-natural-passages.jsonl."""
import json,os,subprocess,sys,time,urllib.parse,wave
from concurrent.futures import ThreadPoolExecutor
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'));sys.path[:0]=[R+'/tools/studio-tests',R+'/tools/battle-orders']
import w8l4_list as W, w8l4_orders as O
from piper import PiperVoice, SynthesisConfig
import glob
v=PiperVoice.load(glob.glob('voice/*.onnx')[0]); SP=[12,87,203,415,640,300]
_,real,_=W.rows(); os.makedirs('c',exist_ok=True); rows=[]
for e in real:
  for s in SP: rows.append(dict(target=e['w'],said=e['w'],ok=1,rule='right',voice=f'lib{s}',pattern=e['pattern'],kind='word',text=e['w'].capitalize()+'.'))
for n,(_,sents,_) in enumerate(O.PASSAGES,1):
  for i,t in enumerate(sents):
    for s in SP[:4]: rows.append(dict(passage='w8h%02d'%n,s=i,target=t,said=t,ok=1,voice=f'lib{s}',text=t))
for k,r in enumerate(rows):
  raw=f'c/{k}.raw.wav'
  with wave.open(raw,'wb') as f: v.synthesize_wav(r['text'],f,syn_config=SynthesisConfig(speaker_id=int(r['voice'][3:]),length_scale=1.15))
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','adelay=250,apad=pad_dur=0.35','-ar','16000','-ac','1','-c:a','pcm_s16le',f'c/{k}.wav'],check=True)
def send(k):
  r=rows[k]; route='passage' if 'passage' in r else 'check'
  for a in range(5):
    q=subprocess.run(['curl','-sS','-m','40','-X','POST','-H','Origin: https://jimmaoscott-lang.github.io','-H','Content-Type: audio/wav','--data-binary',f'@c/{k}.wav',f'https://rift-runners-speech.jimmaoscott.workers.dev/{route}?ref='+urllib.parse.quote(r['target'])],capture_output=True,text=True)
    try:
      j=json.loads(q.stdout)
      if j.get('status') or j.get('words'): return j
    except Exception: pass
    time.sleep(1+a)
  return {}
with ThreadPoolExecutor(8) as ex: js=list(ex.map(send,range(len(rows))))
for name,f in (('replies-natural-words.jsonl',lambda r:'passage' not in r),('replies-natural-passages.jsonl',lambda r:'passage' in r)):
  open(name,'w').write(''.join(json.dumps({**{k:x for k,x in r.items() if k!='text'},'json':j},ensure_ascii=False)+'\n' for r,j in zip(rows,js) if f(r)))
print(len(rows),sum(not j for j in js),'no answer')
