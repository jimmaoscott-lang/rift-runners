import re,sys
T={'Easy':(40,(100,100),(90,100)),'Normal':(60,(100,100),(85,100)),'Hard':(80,(90,100),(80,92)),'Expert':(100,(100,100),(78,88))}
col={40:0,60:1,80:2,100:3}
lvl=None;out=[]
for line in open(sys.argv[1]):
    m=re.match(r'(W\d-L\d) ',line)
    if m: lvl=m.group(1);continue
    m=re.match(r'(Easy|Normal|Hard|Expert)\s+(.*)',line)
    if not m or not lvl: continue
    cells=re.findall(r'(\d+)%W / (\d+)%A',m.group(2))
    if len(cells)<4: continue
    d=m.group(1);rd,(wl,wh),(al,ah)=T[d]
    w,a=map(int,cells[col[rd]])
    def off(v,l,h): return 0 if l<=v<=h else (v-l if v<l else v-h)
    ow,oa=off(w,wl,wh),off(a,al,ah)
    worst=max(abs(ow),abs(oa))
    tag='G' if worst==0 else 'Y' if worst<=10 else 'R'
    if d=='Expert' and (w<100 or a<78): tag='R';why='too hard (past ceiling)'
    else: why='' if tag=='G' else ('too hard' if (ow<0 or oa<0) else 'too easy')
    out.append((lvl,d,w,a,tag,why))
cur=None
for l,d,w,a,t,y in out:
    if l!=cur: print(f"\n{l}");cur=l
    print(f"  {d:7}{w:4}%W {a:4}%A  [{t}] {y}")
