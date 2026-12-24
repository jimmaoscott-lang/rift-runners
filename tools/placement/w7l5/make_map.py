"""W7-L5 trace step 2 (Dec 24, 2026): writes the traced Keeper Throne map and its tower ground.
- ../../power-plan/step9w7l5/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w7l5.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w7-l5' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 50 px grid.
The sunken floor follows the broken edge (water, the drop and the tilted slabs are no-build)."""
import json
IMG = 'src/assets/images/map_w7_l5_keeper_throne_1798154550000.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
sunk = [(0, 590), (30, 596), (60, 600), (100, 585), (135, 558), (165, 572), (190, 558), (210, 590), (250, 598), (268, 553),
        (285, 598), (300, 625), (330, 640), (370, 650), (385, 672), (400, 690), (440, 705), (465, 725), (478, 745), (470, 782), (0, 782)]
wall = R(0, 0, 1400, 108)
steps = R(533, 100, 872, 166)
polys = [{'label': 'No tower can stand on the sunken floor', 'points': uv(sunk)},
         {'label': 'The north wall', 'points': uv(wall)},
         {'label': 'No tower can stand on the throne steps', 'points': uv(steps)}]
m = {'name': 'Keeper Throne, traced from the painting (Dec 24)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [], 'riftUv': paths[0][0], 'extraRiftsUv': [],
     'campUv': paths[0][-1], 'wardenUv': [0.615, 0.953], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w7l5/map_traced.json', 'w'), indent=1)
json.dump({'w7-l5': {'id': 'w7-l5', 'world': 'w7', 'name': 'Keeper Throne', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w7l5.json', 'w'), indent=1)
# Tower ground: the whole stone floor, minus the wall, the throne steps with their two torches, the sunken floor, the camp
# lamp and the two crates. Cracks, moss, gold lines and the hanging chains' shadows are floor.
cuts = {'The sunken floor': sunk, 'The north wall': wall, 'The throne steps': steps,
    'Camp lamp': [(928, 570), (972, 570), (972, 660), (1006, 690), (1006, 735), (980, 760), (920, 760), (894, 735), (894, 690), (928, 660)],
    'Crate (north)': [(1005, 636), (1052, 618), (1078, 640), (1076, 700), (1030, 712), (1006, 690)],
    'Crate (south)': [(985, 715), (1030, 698), (1064, 722), (1060, 782), (990, 782)]}
A = json.load(open('../areas.json'))
A['w7-l5'] = {'areas': [{'label': 'Keeper Throne floor', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
