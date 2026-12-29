"""W8-L5 trace step 2 (Dec 28, 2026): writes the traced Heart of the Rift map and its tower ground.
- ../../power-plan/step9w8l5/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w8l5.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w8-l5' entry of ../areas.json. Shapes in painting pixels (1400 x 782), read off the painting by hand."""
import json
IMG = 'src/assets/images/map_w8_l5_heart_of_the_rift_1798502161231.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
north = R(0, 0, 1400, 76)
# the pit's broken rim, with the steps on its north side and the two slabs that lean on the rim
pit = [(536, 370), (541, 350), (560, 330), (580, 313), (595, 298), (620, 293), (645, 288), (662, 283), (705, 283), (712, 293), (745, 302), (778, 303), (800, 315), (820, 320),
       (838, 342), (851, 358), (853, 378), (843, 400), (822, 414), (806, 424), (795, 434), (765, 440), (740, 445), (690, 448), (632, 443), (618, 450), (592, 446), (577, 436), (577, 420), (560, 410), (546, 398)]
west = [(105, 347), (125, 322), (138, 301), (152, 285), (170, 266), (188, 256), (197, 240), (220, 230), (237, 213), (270, 211), (300, 202), (340, 201), (402, 193), (402, 198), (360, 210), (330, 221), (302, 230), (278, 236), (263, 256), (232, 259), (222, 270), (200, 276), (180, 289), (160, 311), (138, 324), (110, 348)]
east = [(1145, 97), (1175, 115), (1205, 122), (1230, 136), (1262, 146), (1285, 180), (1307, 216), (1319, 250), (1320, 284), (1311, 310), (1309, 332), (1300, 358), (1284, 402), (1262, 414), (1272, 382), (1292, 330), (1301, 292), (1293, 262), (1280, 244), (1264, 228), (1248, 196), (1226, 180), (1200, 158), (1178, 140), (1150, 113)]
polys = [{'label': 'No tower can stand over the rift', 'points': uv(north)}, {'label': 'No tower can stand on the pit', 'points': uv(pit)}]
m = {'name': 'Heart of the Rift, traced from the painting (Dec 28)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': paths[1:], 'riftUv': paths[0][0], 'extraRiftsUv': [p[0] for p in paths[1:]],
     'campUv': paths[0][-1], 'wardenUv': [0.51, 0.8661], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w8l5/map_traced.json', 'w'), indent=1)
json.dump({'w8-l5': {'id': 'w8-l5', 'world': 'w8', 'name': 'Heart of the Rift', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']] + m['extraRiftsUv'], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}}, open('levels_w8l5.json', 'w'), indent=1)
# Tower ground: all rock, minus the open rift, the swirls, the pit, the two wide open cracks, the crystal clusters, the lamp and the crates.
# Thin cracks and loose stones are rock, as on Blackout Hollow.
sw = lambda x: [(x - 48, 65), (x - 32, 32), (x, 22), (x + 32, 32), (x + 48, 65), (x + 40, 98), (x + 14, 116), (x - 18, 116), (x - 40, 98)]
cuts = {'The rift edge': north, 'The pit': pit, 'West swirl': sw(297), 'East swirl': sw(1103), 'The west open crack': west, 'The east open crack': east,
    'Crystals (north-west)': R(4, 62, 94, 164), 'Crystals (north-east)': R(1318, 64, 1400, 136), 'Crystals (south-east)': R(1278, 688, 1400, 782),
    'Camp lamp': [(617, 578), (643, 578), (645, 606), (656, 630), (652, 652), (632, 660), (596, 660), (596, 640), (606, 630), (616, 606)],
    'Crates': [(560, 617), (577, 606), (590, 597), (610, 602), (610, 632), (590, 636), (590, 654), (560, 654)]}
A = json.load(open('../areas.json'))
A['w8-l5'] = {'areas': [{'label': 'Heart of the Rift rock', 'points': uv(R(0, 0, PW, PH))}], 'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
