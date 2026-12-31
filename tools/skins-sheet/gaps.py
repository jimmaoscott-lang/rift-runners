"""Finds closed white gaps in skin pictures the way the game's cutoutWhiteBackground sees them (340 pixels, near white = min >= 220 and
max - min <= 28, flood fill from the border). Prints each closed region of 12 pixels or more as [across, down] shares and saves a marked
picture per skin. Usage: python3 -I tools/skins-sheet/gaps.py <Studio folder> <out folder> [name part ...]"""
import sys, os, glob
from collections import deque
from PIL import Image, ImageDraw
studio, out = sys.argv[1], sys.argv[2]; parts = sys.argv[3:]
for f in sorted(glob.glob(os.path.join(studio, 'src/assets/images/skin_*.jpg'))):
    name = os.path.basename(f)[5:-4]
    if parts and not any(p in name for p in parts): continue
    im = Image.open(f).convert('RGB').resize((340, 340), Image.BILINEAR); w, h = im.size; px = im.load()
    white = [[min(px[x, y]) >= 220 and max(px[x, y]) - min(px[x, y]) <= 28 for x in range(w)] for y in range(h)]
    seen = [[False] * w for _ in range(h)]
    def fill(x0, y0):
        q = deque([(x0, y0)]); seen[y0][x0] = True; pts = []
        while q:
            x, y = q.popleft(); pts.append((x, y))
            for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if 0 <= a < w and 0 <= b < h and white[b][a] and not seen[b][a]: seen[b][a] = True; q.append((a, b))
        return pts
    for x in range(w):
        for y in (0, h - 1):
            if white[y][x] and not seen[y][x]: fill(x, y)
    for y in range(h):
        for x in (0, w - 1):
            if white[y][x] and not seen[y][x]: fill(x, y)
    big = im.resize((1020, 1020), Image.NEAREST); d = ImageDraw.Draw(big); rows = []
    for y in range(h):
        for x in range(w):
            if white[y][x] and not seen[y][x]:
                pts = fill(x, y)
                if len(pts) >= 12:
                    # a point well inside: the region pixel farthest from the region's own edge (approx: the median point snapped to the region)
                    cx = sorted(p[0] for p in pts)[len(pts)//2]; cy = sorted(p[1] for p in pts)[len(pts)//2]
                    bx, by = min(pts, key=lambda p: (p[0]-cx)**2 + (p[1]-cy)**2)
                    rows.append((len(pts), round(bx/(w-1), 4), round(by/(h-1), 4)))
                    for (a, b) in pts: d.rectangle((a*3, b*3, a*3+2, b*3+2), fill=(255, 0, 255))
                    d.text((bx*3+6, by*3-6), str(len(rows)), fill=(0, 0, 0))
    big.save(os.path.join(out, name + '_gaps.png')); print(name, [(i+1, *r) for i, r in enumerate(rows)])
