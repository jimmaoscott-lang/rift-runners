import json, runpy, sys, io, contextlib
src = open('/home/claude/rift-runners/tools/studio-tests/w3l3_list.py').read().split('d = json.load')[0]
g = {}; exec(src, g)
d = json.load(open('/home/claude/tests/studio_words.json'))
lv = d['levels']['w3-l3']
print('name', lv['name'], 'vowels', lv['vowels'], 'headline', lv['headline'])
got = {e['w']: e for e in lv['realWords']}; gr = {e['w']: e for e in lv['runes']}
prev = {e['w']: e for lid in ('w3-l1','w3-l2') for e in d['levels'][lid]['realWords']}
probs = []
for (w,p,t,o,es,ipa,snd) in g['REAL']:
    e = got.get(w)
    if not e: probs.append(f'missing {w}'); continue
    for k,v in (('pattern',p),('tiles',t),('options',o),('es',es),('targetTileIdx',t.index(p[0]))):
        if e.get(k)!=v: probs.append(f'{w} {k}: {e.get(k)} != {v}')
    vs = e.get('vowelSound')
    if (snd=='u_e_oo') != (vs=='u_e_oo') or (vs and vs!='u_e_oo'): probs.append(f'{w} vowelSound {vs}')
for w in g['REVIEW']:
    e = got.get(w)
    if not e: probs.append(f'missing review {w}'); continue
    if {k:v for k,v in e.items()} != prev[w]: probs.append(f'review {w} differs: {e} vs {prev[w]}')
for (w,p,t,o,ipa,snd) in g['RUNES']:
    e = gr.get(w)
    if not e: probs.append(f'missing rune {w}'); continue
    for k,v in (('pattern',p),('tiles',t),('options',o),('azureRef',w),('kind','rune'),('targetTileIdx',1)):
        if e.get(k)!=v: probs.append(f'{w} {k}: {e.get(k)} != {v}')
    vs = e.get('vowelSound')
    if (snd=='u_e_oo') != (vs=='u_e_oo'): probs.append(f'rune {w} vowelSound {vs}')
extra = set(got)-{r[0] for r in g['REAL']}-set(g['REVIEW']) | set(gr)-{r[0] for r in g['RUNES']}
if extra: probs.append(f'extra entries {extra}')
cog = sorted(w for w,e in got.items() if e.get('cognate'))
print('cognate:', cog)
man = json.load(open('/home/claude/rift-runners-studio/public/assets/audio/words/manifest.json'))['en']
need = [x for (w,p,t,o,*r) in g['REAL']+g['RUNES'] for x in [w]+o if x not in man]
need += [s for s in ('snd:u_e','snd:u_e_oo','snd:e_e') if s not in man]
ui = json.load(open('/home/claude/rift-runners-studio/public/assets/audio/ui/manifest.json'))
uik = ui.get('en', ui)
print('rule.magice.uoo.v1 in ui manifest:', any('rule.magice.uoo.v1' in k for k in (uik if isinstance(uik, dict) else {})))
print('missing clips:', need)
print('PROBLEMS:', probs or 'none')
