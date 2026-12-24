"""ask.py OUT MODES VOICES [SETS]   modes: check, full (target + every rule look-alike), short (V and R only). Resumes: skips answers already saved."""
import json,sys,subprocess,time,os,re
from concurrent.futures import ThreadPoolExecutor
from lookalikes import make
out,modes,voices=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(','); sets=sys.argv[4].split(',') if len(sys.argv)>4 else None
W={w['w']:w for w in json.load(open('levels.json'))['w7-l4']}
done=set()
if os.path.exists(out): done={(r['file'],r['mode']) for r in map(json.loads,open(out)) if r['http']=='200'}
jobs=[]
for v in voices:
    for m in json.load(open(f'man{v}.json')):
        if sets and m['set'] not in sets: continue
        w=W[m['target']]; t=[x.lower() for x in w['tiles']]
        for mode in modes:
            ref=m['target'] if mode=='check' else ' '.join([m['target']]+make(m['target'],t,w['options'],'VRFDT' if mode=='full' else 'VR'))
            if (m['file'],mode) not in done: jobs.append({**m,'mode':mode,'ref':ref})
print(len(jobs),'calls, $%.2f'%(len(jobs)*2/3600),flush=True)
if '--dry' in sys.argv: sys.exit()
U='https://rift-runners-speech.jimmaoscott.workers.dev/'
def go(j):
    for a in range(5):
        p=subprocess.run(['curl','-sS','-m','30','-X','POST','-H','Origin: https://jimmaoscott-lang.github.io','-H','Content-Type: audio/wav','--data-binary','@'+j['file'],'-w','\n%{http_code}',U+('check' if j['mode']=='check' else 'passage')+'?ref='+j['ref'].replace(' ','%20')],capture_output=True,text=True)
        body,_,code=p.stdout.rpartition('\n')
        if code=='200': break
        time.sleep(3*(a+1))
    try: js=json.loads(body)
    except Exception: js=None
    return {**j,'http':code,'tries':a+1,'json':js}
t=time.time(); bad=0
with open(out,'a') as f, ThreadPoolExecutor(8) as ex:
    for r in ex.map(go,jobs): f.write(json.dumps(r,ensure_ascii=False)+'\n'); f.flush(); bad+=r['http']!='200'
print('done',round(time.time()-t),'s, bad',bad)
