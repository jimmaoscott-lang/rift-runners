"""W8-L1 trace step 2 (Dec 25, 2026): writes the traced Rift Edge map and its tower ground.
- ../../power-plan/step9w8l1/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w8l1.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w8-l1' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 25 px grid.
The open rift in the south-west includes its cliff face; the painting brings it up to 0.60 of the height (the sketch had 0.80)."""
import json
IMG = 'src/assets/images/map_w8_l1_rift_edge_1798226082343.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
north = [(0, 0), (1400, 0), (1400, 74), (1105, 76), (1092, 90), (1078, 76), (0, 76)]
south = [(0, 475), (25, 490), (65, 490), (80, 480), (120, 472), (172, 475), (200, 498), (240, 515), (280, 507), (325, 500),
         (350, 507), (372, 530), (385, 570), (395, 577), (432, 553), (412, 600), (430, 607), (452, 622), (457, 637), (440, 675),
         (452, 700), (475, 730), (478, 782), (0, 782)]
crack = [(330, 229), (792, 229), (792, 431), (1099, 431), (1099, 647), (805, 647), (805, 633), (1085, 633), (1085, 445),
         (778, 445), (778, 243), (330, 243)]
polys = [{'label': 'No tower can stand on the rift edge', 'points': uv(north)},
         {'label': 'No tower can stand over the rift', 'points': uv(south)},
         {'label': 'No tower can stand over the rift', 'points': uv(crack)}]
m = {'name': 'Rift Edge, traced from the painting (Dec 25)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [paths[1]], 'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
     'campUv': paths[0][-1], 'wardenUv': [0.47, 0.885], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w8l1/map_traced.json', 'w'), indent=1)
json.dump({'w8-l1': {'id': 'w8-l1', 'world': 'w8', 'name': 'Rift Edge', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w8l1.json', 'w'), indent=1)
# Tower ground: the whole rock shelf, minus the open rift (north and south-west), the crack, the two swirls, the four crystal
# clusters, the lamp and the two crates. Heat cracks, loose stones and ash are floor.
cuts = {'The rift edge': north, 'The open rift': south, 'The crack': crack,
    'North swirl': [(280, 60), (300, 20), (380, 20), (400, 60), (395, 110), (365, 125), (315, 125), (285, 105)],
    'West swirl': [(0, 170), (60, 178), (85, 215), (88, 290), (70, 325), (30, 340), (0, 335)],
    'Crystals (north-west)': R(15, 72, 105, 158), 'Crystals (west)': R(10, 390, 78, 475),
    'Crystals (north-east)': R(1262, 82, 1380, 195), 'Crystals (south-east)': [(1295, 782), (1298, 715), (1315, 665), (1400, 655), (1400, 782)],
    'Camp lamp': [(712, 510), (760, 510), (762, 610), (780, 630), (780, 665), (755, 685), (705, 685), (685, 665), (685, 632), (710, 612)],
    'Crates': [(740, 668), (790, 648), (818, 665), (816, 705), (772, 725), (740, 712)]}
A = json.load(open('../areas.json'))
A['w8-l1'] = {'areas': [{'label': 'Rift Edge rock', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
