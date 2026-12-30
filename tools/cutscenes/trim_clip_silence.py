"""Record of how the S-586 clips and the S-587 caption table were made (Dec 30, 2026). Paths inside point at the session that ran it; set S, D and O before running again."""
import json,subprocess,os,numpy as np,shutil
S='/tmp/claude-0/s/826219089893/scratchpad'
D='/home/user/jimmaoscott-lang/rift-runners-studio/public/assets/audio/tts-cache/'
O='/home/user/rift-runners/studio-code/S-586/'
beats=json.load(open(S+'/beats.json'))
def env(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)/32768
    n=len(x)//800; return 20*np.log10(np.sqrt((x[:n*800].reshape(n,800)**2).mean(1)+1e-12))
def span(path):
    db=env(path); top=np.percentile(db,95); sp=np.where(db>top-25)[0]
    return len(db)*0.05, sp[0]*0.05, (sp[-1]+1)*0.05, db
todo=[]
for b in beats:
    dur,a,e,db=span(D+'Leda_'+b['id']+'.mp3')
    if a>1.0 or dur-e>1.0: todo.append((b['id'],dur,a,e))
print('clips with more than 1 s of silence at an end:',[(i,round(d,1),round(a,2),round(d-e,2)) for i,d,a,e in todo])
for i,dur,a,e in todo:
    ss=max(0,a-0.20); to=min(dur,e+0.35)
    out=O+'Leda_'+i+'.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','%.3f'%ss,'-to','%.3f'%to,'-i',D+'Leda_'+i+'.mp3','-c','copy','-map_metadata','-1','-write_xing','0',out],check=True)
    d2,a2,e2,_=span(out)
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,sample_rate,channels,bit_rate','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(i,'was %.1f s, now %.1f s; speech starts %.2f, ends %.2f before the end; %d bytes; %s'%(dur,d2,a2,d2-e2,os.path.getsize(out),pr))
