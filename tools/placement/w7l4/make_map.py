"""W7-L4 trace step 2 (Dec 24, 2026): writes the traced Shifting Sands map and its tower ground.
- ../../power-plan/step9w7l4/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w7l4.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w7-l4' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 50 px grid.
The sunken floor follows the broken edge (water, the drop and the fallen slabs are no-build). The sand pit is the sand and the
loose tilted slabs round it; slabs that are only cracked are floor."""
import json
IMG = 'src/assets/images/map_w7_l4_shifting_sands_1798099627608.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
sunk = [(0, 562), (52, 538), (62, 537), (118, 536), (144, 518), (144, 496), (158, 516), (190, 502), (246, 520), (296, 501),
        (307, 482), (318, 500), (370, 500), (420, 518), (411, 552), (440, 570), (452, 590), (474, 607), (463, 632), (448, 660),
        (452, 676), (486, 710), (478, 736), (462, 768), (460, 782), (0, 782)]
pit = [(666, 450), (690, 415), (705, 405), (718, 408), (770, 388), (784, 402), (798, 412), (838, 410), (852, 402), (866, 412),
       (930, 418), (958, 416), (966, 412), (1008, 400), (1054, 422), (1062, 438), (1070, 462), (1086, 482), (1098, 512),
       (1090, 540), (1100, 572), (1082, 602), (1036, 606), (1020, 605), (950, 610), (942, 620), (934, 612), (886, 606),
       (846, 604), (818, 588), (780, 556), (770, 538), (776, 524), (734, 514), (712, 532), (684, 512), (674, 470)]
fan = [(1056, 91), (1066, 50), (1400, 50), (1400, 91), (1350, 112), (1296, 126), (1220, 126), (1160, 114), (1120, 91)]
wall = [R(0, 0, 183, 91), R(377, 0, 1400, 91)]
door = R(183, 0, 377, 108)
polys = [{'label': 'No tower can stand on the sunken floor', 'points': uv(sunk)},
         {'label': 'No tower can stand on the sand pit', 'points': uv(pit)},
         {'label': 'The north wall', 'points': uv(wall[0])}, {'label': 'The north wall', 'points': uv(wall[1])},
         {'label': 'The north door', 'points': uv(door)}]
m = {'name': 'Shifting Sands, traced from the painting (Dec 24)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': paths[1:], 'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]], 'sharesFirstRift': True,
     'campUv': paths[0][-1], 'wardenUv': [0.70, 0.93], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w7l4/map_traced.json', 'w'), indent=1)
json.dump({'w7-l4': {'id': 'w7-l4', 'world': 'w7', 'name': 'Shifting Sands', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w7l4.json', 'w'), indent=1)
# Tower ground: the whole stone floor, minus the wall, the door, the fallen sand under the wall crack, the sunken floor, the
# sand pit with its loose slabs, two torches, the crates and the camp lamp. Cracks, moss, chains and dust are floor.
cuts = {'The sunken floor': sunk, 'The sand pit': pit, 'The north wall (west)': wall[0], 'The north wall (east)': wall[1],
    'The north door': door, 'Fallen sand (north-east)': fan,
    'Camp lamp': [(848, 570), (892, 570), (892, 664), (924, 690), (924, 735), (900, 757), (842, 757), (819, 735), (819, 690), (848, 664)],
    'Crates (west of the lamp)': [(794, 648), (834, 648), (834, 690), (822, 700), (820, 730), (791, 747), (764, 730), (760, 695), (790, 675)],
    'Torch (west)': R(136, 44, 173, 126), 'Torch (east)': R(390, 44, 427, 126)}
A = json.load(open('../areas.json'))
A['w7-l4'] = {'areas': [{'label': 'Shifting Sands floor', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
