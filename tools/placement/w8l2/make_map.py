"""W8-L2 trace step 2 (Dec 26, 2026): writes the traced Null Field map and its tower ground.
- ../../power-plan/step9w8l2/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w8l2.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w8-l2' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 25 px grid.
The open rift in the south-west includes its cliff face; the painting brings it up to 0.62 of the height (the sketch had 0.80)."""
import json
IMG = 'src/assets/images/map_w8_l2_null_field_1798314298586.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
north = [(0, 0), (1400, 0), (1400, 78), (1102, 78), (1092, 98), (1080, 78), (0, 78)]
south = [(0, 485), (20, 498), (75, 505), (120, 490), (130, 485), (165, 497), (190, 513), (210, 528), (240, 535), (280, 527),
         (287, 545), (318, 555), (330, 585), (345, 600), (378, 600), (384, 620), (410, 642), (430, 643), (455, 665), (446, 690),
         (455, 710), (476, 730), (462, 755), (462, 782), (0, 782)]
glass = [(553, 66), (762, 66), (732, 122), (712, 147), (702, 186), (680, 208), (658, 234), (636, 210), (618, 180), (598, 166),
         (591, 128), (571, 108)]
polys = [{'label': 'No tower can stand over the rift', 'points': uv(north)},
         {'label': 'No tower can stand over the rift', 'points': uv(south)},
         {'label': 'No tower can stand on the null glass', 'points': uv(glass)}]
m = {'name': 'Null Field, traced from the painting (Dec 26)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [], 'riftUv': paths[0][0], 'extraRiftsUv': [],
     'campUv': paths[0][-1], 'wardenUv': [0.88, 0.56], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w8l2/map_traced.json', 'w'), indent=1)
json.dump({'w8-l2': {'id': 'w8-l2', 'world': 'w8', 'name': 'Null Field', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w8l2.json', 'w'), indent=1)
# Tower ground: the whole rock shelf, minus the open rift (north and south-west), the null glass, the swirl, the four crystal
# clusters, the lamp and the two crates. Heat cracks and loose stones are floor.
cuts = {'The rift edge': north, 'The open rift': south, 'The null glass': glass,
    'Swirl': [(358, 66), (376, 24), (423, 5), (470, 24), (488, 66), (470, 108), (423, 126), (376, 108)],
    'Crystals (north-west)': R(18, 74, 110, 158), 'Crystals (west)': R(14, 390, 76, 478),
    'Crystals (north-east)': R(1270, 78, 1380, 190), 'Crystals (south-east)': R(1296, 668, 1400, 782),
    'Camp lamp': [(1128, 288), (1168, 288), (1170, 350), (1190, 370), (1190, 398), (1168, 420), (1128, 420), (1108, 398), (1108, 370), (1130, 350)],
    'Crates': [(1162, 325), (1190, 322), (1228, 345), (1228, 380), (1205, 392), (1184, 380), (1162, 362)]}
A = json.load(open('../areas.json'))
A['w8-l2'] = {'areas': [{'label': 'Null Field rock', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
