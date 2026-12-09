# usage: wavefac.py ROOT LEVEL type=factor[,type=factor]  (adds or replaces a level's S98_WAVE_COUNT_FACTORS row)
import sys,re
root,lvl,spec=sys.argv[1:4]
p=f'{root}/src/balance/planned/plannedLevels.ts'; s=open(p).read()
facs=dict(kv.split('=') for kv in spec.split(','))
start=s.index('const S98_WAVE_COUNT_FACTORS'); end=s.index('};',start)
blk=s[start:end]
m=re.search(r"  '%s': \{([^}]*)\},\n"%lvl, blk)
cur={}
if m:
    for kv in m.group(1).split(','):
        if ':' in kv: k,v=kv.split(':'); cur[k.strip()]=v.strip()
cur.update(facs)
row="  '%s': { %s },\n"%(lvl, ', '.join(f'{k}: {v}' for k,v in cur.items()))
if m: blk=blk[:m.start()]+row+blk[m.end():]
else:
    # insert in level order
    rows=re.findall(r"  '(w\d-l\d)': \{[^}]*\},\n", blk)
    after=[r for r in rows if r<lvl]
    if after:
        mm=re.search(r"  '%s': \{[^}]*\},\n"%after[-1], blk); blk=blk[:mm.end()]+row+blk[mm.end():]
    else:
        i=blk.index('= {\n')+4; blk=blk[:i]+row+blk[i:]
s=s[:start]+blk+s[end:]; open(p,'w').write(s); print(row.strip())
