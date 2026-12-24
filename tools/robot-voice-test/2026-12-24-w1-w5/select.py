import json,re,collections,random
d=json.load(open('words.json'))
old={(s['world'],s['w']) for s in json.load(open('/home/user/rift-runners/tools/robot-voice-test/2026-12-23/sel.json'))}
random.seed(1224)
sel=[];seen=set()
def add(e):
    k=(e['world'],e['w'])
    if k in old or k in seen: return
    opts=[o for o in e.get('options',[]) if o not in (e.get('sayAlso') or [])][:2]
    if len(opts)<2: return
    seen.add(k)
    sel.append(dict(level=e['level'],world=e['world'],w=e['w'],kind=e['kind'],pattern=e.get('pattern') or e['defPattern'],vowelSound=e.get('vowelSound'),ref=(e.get('azureRef') or e['w']).lower(),noSpeak=bool(e.get('noSpeak')),options=opts))
for e in d:
    if e['world']=='w1': add(e)
w5=[e for e in d if e['world']=='w5']
for e in w5:
    if re.match(r'(ch|sh|j)',e['w']) or re.search(r'(ch|sh)$',e['w']): add(e)
by=collections.defaultdict(list)
for e in w5: by[(e.get('pattern') or e['defPattern'],e['kind'])].append(e)
for k,es in sorted(by.items()):
    random.shuffle(es)
    n=0
    for e in es:
        if n>=(6 if k[1]=='real' else 3): break
        b=len(sel); add(e); n+=len(sel)-b
json.dump(sel,open('sel.json','w'),indent=0)
print(collections.Counter((s['world'],s['kind']) for s in sel),len(sel),'words',len(sel)*15,'clips')
