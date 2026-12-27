import numpy as np, json
d=np.load('dist.npy'); H,W=d.shape
# smooth distance slightly
f=d.astype(float); k=np.ones(5)/5
f=np.apply_along_axis(lambda r:np.convolve(r,k,'same'),1,f); f=np.apply_along_axis(lambda r:np.convolve(r,k,'same'),0,f)
# walk: from start, step 6 px in the heading, re-centre on the max of f across the perpendicular
p=np.array([505.,165.]); h=np.array([0.,1.]); pts=[p.copy()]
for it in range(600):
    q=p+h*6; n=np.array([-h[1],h[0]]); best=None
    for t in np.arange(-14,14.5,0.5):
        c=q+n*t; x,y=int(round(c[0])),int(round(c[1]))
        if 0<=x<W and 0<=y<H:
            v=f[y,x]-0.02*abs(t)
            if best is None or v>best[0]: best=(v,c)
    if best is None or best[0]<6: break
    nh=best[1]-p; nh/=np.hypot(*nh); h=0.6*h+0.4*nh; h/=np.hypot(*h); p=best[1]; pts.append(p.copy())
pts=np.array(pts); print(len(pts), pts[-1]); np.save('cl.npy',pts)
s=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; print('len',s[-1])
for L in np.arange(0,s[-1],60): i=np.searchsorted(s,L); print(int(L), pts[i].round(), 'halfwidth', d[int(pts[i][1]),int(pts[i][0])])
