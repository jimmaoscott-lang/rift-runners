"""W7-L2 trace step 2 (Dec 22, 2026): writes the traced Rune Hall map and its tower ground.
- ../../power-plan/step9w7l2/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w7l2.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w7-l2' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 50 px grid.
The sunken floor follows the broken edge: water, the dark hole and the loose slabs between them are all no-build."""
import json
IMG = 'src/assets/images/map_w7_l2_rune_hall_1797982119678.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
sunk = [(0, 624), (55, 625), (130, 622), (170, 618), (178, 603), (200, 590), (222, 592), (248, 576), (262, 584), (305, 562),
        (313, 538), (340, 527), (348, 544), (358, 556), (385, 540), (405, 531), (418, 544), (428, 564), (442, 574), (470, 572),
        (480, 566), (490, 576), (520, 583), (531, 582), (525, 600), (518, 620), (528, 640), (520, 656), (514, 678), (508, 712),
        (497, 720), (495, 782), (0, 782)]
stones = {'north-west': R(108, 82, 174, 168), 'north-east': R(949, 76, 1012, 161), 'east': R(1230, 186, 1293, 270),
          'south-east': R(1229, 451, 1293, 535), 'west': R(136, 403, 200, 488), 'west loop': R(445, 349, 508, 434),
          'east loop': R(893, 356, 956, 441)}
wallW, wallE = R(0, 0, 487, 66), R(688, 0, 1400, 66)
doorN = R(487, 0, 688, 120)
doorW = [(0, 193), (50, 194), (64, 210), (75, 292), (64, 322), (50, 322), (40, 396), (38, 440), (0, 440)]
polys = [{'label': 'No tower can stand on the sunken floor', 'points': uv(sunk)}]
polys += [{'label': 'No tower can stand on a rune stone', 'points': uv(p)} for p in stones.values()]
polys += [{'label': 'The north wall', 'points': uv(wallW)}, {'label': 'The north wall', 'points': uv(wallE)},
          {'label': 'The north door', 'points': uv(doorN)}, {'label': 'The west door', 'points': uv(doorW)}]
m = {'name': 'Rune Hall, traced from the painting (Dec 22)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [paths[1]], 'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
     'campUv': paths[0][-1], 'wardenUv': [0.52, 0.93], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w7l2/map_traced.json', 'w'), indent=1)
json.dump({'w7-l2': {'id': 'w7-l2', 'world': 'w7', 'name': 'Rune Hall', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']] + m['extraRiftsUv'], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w7l2.json', 'w'), indent=1)
# Tower ground: the whole stone floor, minus the doors and wall, the sunken floor, the seven rune stones, the torches, the
# crates and the lighthouse. The faint floor carvings, moss and pebbles are floor. No puddles on this map.
cuts = {'The sunken floor': sunk, 'The north wall (west)': wallW, 'The north wall (east)': wallE, 'The north door': doorN, 'The west door': doorW,
    **{f'Rune stone ({k})': p for k, p in stones.items()},
    'Lighthouse': [(822, 546), (863, 546), (863, 650), (895, 672), (895, 733), (791, 733), (791, 672), (822, 650)],
    'Crates (west of the lighthouse)': R(727, 612, 796, 673),
    'Torch (north door, west)': R(451, 28, 487, 111), 'Torch (north door, east)': R(692, 28, 729, 111),
    'Torch (west door, north)': R(71, 168, 104, 247), 'Torch (west door, south)': R(42, 385, 78, 464)}
A = json.load(open('../areas.json'))
A['w7-l2'] = {'areas': [{'label': 'Rune Hall floor', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
