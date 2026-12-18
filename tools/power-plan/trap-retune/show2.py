import json,re,sys
for l in sorted(open(sys.argv[1])):
    a,b=l.split(' {',1); d=json.loads('{'+b)
    m=re.search(r'\| (w5-l\d) (\S+) (\w+)',a); lab=m.group(1)[3:]+' '+m.group(2).split('/')[-1].replace('.json','')+(' fresh' if 'SEEDS=11' in a else '')
    env=' '.join(x for x in a.split('|')[0].split() if not x.startswith(('ACC','SEEDS','PATCH=final')))
    if 'diff' not in d: print(env,lab,'WARN',str(d)[:160]); continue
    print(env.ljust(48)[:48], lab.ljust(22), d['diff'][:2], d['h'], d['wins'], d['anchorAvg'], 'dmg', ' '.join(f'{k}{v}' for k,v in list(d['dmg'].items())[:4]), '| leak', ' '.join(f'{k[:5]}{v}' for k,v in list(d['leaksPerRun'].items())[:3]))
