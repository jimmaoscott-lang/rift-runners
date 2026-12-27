"""Finds the slope and the road centre line on the painting. Usage: slope_mask.py MAP.jpg OUT.json OVERLAY.png"""
import sys, json, numpy as np, cv2
im=cv2.imread(sys.argv[1]); b,g,r=[im[...,i].astype(int) for i in range(3)]
el=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# slope: red-brown rock, red clearly over green, darker than the floor
m=((r-g>=14)&(r<135)&(r>40)&(g*1.25<r)&(np.arange(im.shape[0])[:,None]>74)).astype('uint8')
m=cv2.medianBlur(m*255,7); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,el(15)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,el(13))
n,lab,st,_=cv2.connectedComponentsWithStats(m); big=[i for i in range(1,n) if st[i,4]>2500]; print('pieces',[st[i].tolist() for i in big])
s=np.isin(lab,big).astype('uint8')
s[:112,737:840]=0                                          # the swirl and the way in are not slope
s=cv2.morphologyEx(s,cv2.MORPH_OPEN,el(31))|(s&(np.arange(im.shape[1])[None,:]>700)).astype('uint8')   # drops the loose boulder on the floor at (212, 487)
s=cv2.dilate(s,el(5))   # +2 px: the ink outline
cs,_=cv2.findContours(s,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
polys=[cv2.approxPolyDP(c,3.5,True)[:,0].tolist() for c in cs if cv2.contourArea(c)>2500]
print([len(p) for p in polys])
# road
R=((r>190)&(g>172)&(b>140)&(r-b>25)&(r-b<70)).astype('uint8')
R=cv2.morphologyEx(R,cv2.MORPH_CLOSE,el(7)); R=cv2.morphologyEx(R,cv2.MORPH_OPEN,el(15))
n,lab,st,_=cv2.connectedComponentsWithStats(R); k=1+int(np.argmax(st[1:,4])); print('road',st[k].tolist()); R=(lab==k).astype('uint8')
for x in (400,600,800,1000): 
    c=np.nonzero(R[:,x])[0]; g_=np.split(c,np.nonzero(np.diff(c)>3)[0]+1); print('x',x,[(int(a[0]),int(a[-1])) for a in g_])
for y in (140,270,280,420,430):
    c=np.nonzero(R[y])[0]; g_=np.split(c,np.nonzero(np.diff(c)>3)[0]+1); print('y',y,[(int(a[0]),int(a[-1])) for a in g_])
np.save('road.npy',cv2.distanceTransform(R,cv2.DIST_L2,5)); np.save('slope.npy',s)
json.dump(polys,open(sys.argv[2],'w'))
o=im.copy(); 
for p in polys: cv2.polylines(o,[np.array(p)],True,(255,255,0),2)
o[R>0]=(o[R>0]*.5+np.array([0,0,128])).astype('uint8'); cv2.imwrite(sys.argv[3],o)
