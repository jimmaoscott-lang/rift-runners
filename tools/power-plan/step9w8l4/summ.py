# summ.py DIR: the robot table for every *.out in DIR (the same table sw.sh prints).
import sys,glob,json,collections
d=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1]+'/*.out')):
    r=[json.loads(l) for l in open(f) if l.startswith('{')]
    for x in r: d[x['diff'],x['h']].append((x['win'],x['rnd'],x['best'][0]))
    if not r: print('NO RESULT',f)
for k,v in sorted(d.items()): print(*k,'win',[a[0] for a in v],'avg',round(sum(a[0] for a in v)/len(v),1),'random',round(sum(a[1] for a in v)/len(v),1),'best',[a[2] for a in v],'seeds',len(v))
