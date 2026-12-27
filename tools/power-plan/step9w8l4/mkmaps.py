#!/usr/bin/env python3
"""mkmaps.py OUT [ROUND]: road sketches for Leech Hollow (W8-L4, Dec 27). One rift on an edge, one road that drops into a
sunken hollow and winds across its floor in an S; the camp is inside the hollow at the far end. Geometry: hollow.py.
Families (all sizes in Lab px, 1600 x 900):
  S  = rift on the north edge; three legs east, west, east with two hairpins; the legs are staggered so one tower cannot see all three.
  Z  = the same with a slanted middle leg (two open wedges in place of two narrow pockets).
  W  = rift on the west edge; the first leg runs straight in from the rift.
  V  = three legs running north-south (rift on the north edge)."""
import json, sys
from hollow import mk
def S(xr, y1, s1, s2, xE, xW, xC, **kw):
    r1, r2 = s1 / 2, s2 / 2; y2 = y1 + s1; y3 = y2 + s2
    c = [(xr, 81), (xr, y1), (xE + r1, y1), (xE + r1, y2), (xW - r2, y2), (xW - r2, y3), (xC, y3)]
    return mk('S_%d_%d_%d_%d_%d_%d_%d_f%d_b%d' % (xr, y1, s1, s2, xE, xW, xC, kw.get('floor', 55), kw.get('band', 90)), c, [0, 60, r1, r1, r2, r2, 0], **kw)
def Z(xr, y1, y3, xE, xW, xC, r=70, **kw):
    c = [(xr, 81), (xr, y1), (xE, y1), (xW, y3), (xC, y3)]
    return mk('Z_%d_%d_%d_%d_%d_%d_r%d' % (xr, y1, y3, xE, xW, xC, r), c, [0, 60, r, r, 0], **kw)
def Wf(y1, s1, s2, xE, xW, xC, **kw):
    r1, r2 = s1 / 2, s2 / 2; y2 = y1 + s1; y3 = y2 + s2
    c = [(96, y1), (xE + r1, y1), (xE + r1, y2), (xW - r2, y2), (xW - r2, y3), (xC, y3)]
    return mk('W_%d_%d_%d_%d_%d_%d' % (y1, s1, s2, xE, xW, xC), c, [0, r1, r1, r2, r2, 0], rift='w', **kw)
def V(x1, s1, s2, yS, yN, yC, **kw):
    r1, r2 = s1 / 2, s2 / 2; x2 = x1 + s1; x3 = x2 + s2
    c = [(x1, 81), (x1, yS + r1), (x2, yS + r1), (x2, yN - r2), (x3, yN - r2), (x3, yC)]
    return mk('V_%d_%d_%d_%d_%d_%d' % (x1, s1, s2, yS, yN, yC), c, [0, r1, r1, r2, r2, 0], **kw)
def M(xr, y1, s1, s2, xE, xW, xC, **kw):
    # the S mirrored east to west: first leg runs west, the camp ends up on the east side
    r1, r2 = s1 / 2, s2 / 2; y2 = y1 + s1; y3 = y2 + s2; f = lambda x: 1600 - x
    c = [(f(xr), 81), (f(xr), y1), (f(xE + r1), y1), (f(xE + r1), y2), (f(xW - r2), y2), (f(xW - r2), y3), (f(xC), y3)]
    return mk('M_%d_%d_%d_%d_%d_%d_%d_f%d_b%d' % (xr, y1, s1, s2, xE, xW, xC, kw.get('floor', 55), kw.get('band', 90)), c, [0, 60, r1, r1, r2, r2, 0], **kw)
R = {}
R['1'] = [
 S(520, 250, 160, 160, 1200, 500, 1050), S(600, 250, 160, 160, 1250, 450, 1000), S(700, 240, 170, 170, 1250, 450, 1000),
 S(520, 250, 200, 200, 1200, 480, 1100), S(600, 260, 140, 140, 1250, 420, 1050), S(450, 250, 180, 160, 1200, 500, 1150),
 Z(450, 240, 600, 1200, 520, 1150), Z(500, 240, 620, 1250, 450, 1100), Z(400, 230, 600, 1150, 600, 1200, 60),
 Wf(280, 160, 160, 1200, 500, 1050), Wf(260, 180, 180, 1150, 450, 1100), Wf(300, 150, 170, 1250, 600, 1150),
 V(520, 220, 220, 620, 260, 560), V(480, 260, 260, 650, 250, 600), V(450, 300, 300, 660, 240, 620),
]
# Round 2: the S with a long middle leg and short, staggered outer legs, so the third leg lies outside a Starfall's reach from the far pocket.
R['2'] = [S(xr, 230, s, s, xE, xW, xC) for s in (150, 170, 190) for xr in (700, 800, 900) for xE in (1200, 1280) for xW in (380, 450) for xC in (800, 900, 1000)]
# Round 3: round the two that met every target in round 2, both ways round (S and its mirror M), slope band 90 and 100 px.
R['3'] = [F(xr, y1, s, s, xE, xW, xC, band=b) for F in (S, M) for s in (170, 180, 190) for xr in (900, 960) for xE in (1200, 1240, 1280) for xW in (380, 420) for xC in (760, 820) for b in (100,) for y1 in (230, 250)]
# Round 4: the pick of round 3 with a camp yard (a round piece of floor at the camp, radius 100 to 130), so the Warden stands on the floor.
R['4'] = [S(900, 230, 170, 170, 1240, 380, 760, band=100, camp_r=cr, warden=[round((760 + wx) / 1600, 4), round((570 + wy) / 900, 4)]) for cr in (0, 100, 115, 130) for (wx, wy) in ((95, 25),)]
for m, cr in zip(R['4'], (0, 100, 115, 130)): m['name'] += '_yard%d' % cr
if __name__ == '__main__':
    r = sys.argv[2] if len(sys.argv) > 2 else '1'
    json.dump(R[r], open(sys.argv[1], 'w')); print(len(R[r]), [(m['name'], m['sketchLen'], m['worstTurn'], len(m['noBuildPolys'])) for m in R[r]])
