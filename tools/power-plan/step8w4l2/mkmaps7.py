# mkmaps7.py OUT: the chosen shape spread over the full map: approach loops from the top corners, the roads meet,
# split round the Mirror Pool, meet again and run a longer shared road to the Anchor at the bottom right.
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
out = []
for j1, sw, tail in itertools.product([0.36, 0.40, 0.44], [0.08, 0.10], ['T1', 'T2', 'T3']):
    pre = [[0.04, 0.44], [0.10, 0.26], [0.20, 0.14], [0.30, 0.26], [0.22, 0.38], [0.30, 0.48], [0.42, j1 - 0.06]]
    shared = [[0.5, j1], [0.5, j1 + 0.06]]
    s0 = j1 + 0.06
    side = [[0.5 - sw, s0 + 0.08], [0.5 - sw, s0 + 0.22], [0.5 - sw / 2, s0 + 0.30]]
    j2 = [0.5, s0 + 0.32]
    y = j2[1]
    tails = {'T1': [[0.62, y + 0.04], [0.76, y + 0.02]],
             'T2': [[0.40, y + 0.08], [0.52, y + 0.14], [0.66, y + 0.10], [0.78, y + 0.12]],
             'T3': [[0.62, y + 0.06], [0.70, y - 0.04], [0.82, y + 0.0]]}
    end = [j2] + tails[tail]
    if max(p[1] for p in end) > 0.92: continue
    A = pre + shared + side + end
    B = [mirror(p) for p in pre] + shared + [mirror(p) for p in side] + end
    out.append({"name": f"j{j1}_w{sw}_{tail}", "pathUv": A, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [min(0.95, end[-1][0] + 0.07), min(0.92, end[-1][1] + 0.03)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
