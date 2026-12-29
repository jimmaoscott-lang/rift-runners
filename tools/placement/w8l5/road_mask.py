"""Finds the pale road on the painting (stage 1b, Dec 28). Usage: road_mask.py MAP.jpg ROAD.npy   Prints each leg's edges; ROAD.npy = distance to the road's edge."""
import cv2, sys, numpy as np
im = cv2.imread(sys.argv[1]); b, g, r = [im[..., i].astype(int) for i in range(3)]
el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
R = ((r > 195) & (g > 175) & (b > 140) & (r - b > 20) & (r - b < 75)).astype('uint8')
R = cv2.morphologyEx(R, cv2.MORPH_CLOSE, el(9)); R = cv2.morphologyEx(R, cv2.MORPH_OPEN, el(15))
n, lab, st, _ = cv2.connectedComponentsWithStats(R); k = 1 + int(np.argmax(st[1:, 4])); print('road', st[k].tolist()); R = (lab == k).astype('uint8')
def runs(c):
    c = np.nonzero(c)[0]; return [(int(a[0]), int(a[-1]), (int(a[0]) + int(a[-1])) / 2) for a in np.split(c, np.nonzero(np.diff(c) > 3)[0] + 1) if len(a) > 4]
for x in (350, 550, 850, 1050): print('x', x, runs(R[:, x]))
for y in (125, 215, 370, 560): print('y', y, runs(R[y]))
np.save(sys.argv[2], cv2.distanceTransform(R, cv2.DIST_L2, 5))
