#!/usr/bin/env python3
"""mkmaps.py OUT [ROUND]: road sketches for Null Field (W8-L2, Dec 26). One rift, one road that crosses over itself once.
Round 1 (m1.json): L = a loop with square corners (the road comes in from the west, turns back and crosses itself);
X = a figure eight drawn with two slanted runs; S = a spiral into a camp in the middle (the fallback idea, no crossing)."""
import json, sys
NB=[{"label":"No tower can stand over the rift","points":[[0,0],[1,0],[1,0.09],[0,0.09]]},
    {"label":"No tower can stand over the rift","points":[[0,0.8],[0.34,0.8],[0.34,1],[0,1]]}]
def loop(yc,xr,yt,xc,yb,camp):   # west rift -> east -> north -> west -> south through the crossing (xc,yc) -> camp
    return [[0.03,yc],[xr,yc],[xr,yt],[xc,yt],[xc,yb],camp]
def loopN(xc,yb,xl,yc,xr,yt,camp): # north rift -> south through the crossing -> west -> north -> east through the crossing -> camp
    return [[xc,0.09],[xc,yb],[xl,yb],[xl,yc],[xr,yc]]+camp
def eight(x1,x2,y1,y2,camp):     # north-west rift, slanted run to the south-east, back west along the bottom, slanted run to the north-east
    return [[x1,0.09],[x1,y1],[x2,y2],[x2,y2+0.12],[x1,y2+0.12],[x1,y2],[x2,y1]]+camp
C={
 'L1':loop(0.50,0.72,0.22,0.45,0.80,[0.72,0.80]),
 'L2':loop(0.52,0.66,0.24,0.42,0.80,[0.66,0.80]),
 'L3':loop(0.46,0.62,0.22,0.40,0.74,[0.62,0.74]),
 'L4':loop(0.50,0.60,0.26,0.42,0.76,[0.58,0.76]),
 'L5':loop(0.55,0.70,0.28,0.50,0.84,[0.74,0.84]),
 'L6':loop(0.44,0.58,0.22,0.42,0.70,[0.60,0.70]),
 'N1':loopN(0.50,0.72,0.28,0.42,0.78,0.42,[[0.78,0.70],[0.66,0.84]]),
 'N2':loopN(0.46,0.70,0.26,0.44,0.72,0.44,[[0.72,0.80],[0.56,0.86]]),
 'N3':loopN(0.48,0.66,0.30,0.40,0.70,0.40,[[0.70,0.74],[0.58,0.84]]),
 'X1':eight(0.22,0.70,0.26,0.62,[[0.80,0.26],[0.86,0.50]]),
 'X2':eight(0.26,0.66,0.28,0.60,[[0.78,0.28],[0.84,0.52]]),
 'X3':eight(0.30,0.64,0.26,0.56,[[0.76,0.26],[0.82,0.48]]),
 'S1':[[0.03,0.22],[0.80,0.22],[0.80,0.78],[0.22,0.78],[0.22,0.42],[0.62,0.42],[0.62,0.62],[0.42,0.62]],
 'S2':[[0.03,0.24],[0.76,0.24],[0.76,0.76],[0.26,0.76],[0.26,0.44],[0.58,0.44],[0.58,0.60],[0.44,0.60]],
}
R2={  # round 2 (m2.json): the figure eight, small changes of size, of the camp and of the rift
 'X3':eight(0.30,0.64,0.26,0.56,[[0.76,0.26],[0.82,0.48]]),
 'X4':eight(0.28,0.66,0.26,0.58,[[0.77,0.26],[0.83,0.48]]),
 'X5':eight(0.30,0.64,0.26,0.56,[[0.74,0.26],[0.78,0.42]]),
 'X6':eight(0.30,0.64,0.28,0.58,[[0.76,0.28],[0.80,0.62]]),
 'X7':eight(0.28,0.64,0.26,0.56,[[0.76,0.26],[0.82,0.48]]),
 'X8':[[0.03,0.26]]+eight(0.30,0.64,0.26,0.56,[[0.76,0.26],[0.82,0.48]])[1:],
 'X9':eight(0.32,0.66,0.27,0.57,[[0.78,0.27],[0.84,0.50]]),
}
out=[]
for name,p in (C if len(sys.argv)<3 else R2).items():
    camp=p[-1]
    out.append({"name":name,"pathUv":p,"noBuildPolys":NB,"wardenUv":[min(0.95,camp[0]+0.05),min(0.95,camp[1]+0.07)]})
json.dump(out,open(sys.argv[1],'w'),indent=0); print(len(out))
