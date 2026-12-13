import re,json
s=open('src/data/level1.ts').read()
es=open('src/data/ellSpanish.ts').read()
def lit(x):
    x=x.strip()
    return json.loads('"'+x[1:-1].replace('\\\'',"'").replace('"','\\"')+'"') if x[0] in "'\"" else x[1:-1]
beats={}
for m in re.finditer(r"\{\s*id:\s*'([a-z0-9-]+-v\d-\d)',(.*?)accent:\s*'(\w+)',",s,re.S):
    bid,body,acc=m.groups()
    g=lambda k: re.search(k+r":\s*('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")",body,re.S)
    vt=g('voiceText'); sp=g('speaker'); mo=re.search(r"motion:\s*'(\w+)'",body); du=re.search(r"durationMs:\s*(\d+)",body); vs=g('voiceStyle'); im=re.search(r"image:\s*([^\n]+?),\n",body)
    cm=re.search(r"captions:\s*\[(.*?)\],\s*$",body,re.S)
    caps=re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"",cm.group(1)) if cm else []
    caps=[(a or b).replace("\\'","'") for a,b in caps]
    beats[bid]=dict(id=bid,voiceText=lit(vt.group(1)) if vt else '',caps=caps,speaker=lit(sp.group(1)) if sp else '',motion=mo and mo.group(1),dur=du and int(du.group(1)),accent=acc,style=lit(vs.group(1)) if vs else None,image=im and im.group(1).strip())
# spanish
sp={}
a=es.index('SPANISH_CUTSCENE_CAPTIONS'); 
for m in re.finditer(r"\n  '([a-z0-9-]+)': \[(.*?)\n  \],",es[a:],re.S):
    sp[m.group(1)]=[(x or y).replace("\\'","'") for x,y in re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"",m.group(2))]
for b in beats.values(): b['es']=sp.get(b['id'])
json.dump(beats,open('/tmp/claude-0/s/536849856750/scratchpad/beats.json','w'),indent=1,ensure_ascii=False)
print(len(beats), sum(1 for b in beats.values() if b['voiceText']), sum(1 for b in beats.values() if b['es']))
