# mkmaps.py ROUND: sketches for W8-L5, "two rifts, one road, and the pit in the middle". Lab pixels (1600 x 900) in, 0 to 1 units out.
# Road 0 = the west rift, road 1 = the east rift. They meet at the hub at the top and share the last road, which winds round the
# pit. Road 2 = the Heart's own way: out of the pit, up to the last road. Round 1 (three rifts in a row, no pit) is in results/m1.txt.
import json, sys, math
W, H = 1600., 900.
uv = lambda p: [round(p[0] / W, 4), round(p[1] / H, 4)]
def ngon(c, rx, ry, n=20): return [uv((c[0] + rx * math.cos(2 * math.pi * k / n), c[1] + ry * math.sin(2 * math.pi * k / n))) for k in range(n)]
def make(name, rw, re, hy, y1, y2, y3, xl, xr, cx, pit, pr, hx=800, dip=0):
    trunk = [(hx, hy), (hx, y1), (xl, y1), (xl, y2), (xr, y2), (xr, y3), (cx, y3)]
    w = [rw] + ([(rw[0] + 300, rw[1]), (rw[0] + 380, hy)] if dip else [(rw[0] + 200, rw[1]), (rw[0] + 280, hy)]) + trunk
    e = [re] + [(re[0] - 200, re[1]), (re[0] - 280, hy)] + trunk
    top = (pit[0], pit[1] - pr[1] + 12)
    jx = min(pit[0], hx - 40)
    h = [top, (pit[0], y1 + 30), (pit[0] - 50, y1)] + trunk[2:]
    if rw[1] == hy: w = [rw] + trunk; e = [re] + trunk
    return {'name': name, 'pathUv': [uv(p) for p in w], 'extraPathsUv': [[uv(p) for p in e], [uv(p) for p in h]],
            'noBuildPolys': [{'label': 'No tower can stand over the rift', 'points': [[0, 0], [1, 0], [1, .0972], [0, .0972]]},
                             {'label': 'No tower can stand on the pit', 'points': ngon(pit, *pr)}]}
out = []; R = sys.argv[1]
if R == '2':
    for hy in (170, 200):
        for y1, y2, y3 in [(300, 560, 760), (290, 540, 720), (290, 560, 800)]:
            for xl, xr, cx in [(440, 1160, 760), (500, 1100, 720), (420, 1100, 760), (500, 1160, 800)]:
                for prx, pry in [(130, 85), (170, 95)]:
                    pc = ((xl + 800) / 2 + 60 + 80, (y1 + y2) / 2 + 5)
                    out.append(make(f'P_{hy}_{y1}_{y2}_{y3}_{xl}_{xr}_{cx}_{prx}', (48, hy + 90), (1552, hy + 90), hy, y1, y2, y3, xl, xr, cx, pc, (prx, pry)))
if R == '3':  # both rifts on the north edge, shorter ways in
    for ax in (250, 330, 410):
        for hy, y1, y2, y3 in [(190, 300, 550, 730), (190, 300, 560, 770), (200, 320, 580, 780)]:
            for xl, xr, cx in [(500, 1100, 720), (460, 1140, 740), (500, 1160, 800)]:
                for prx, pry in [(150, 85), (180, 95)]:
                    pc = ((xl + 800) / 2 + 140, (y1 + y2) / 2 + 5)
                    m = make(f'N_{ax}_{y1}_{y2}_{y3}_{xl}_{xr}_{cx}_{prx}', (ax, 81), (1600 - ax, 81), hy, y1, y2, y3, xl, xr, cx, pc, (prx, pry))
                    tr = [uv(p) for p in [(800, hy), (800, y1), (xl, y1), (xl, y2), (xr, y2), (xr, y3), (cx, y3)]]
                    m['pathUv'] = [uv((ax, 81)), uv((ax, hy))] + tr; m['extraPathsUv'][0] = [uv((1600 - ax, 81)), uv((1600 - ax, hy))] + tr; out.append(m)
json.dump(out, open(f'm{R}.json', 'w'), indent=0); print(len(out))
