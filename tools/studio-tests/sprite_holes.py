# finds near-white areas the border fill cannot reach (size over 40 px at 340 scale)
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGB'); k=340/max(im.size); im=im.resize((round(im.width*k),round(im.height*k)),Image.BICUBIC); a=np.asarray(im).astype(int)
    m=(a.min(2)>=225)&((a.max(2)-a.min(2))<=22); l,n=nd.label(m); edge=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1])
    print(f.split('/')[-1],im.size)
    for i in range(1,n+1):
        s=(l==i).sum()
        if i in edge or s<40: continue
        d=nd.distance_transform_edt(l==i); y,x=np.unravel_index(d.argmax(),d.shape); print('  hole',s,'px at',round((x+.5)/im.width,3),round((y+.5)/im.height,3))
