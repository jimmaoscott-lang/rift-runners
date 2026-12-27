from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy import ndimage as nd
import sys  # usage: s490_trace.py STUDIO OUT.png (needs scipy); prints the 32 points of the Hydra Pools water line
im=Image.open(sys.argv[1]+'/src/assets/images/map_w8_l3_hydra_pools_1798349751704.jpg').convert('RGB');W,H=im.size
a=np.asarray(im.filter(ImageFilter.GaussianBlur(2.5))).astype(int)
r,g,b=a[...,0],a[...,1],a[...,2]
m=((b-r)>8)&(a.sum(2)<330)
m=nd.binary_opening(m,iterations=3);m=nd.binary_closing(m,iterations=14)
l,n=nd.label(m);k=l[int(.515*H),int(.4525*W)];m=nd.binary_fill_holes(l==k)
ys,xs=np.where(m);cx,cy=xs.mean(),ys.mean();print(W,H,'bbox',xs.min()/W,xs.max()/W,ys.min()/H,ys.max()/H,'area',m.sum())
pts=[]
for i in range(32):
  t=2*np.pi*i/32;dx,dy=np.cos(t)*W*.246,np.sin(t)*H*.1155;s=0
  while m[int(cy+dy*s),int(cx+dx*s)]:s+=.004
  s-=.02;pts.append((round((cx+dx*s)/W,4),round((cy+dy*s)/H,4)))
print(pts)
d=ImageDraw.Draw(im);d.polygon([(u*W,v*H) for u,v in pts],outline=(255,0,255));im.save(sys.argv[2])
