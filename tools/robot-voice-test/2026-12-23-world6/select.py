import json,random
R='/home/user/rift-runners/tools/robot-voice-test/2026-12-23/sel.json'
old={(s['world'],s['w']) for s in json.load(open(R))}
d=json.load(open('words.json')); random.seed(1223)
by={}
for e in d:
    if e['world']=='w6' and e['kind']=='real' and e['pattern']!='y_i' and ('w6',e['w']) not in old: by.setdefault(e['pattern'],{}).setdefault(e['w'],e)
sel=[]
for p,ws in by.items():
    ks=sorted(ws); random.shuffle(ks)
    n=4; m=7
    for i,k in enumerate(ks[:n+m]):
        e=ws[k]; sel.append(dict(level=e['level'],world='w6',w=k,kind='real',pattern=p,vowelSound=e.get('vowelSound'),ref=(e.get('azureRef') or k).lower(),noSpeak=bool(e.get('noSpeak')),options=e['options'][:2] if i<n else []))
json.dump(sel,open('sel.json','w'),indent=0); print(len(sel),sum(5*(1+len(s['options'])) for s in sel))
