"""W6-L1 trace step 2 (Dec 18, 2026): the four dock tops (wood deck: brown and not dark), found by colour with the three
rope bridges over open sky cut out so the docks come apart, then simplified to polygons (3 px). Writes docks.json
[[centre, points], ...] in painting px and docks.png. Usage: python3 docks.py MAP.jpg"""
import numpy as np, json, sys
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
from skimage.measure import find_contours, approximate_polygon
im=Image.open(sys.argv[1]).convert('RGB')
a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.5))).astype(int)
r,g,b=a[...,0],a[...,1],a[...,2]; L=a.mean(2)
deck=(r-b>15)&(L>72)
# cut bridges (sky corridors) so docks separate
cut=Image.new('L',(1400,782),0); d=ImageDraw.Draw(cut)
d.polygon([(300,230),(520,300),(520,420),(300,345)],fill=1)   # west bridge over sky
d.polygon([(890,320),(1100,300),(1100,420),(890,420)],fill=1)  # east bridge
d.rectangle([660,476,740,566],fill=1)  # south bridge between hub underside and south dock
deck&=~np.asarray(cut).astype(bool)
deck=ndi.binary_opening(deck,iterations=2); deck=ndi.binary_closing(deck,iterations=5); deck=ndi.binary_fill_holes(deck)
lab,n=ndi.label(deck); s=ndi.sum(deck,lab,range(1,n+1)); print(sorted(s.astype(int))[-6:])
big=1+np.where(s>8000)[0]
polys=[]
for k in big:
    m=np.pad(lab==k,1)
    c=max(find_contours(m.astype(float),0.5),key=len)
    p=approximate_polygon(c,3.0)
    pts=[(round(float(x)-1),round(float(y)-1)) for y,x in p][:-1]
    # the blur leaves a few px gap at the picture's edges: a dock that runs off the picture runs to its edge
    pts=[(0 if x<10 else 1400 if x>1390 else x, 0 if y<10 else 782 if y>772 else y) for x,y in pts]
    cy,cx=ndi.center_of_mass(lab==k); polys.append(((cx,cy),pts)); print(round(cx),round(cy),len(pts))
json.dump(polys,open('docks.json','w'))
out=im.copy(); dr=ImageDraw.Draw(out)
for _,p in polys: dr.polygon(p,outline=(255,0,0)); 
out.save('docks.png')
