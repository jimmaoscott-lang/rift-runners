# mkmaps.py OUT: W4-L4 map families. F1 split around a central wreck (rifts west, junction east);
# F4 rifts north and south, zigzags to a junction east; F6 rifts west and east, roads spiral in to an Anchor by the wreck.
import json, sys, itertools
out = []
def add(name, A, B, warden=None):
    pts = A + B
    if max(p[1] for p in pts) > 0.94 or min(p[1] for p in pts) < 0.05 or max(p[0] for p in pts) > 0.96: return
    for p in pts:
        if p[0] < 0.30 and p[1] > 0.80: return  # Locks bar corner
    out.append({"name": name, "pathUv": A, "extraPathsUv": [B], "wardenUv": warden or [min(0.95, A[-1][0] + 0.05), min(0.92, A[-1][1] + 0.05)]})
# F1: rifts on the west wall, roads wrap the wreck top and bottom with wiggles, meet east, tail to the Anchor
for gap, wig, rx, tail in itertools.product([0.24, 0.30, 0.36], [0.0, 0.08, 0.12], [0.30, 0.38], ['down', 'up', 'short']):
    yc = 0.48; yA, yB = yc - gap, yc + gap
    A = [[0.04, yc - 0.08], [0.14, yA + 0.06]]; B = [[0.04, yc + 0.08], [0.14, yB - 0.06]]
    xs = [0.26, 0.38, 0.50, 0.62]
    for i, x in enumerate(xs):
        s = 1 if i % 2 else -1
        A.append([x, round(yA + s * wig, 3)]); B.append([x, round(yB - s * wig, 3)])
    j = [0.74, yc]
    t = {'down': [[0.80, yc + 0.18], [0.88, yc + 0.32]], 'up': [[0.82, yc - 0.14], [0.90, yc + 0.02]], 'short': [[0.86, yc]]}[tail]
    add(f"F1_g{gap}_w{wig}_{tail}", A + [j] + t, B + [j] + t)
# F4: rifts on the north and south edges, each road zigzags east, junction, tail
for ax, bx, wig, jx in itertools.product([0.10, 0.20], [0.36, 0.46], [0.10, 0.16], [0.62, 0.72]):
    A = [[ax, 0.06], [ax + 0.06, 0.22], [ax + 0.20, 0.14], [ax + 0.26, 0.30], [jx - 0.10, 0.30 + wig], [jx, 0.50]]
    B = [[bx, 0.94], [bx + 0.06, 0.78], [bx + 0.18, 0.86], [bx + 0.20, 0.70], [jx - 0.08, 0.70 - wig], [jx, 0.50]]
    t = [[jx + 0.10, 0.40], [jx + 0.18, 0.56], [0.90, 0.70]]
    add(f"F4_a{ax}_b{bx}_w{wig}_j{jx}", A + t, B + t)
# F6: rifts west and east, roads spiral in to an Anchor in the middle
for r1, r2, ay, turn in itertools.product([0.40, 0.44], [0.24, 0.30], [0.50, 0.56], ['cw', 'ccw']):
    cx, cy = 0.50, ay
    if turn == 'cw':
        A = [[0.04, 0.20], [cx - r1, 0.10 + 0.0], [cx + 0.10, 0.10], [cx + r2, cy - 0.20], [cx + r2 - 0.06, cy + 0.10], [cx + 0.02, cy + 0.06]]
        B = [[0.96, 0.82], [cx + r1, 0.90], [cx - 0.10, 0.90], [cx - r2, cy + 0.20], [cx - r2 + 0.06, cy - 0.12], [cx - 0.02, cy - 0.04]]
    else:
        A = [[0.04, 0.60], [0.10, 0.30], [cx - 0.10, 0.10], [cx + r2, cy - 0.24], [cx + r2 - 0.08, cy + 0.08], [cx + 0.04, cy + 0.04]]
        B = [[0.96, 0.40], [0.90, 0.72], [cx + 0.10, 0.90], [cx - r2, cy + 0.24], [cx - r2 + 0.08, cy - 0.10], [cx - 0.04, cy - 0.02]]
    anc = [cx, cy]
    add(f"F6_{r1}_{r2}_{ay}_{turn}", A + [anc], B + [anc], warden=[cx + 0.06, cy + 0.08])
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
