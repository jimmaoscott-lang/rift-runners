# s490_patch.py STUDIO_COPY: writes S-490 (the Net Boat on the Hydra Pools pool) into a scratch copy.
import os,sys,re,subprocess
f=sys.argv[1]+'/src/data/level1.ts';t=open(f,encoding='utf-8').read()
out=subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'s490_trace.py'),sys.argv[1],'/tmp/s490_trace.png'],capture_output=True,text=True).stdout
P=[(float(a),float(b)) for a,b in re.findall(r'float64\(([\d.]+)\), np\.float64\(([\d.]+)\)',out)];assert len(P)==32
i=t.index("export const W8_LEVEL3: LevelConfig");j=t.index("\n};",i);L=t[i:j]
def r(a,b):
    global L
    assert L.count(a)==1,a;L=L.replace(a,b)
rows='\n'.join('        '+' '.join(f'[{u:.4f}, {v:.4f}],' for u,v in P[k:k+6]) for k in range(0,32,6))
r("  waterPolys: [],\n","""  // S-490: the pool is deep water, traced from the painting (32 points on the water line). Only the Net Boat can float there. The
  // stone rim stays no-build for every tower. Do not change a point without Claude.
  waterPolys: [
    {
      label: 'The pool',
      points: [
%s
      ],
    },
  ],
"""%rows)
r("  defenders: [...W8_LEVEL2.defenders, 'starfall'],\n","""  // S-490: the Net Boat comes back for this level only (Mr. Scott, Dec 27). A later level must build its list from W8_LEVEL2, plus
  // 'starfall', unless it has deep water of its own.
  defenders: [...W8_LEVEL2.defenders, 'net', 'starfall'],
""")
r("a long pool, where no tower can stand. Hold","a long pool, where only a Net Boat can float. Hold")
t=t[:i]+L+t[j:];open(f,'w',encoding='utf-8').write(t)
f=sys.argv[1]+'/src/data/battleOrders.ts';t=open(f,encoding='utf-8').read();a='It is impossible to build in the pool,';assert t.count(a)==1
open(f,'w',encoding='utf-8').write(t.replace(a,'It is impossible to build a road in the pool,'))
