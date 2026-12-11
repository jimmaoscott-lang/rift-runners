# mkmaps.py OUT: mirrored two-road sketches for The Mirror Shoals. Road B is road A mirrored (x -> 1 - x) until the join.
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
def cand(name, a, trunk):
    A = a + trunk
    B = [mirror(p) for p in a] + trunk
    return {"name": name, "pathUv": A, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [trunk[-1][0] + 0.07, trunk[-1][1] + 0.02]}
out = []
for g, jy, ver in itertools.product([0.40, 0.42, 0.44], [0.70, 0.74], ['two', 'one', 'wide']):
    if ver == 'two':   # two pinches near the middle channel, then join late
        a = [[0.04, 0.20], [0.14, 0.32], [0.26, 0.22], [g, 0.26], [g - 0.02, 0.42], [0.24, 0.46], [0.14, 0.58], [0.24, 0.68], [g, 0.62]]
    elif ver == 'one': # one pinch high, wide loops low
        a = [[0.04, 0.20], [0.16, 0.30], [g, 0.24], [g - 0.04, 0.40], [0.22, 0.44], [0.12, 0.60], [0.22, 0.72], [0.36, 0.66]]
    else:              # rifts lower on the edges, pinch low
        a = [[0.04, 0.42], [0.12, 0.28], [0.26, 0.18], [0.36, 0.30], [0.28, 0.44], [0.18, 0.56], [0.28, 0.68], [g, 0.60]]
    trunk = [[0.5, jy], [0.5, 0.86]]
    out.append(cand(f"{ver}_g{g}_j{jy}", a, trunk))
json.dump(out, open(sys.argv[1], 'w'))
print(len(out))
