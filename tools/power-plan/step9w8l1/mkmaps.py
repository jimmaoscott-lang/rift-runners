#!/usr/bin/env python3
"""mkmaps.py OUT: sketches for Rift Edge (W8-L1, Dec 25). Two rifts. Their roads meet and run side by side as one wide road
with a glowing crack down the middle, all the way to the camp. Env DU, DV = the gap between the two lanes (share of width,
height). heads = the road from each rift to the start of the pair."""
import json, sys, os
DU=float(os.environ.get('DU',0.046)); DV=float(os.environ.get('DV',0.082))
sg=lambda v:(v>1e-9)-(v<-1e-9)
def lane(c,side):
    out=[]
    for i,(x,y) in enumerate(c):
        ox=oy=0
        for a,b in ((i-1,i),(i,i+1)):
            if a>=0 and b<len(c):
                nx,ny=sg(c[b][1]-c[a][1]),-sg(c[b][0]-c[a][0])   # left of travel, screen y down
                if nx: ox=nx
                if ny: oy=ny
        out.append([round(x+side*ox*DU/2,4),round(y+side*oy*DV/2,4)])
    return out
CAND={
 # name: centre of the pair, camp. Left lane from the north rift, right lane from the west rift (D of m2.json, with a longer pair)
 'D1':([[0.26,0.28],[0.64,0.28],[0.64,0.54],[0.42,0.54],[0.42,0.80],[0.62,0.80]],'N','W2',[0.70,0.80]),
 'D2':([[0.22,0.28],[0.60,0.28],[0.60,0.54],[0.38,0.54],[0.38,0.80],[0.60,0.80]],'N','W2',[0.68,0.80]),
 'D3':([[0.26,0.28],[0.66,0.28],[0.66,0.54],[0.44,0.54],[0.44,0.80],[0.62,0.80]],'N','W2',[0.70,0.80]),
 'D4':([[0.30,0.28],[0.64,0.28],[0.64,0.54],[0.44,0.54],[0.44,0.80],[0.64,0.80]],'N','W2',[0.72,0.80]),
}
def head(kind,p):
    x,y=p
    return {'E':[[0.97,y]], 'W':[[0.03,y]], 'N':[[x,0.09]], 'W2':[[0.03,y]], 'R':[[0.97,y]], 'N2':[[x,0.09]]}[kind]
out=[]
for name,(c,hl,hr,camp) in CAND.items():
    a,b=lane(c,1),lane(c,-1)
    if hl in ('E','W'):   # the pair starts going south: each head arrives from its own side
        a[0][1]=b[0][1]=c[0][1]
        A,B=head(hl,a[0])+a,head(hr,b[0])+b
    elif hl=='R': # both heads: pair starts going west; right lane (north side) from the north, left lane from the east
        A=[[0.97,a[0][1]]]+a; B=[[b[0][0]-0.0,0.09]]+b
    else:        # pair starts going east: left lane (north side) from the north, right lane from the west
        A=[[a[0][0],0.09]]+a; B=[[0.03,b[0][1]]]+b
    for r in (A,B):
        r[-1]=[r[-1][0],r[-1][1]]; r.append(camp)
    nb=[{"label":"No tower can stand over the rift","points":[[0,0],[1,0],[1,0.09],[0,0.09]]},
        {"label":"No tower can stand over the rift","points":[[0.88,0.09],[1,0.09],[1,1],[0.88,1]]},
        {"label":"No tower can stand over the rift","points":[[0,0.8],[0.34,0.8],[0.34,1],[0,1]]}]
    out.append({"name":name,"pathUv":A,"extraPathsUv":[B],"noBuildPolys":nb,"wardenUv":[camp[0]+0.02,min(0.95,camp[1]+0.08)]})
json.dump(out,open(sys.argv[1],'w'),indent=0); print(len(out))
