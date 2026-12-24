"""The chat's kind of list on the same clips: the word plus every wrong reading the test itself says for it (it knows the answers)."""
import json,subprocess
from concurrent.futures import ThreadPoolExecutor
src=open('ask.py').read(); U='https://rift-runners-speech.jimmaoscott.workers.dev/passage?ref='
import sys
V=sys.argv[1].split(',')
M=[m for v in V for m in json.load(open(f'man{v}.json'))]
rv={m['target'] for m in M if m['set']=='w7l4-r-vowel'}
foils={}
for m in M:
    if m['ok']==0 and m['set']=='w7l4-r-vowel': foils.setdefault(m['target'],[]); foils[m['target']]+= [] if m['said'] in foils[m['target']] else [m['said']]
jobs=[{**m,'mode':'oracle','ref':' '.join([m['target']]+foils[m['target']])} for m in M if m['target'] in foils and (m['ok']==1 or m['said'] in foils[m['target']])]
print(len(jobs),'calls')
def go(j):
    for a in range(4):
        p=subprocess.run(['curl','-sS','-m','20','-X','POST','-H','Origin: https://jimmaoscott-lang.github.io','-H','Content-Type: audio/wav','--data-binary','@'+j['file'],'-w','\n%{http_code}',U+j['ref'].replace(' ','%20')],capture_output=True,text=True)
        b,_,c=p.stdout.rpartition('\n')
        if c=='200': break
    try: js=json.loads(b)
    except Exception: js=None
    return {**j,'http':c,'json':js}
with ThreadPoolExecutor(6) as ex: R=list(ex.map(go,jobs))
open('oracle_'+V[0]+'.jsonl','w').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in R)+'\n')
g=[0,0];b=[0,0]
for r in R:
    k=[w['w'].lower() for w in r['json'].get('words',[]) if w['error']!='Omission']; picked=k==[r['target']]
    if r['ok']: g[0]+=1; g[1]+=not picked
    else: b[0]+=1; b[1]+=not picked
print('right refused',g[1],'of',g[0],'| wrong caught',b[1],'of',b[0])
