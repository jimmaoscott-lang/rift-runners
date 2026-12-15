"""W5-L2 trace step 1 (copied from w5l1): find the painted road (pale low-saturation stone) on the Lava Steps painting."""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
img = Image.open(sys.argv[1]).convert('RGB').filter(ImageFilter.GaussianBlur(1.5))
a = np.asarray(img).astype(float); W, H = img.size
mx = a.max(2); mn = a.min(2); sat = (mx - mn) / (mx + 1)
road = (mx > 140) & (sat < 0.18)
road = ndi.binary_opening(road, iterations=2); road = ndi.binary_closing(road, iterations=3)
lab, n = ndi.label(road); sizes = ndi.sum(road, lab, range(1, n + 1))
print('components', n, sorted(sizes)[-6:])
np.save('road_px.npy', road)
Image.fromarray((road * 255).astype(np.uint8)).save('road_px.png')
