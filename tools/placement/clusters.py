"""Step 1 of a ground mask: split a painting into K colour groups (k-means on a blurred 400 x 225 copy) and save a
picture with each group's number painted on it, so Claude can say which groups are buildable ground.
Usage: python3 -I clusters.py LEVELS.json OUTDIR K id [id ...]   (writes OUTDIR/cl_<id>.png and OUTDIR/cl_<id>.npz)"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
from PIL import Image, ImageDraw, ImageFilter
L = G.load_levels(sys.argv[1]); out = sys.argv[2]; K = int(sys.argv[3]); os.makedirs(out, exist_ok=True)
PAL = [(230,25,75),(60,180,75),(255,225,25),(0,130,200),(245,130,48),(145,30,180),(70,240,240),(240,50,230),(210,245,60),(250,190,212),(0,128,128),(170,110,40),(128,0,0),(0,0,128)]
for id_ in sys.argv[4:]:
    img = G.map_image(L[id_]).resize((400, 225), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.5))
    a = np.asarray(img).astype(float); X = a.reshape(-1, 3)
    # convert to a rough perceptual space: brightness plus two colour differences
    Y = np.stack([X.mean(1), (X[:, 0] - X[:, 2]) * 0.9, (X[:, 1] - (X[:, 0] + X[:, 2]) / 2) * 0.9], 1)
    rng = np.random.default_rng(1); C = Y[rng.choice(len(Y), K, replace=False)]
    for _ in range(30):
        lab = np.argmin(((Y[:, None, :] - C[None]) ** 2).sum(2), 1)
        C = np.stack([Y[lab == k].mean(0) if (lab == k).any() else C[k] for k in range(K)])
    lab = lab.reshape(225, 400)
    np.savez(os.path.join(out, f"cl_{id_}.npz"), lab=lab)
    vis = np.zeros((225, 400, 3), np.uint8)
    for k in range(K): vis[lab == k] = PAL[k]
    blend = Image.blend(G.map_image(L[id_]).resize((400, 225)), Image.fromarray(vis), 0.55).resize((1200, 675), Image.NEAREST)
    d = ImageDraw.Draw(blend)
    # write each group's number at a few of its pixels
    for k in range(K):
        ys, xs = np.nonzero(lab == k)
        if len(xs) == 0: continue
        for j in rng.choice(len(xs), min(6, len(xs)), replace=False):
            d.text((xs[j] * 3, ys[j] * 3), str(k), fill=(0, 0, 0)); d.text((xs[j] * 3 + 1, ys[j] * 3 + 1), str(k), fill=(255, 255, 255))
    legend = ' '.join(f"{k}:{int((lab==k).mean()*100)}%" for k in range(K))
    d.rectangle([0, 0, 1200, 14], fill=(0, 0, 0)); d.text((4, 2), legend, fill=(255, 255, 255))
    blend.save(os.path.join(out, f"cl_{id_}.png"))
    print(id_, legend)
