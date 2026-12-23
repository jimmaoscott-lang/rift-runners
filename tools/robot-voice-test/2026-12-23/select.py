import json,re,collections
d=json.load(open('words.json'))
RC={'er','ir','ur','ar','or','are','ear','air','w_rule','ore','oar','eer'}
def risk(e):
    w=e['w']; p=e.get('pattern') or e['defPattern']; s=0; why=[]
    if e['kind']=='rune': s+=2; why.append('made-up')
    if p in RC or re.search(r'[aeiou]r',w): s+=2; why.append('r vowel')
    if re.match(r'(j|ch|sh|y)',w): s+=1; why.append('first sound')
    if re.search(r'[ei](n|m|ng)',w): s+=1; why.append('e/i + n,m')
    if re.search(r'[xz]',w): s+=1; why.append('x/z')
    if re.search(r'(th|ng|tch)$',w): s+=1; why.append('th/ng/tch end')
    if re.match(r'[^aeiou]{2,}',w) and not re.match(r'(ch|sh|th|wh|ph)',w[:2]) : s+=0.5; why.append('blend')
    return s,why
sel=[]
used=set()
bylev=collections.OrderedDict()
for e in d: bylev.setdefault(e['level'],[]).append(e)
for lev,es in bylev.items():
    for kind,n in ((('real',6),('rune',4)) if lev=='w7-l1' else (('real',2),('rune',2))):
        c=[e for e in es if e['kind']==kind and len(e.get('options',[]))>=2]
        c.sort(key=lambda e:(-risk(e)[0], e['w']))
        seen=set(); k=0
        for e in c:
            p=e.get('pattern') or e['defPattern']
            if (e['world'],e['w']) in used: continue
            if p in seen and lev!='w7-l1': continue
            used.add((e['world'],e['w']))
            seen.add(p); k+=1
            sel.append(dict(level=lev,world=e['world'],w=e['w'],kind=kind,pattern=p,vowelSound=e.get('vowelSound'),ref=(e.get('azureRef') or e['w']).lower(),noSpeak=bool(e.get('noSpeak')),options=[o for o in e['options'] if o not in (e.get('sayAlso') or [])][:2],why=risk(e)[1]))
            if k==n: break
        if k<n:
            for e in c:
                if k==n: break
                if (e['world'],e['w']) in used: continue
                used.add((e['world'],e['w']))
                p=e.get('pattern') or e['defPattern']; k+=1
                sel.append(dict(level=lev,world=e['world'],w=e['w'],kind=kind,pattern=p,vowelSound=e.get('vowelSound'),ref=(e.get('azureRef') or e['w']).lower(),noSpeak=bool(e.get('noSpeak')),options=[o for o in e['options'] if o not in (e.get('sayAlso') or [])][:2],why=risk(e)[1]))
json.dump(sel,open('sel.json','w'),indent=0)
c=collections.Counter(s['world'] for s in sel); print(dict(c), len(sel),'words', sum(1+len(s['options']) for s in sel)*5,'clips')
for s in []: print(s['level'],s['kind'][:4],s['w'].ljust(12),s['pattern'].ljust(10),'ref='+s['ref'] if s['ref']!=s['w'] else '', 'NOSPEAK' if s['noSpeak'] else '', s['options'], ','.join(s['why']))
