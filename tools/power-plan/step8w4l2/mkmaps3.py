# mkmaps3.py OUT: a glass island in the middle. Road A runs down its west shore, road B (mirror) down its east shore,
# then each swings out and back to a join below it; a shared trunk climbs to the Anchor.
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
out = []
trunks = {
  'S': [[0.5, 0.72], [0.5, 0.86]],
  'M': [[0.5, 0.70], [0.42, 0.80], [0.52, 0.88], [0.64, 0.84]],
  'L': [[0.5, 0.66], [0.40, 0.74], [0.44, 0.86], [0.58, 0.88], [0.66, 0.80], [0.78, 0.80]],
}
for g, tk, sh in itertools.product([0.40, 0.42, 0.44], ['S', 'M', 'L'], ['u', 'z']):
    t = trunks[tk]; jy = t[0][1]
    if sh == 'u':  # down the island shore, out west, back in
        a = [[0.04, 0.16], [0.16, 0.26], [0.28, 0.16], [g, 0.22], [g, 0.48], [0.28, 0.52], [0.16, 0.62], [0.30, jy]]
    else:          # zig: out, in to the island, down its shore, out, in to the join
        a = [[0.04, 0.30], [0.14, 0.18], [0.26, 0.30], [g, 0.26], [g, 0.46], [0.30, 0.44], [0.20, 0.56], [0.32, jy - 0.04]]
    B = [mirror(p) for p in a] + t
    out.append({"name": f"{sh}_{tk}_g{g}", "pathUv": a + t, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [min(0.95, t[-1][0] + 0.07), min(0.92, t[-1][1] + 0.03)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
