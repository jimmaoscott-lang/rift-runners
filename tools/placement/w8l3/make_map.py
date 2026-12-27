"""W8-L3 trace step 2 (Dec 27, 2026): writes the traced Hydra Pools map and its tower ground.
- ../../power-plan/step9w8l3/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w8l3.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w8-l3' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 3x and 4x crops with a 25 px grid.
The pool shape is the water plus its broken stone rim. Along the north shore the rim's outer edge is traced (y 278 to 300).
Everywhere else the rim runs to the road, so the shape follows the road's centre line there (the road itself is closed to towers anyway)."""
import json
IMG = 'src/assets/images/map_w8_l3_hydra_pools_1798349751704.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
north = R(0, 0, 1400, 80)
pool = [(490, 290), (520, 280), (560, 277), (640, 279), (700, 277), (760, 280), (800, 287), (830, 291), (870, 295), (905, 295),
        (940, 298), (980, 293), (1012, 335), (1019, 380), (1001, 427), (944, 471), (878, 499), (801, 515), (730, 524), (652, 526),
        (580, 526), (508, 521), (431, 507), (361, 491), (289, 461), (243, 406), (264, 342), (326, 305), (402, 288), (473, 272)]
polys = [{'label': 'No tower can stand over the rift', 'points': uv(north)},
         {'label': 'No tower can stand in the pool', 'points': uv(pool)}]
m = {'name': 'Hydra Pools, traced from the painting (Dec 27)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [], 'riftUv': paths[0][0], 'extraRiftsUv': [],
     'campUv': paths[0][-1], 'wardenUv': [0.88, 0.83], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w8l3/map_traced.json', 'w'), indent=1)
json.dump({'w8-l3': {'id': 'w8-l3', 'world': 'w8', 'name': 'Hydra Pools', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w8l3.json', 'w'), indent=1)
# Tower ground: the whole rock shelf, minus the open rift along the top edge, the swirl, the pool and its stone rim, the four
# crystal clusters, the lamp and the two crates. Cracks and loose stones are rock.
cuts = {'The rift edge': north, 'The pool and its stone rim': pool,
    'Swirl': [(441, 65), (460, 20), (505, 2), (550, 20), (569, 65), (556, 108), (530, 130), (480, 130), (454, 108)],
    'Crystals (north-west)': R(18, 76, 106, 158), 'Crystals (west)': R(10, 390, 76, 472),
    'Crystals (north-east)': R(1268, 86, 1382, 192), 'Crystals (south-east)': R(1292, 668, 1400, 782),
    'Camp lamp': [(1086, 476), (1126, 476), (1130, 540), (1148, 560), (1148, 596), (1126, 614), (1088, 614), (1066, 596), (1066, 560), (1086, 540)],
    'Crates': [(1128, 540), (1160, 536), (1182, 575), (1182, 600), (1160, 612), (1140, 600), (1128, 575)]}
A = json.load(open('../areas.json'))
A['w8-l3'] = {'areas': [{'label': 'Hydra Pools rock', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
