# mkmaps.py OUT: Siren Reef sketch families. F1 braid (rifts in the top corners, roads cross twice, meet at the Anchor),
# F2 two lanes (both rifts west, two winding channels either side of a reef ridge, meet near the Anchor in the east),
# F3 cross (rifts west and north, roads cross once in the middle, meet late in the south-east).
import json, sys, itertools
def mx(p): return [round(1 - p[0], 3), p[1]]
out = []
# F1 braid
for amp, c1, c2 in itertools.product([0.30, 0.36], [0.30, 0.36], [0.62, 0.68]):
    A = [[0.18, 0.05], [0.5 - amp, 0.16], [0.5, c1], [0.5 + amp, (c1 + c2) / 2], [0.5, c2], [0.5 - amp * 0.8, 0.80], [0.42, 0.88], [0.5, 0.90]]
    B = [mx(p) for p in A[:-1]] + [[0.5, 0.90]]
    out.append({"name": f"F1_braid_a{amp}_c{c1}_{c2}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [0.5, 0.95]})
# F2 two lanes
for gap, wig, mj in itertools.product([0.22, 0.28], [0.08, 0.12], [0.78, 0.86]):
    yA, yB = 0.5 - gap / 2 - 0.04, 0.5 + gap / 2 - 0.04
    xs = [0.04, 0.16, 0.28, 0.40, 0.52, 0.64]
    A = [[x, yA + (wig if i % 2 else -wig) * (1 if i else 0)] for i, x in enumerate(xs)]
    B = [[x, yB + (-wig if i % 2 else wig) * (1 if i else 0)] for i, x in enumerate(xs)]
    j = [mj, 0.5 - 0.04]; tail = [[min(0.9, mj + 0.06), 0.62], [0.88, 0.80]]
    A = A + [[0.72, yA], j] + tail; B = B + [[0.72, yB], j] + tail
    out.append({"name": f"F2_lanes_g{gap}_w{wig}_j{mj}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [0.94, 0.86]})
# F3 cross
for cx, cy, jx in itertools.product([0.40, 0.50], [0.40, 0.50], [0.70, 0.78]):
    A = [[0.03, 0.30], [0.16, 0.20], [0.26, 0.40], [cx, cy], [cx + 0.14, cy + 0.10], [cx + 0.10, 0.78], [jx, 0.80], [0.84, 0.86]]
    B = [[0.30, 0.04], [0.42, 0.14], [cx + 0.12, cy - 0.12], [cx, cy], [cx - 0.12, cy + 0.12], [cx - 0.06, 0.70], [jx - 0.12, 0.88], [jx, 0.80], [0.84, 0.86]]
    out.append({"name": f"F3_cross_{cx}_{cy}_j{jx}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [0.91, 0.88]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
