import numpy as np, json
from PIL import Image
im = np.asarray(Image.open('/home/claude/studio/src/assets/images/map_w8_l3_hydra_pools_1798349751704.jpg').convert('RGB')).astype(int)
R,G,B = im[...,0],im[...,1],im[...,2]
m = (R>180)&(G>160)&(B>125)&(R-B<75)&(R-B>20)
# fill small holes: close
def dil(a):
    b=a.copy(); b[1:]|=a[:-1]; b[:-1]|=a[1:]; b[:,1:]|=a[:,:-1]; b[:,:-1]|=a[:,1:]; return b
def ero(a): return ~dil(~a)
c=m
for _ in range(3): c=dil(c)
for _ in range(3): c=ero(c)
for _ in range(3): c=ero(c)
for _ in range(3): c=dil(c)
Image.fromarray((c*255).astype('uint8')).save('mask.png')
d=np.zeros(c.shape,int); e=c.copy()
while e.any(): d+=e; e=ero(e)
np.save('dist.npy',d); print(d.max(), c.sum())
