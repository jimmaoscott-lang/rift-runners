"""W7-L3 trace step 2 (Dec 23, 2026): writes the traced Gilded Crypt map and its tower ground.
- ../../power-plan/step9w7l3/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w7l3.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w7-l3' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on crops with a 50 px grid.
The sunken floor follows the broken edge: water, the dark hole and the loose slabs between them are all no-build."""
import json
IMG = 'src/assets/images/map_w7_l3_gilded_crypt_1798047647733.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
sunk = [(0, 632), (52, 632), (56, 626), (130, 628), (168, 630), (172, 612), (200, 590), (220, 597), (250, 578), (262, 588),
        (308, 562), (313, 540), (341, 526), (348, 541), (359, 562), (385, 540), (406, 531), (424, 546), (427, 567), (440, 576),
        (470, 573), (479, 564), (490, 578), (515, 586), (529, 581), (522, 605), (519, 625), (528, 632), (523, 647), (528, 660),
        (511, 688), (508, 714), (497, 722), (495, 782), (0, 782)]
statues = {'west loop': R(337, 146, 400, 276), 'west': R(136, 365, 200, 494), 'centre': R(727, 410, 791, 539),
           'east loop': R(1035, 151, 1099, 280), 'east': R(1231, 417, 1296, 546)}
wallW, wallE = R(0, 0, 610, 66), R(755, 0, 1400, 66)
doorN = R(610, 0, 755, 121)
doorW = [(0, 193), (50, 194), (62, 210), (75, 292), (64, 322), (50, 322), (42, 396), (38, 440), (0, 440)]
doorE = [(1400, 193), (1352, 194), (1337, 210), (1325, 292), (1337, 322), (1350, 322), (1360, 396), (1362, 440), (1400, 440)]
polys = [{'label': 'No tower can stand on the sunken floor', 'points': uv(sunk)}]
polys += [{'label': 'No tower can stand on a gold statue', 'points': uv(p)} for p in statues.values()]
polys += [{'label': 'The north wall', 'points': uv(wallW)}, {'label': 'The north wall', 'points': uv(wallE)},
          {'label': 'The north door', 'points': uv(doorN)}, {'label': 'The west door', 'points': uv(doorW)},
          {'label': 'The east door', 'points': uv(doorE)}]
m = {'name': 'Gilded Crypt, traced from the painting (Dec 23)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': paths[1:], 'riftUv': paths[0][0], 'extraRiftsUv': [p[0] for p in paths[1:]],
     'campUv': paths[0][-1], 'wardenUv': [0.52, 0.93], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w7l3/map_traced.json', 'w'), indent=1)
json.dump({'w7-l3': {'id': 'w7-l3', 'world': 'w7', 'name': 'Gilded Crypt', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']] + m['extraRiftsUv'], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w7l3.json', 'w'), indent=1)
# Tower ground: the whole stone floor, minus the doors and wall, the sunken floor, the five gold statues, the torches, the
# crates, the lighthouse and the three big loose rocks. Cracks, moss, gold trim, chains and pebbles are floor.
cuts = {'The sunken floor': sunk, 'The north wall (west)': wallW, 'The north wall (east)': wallE, 'The north door': doorN,
    'The west door': doorW, 'The east door': doorE,
    **{f'Gold statue ({k})': p for k, p in statues.items()},
    'Lighthouse': [(822, 546), (863, 546), (863, 650), (895, 672), (895, 733), (791, 733), (791, 672), (822, 650)],
    'Crates (west of the lighthouse)': R(727, 612, 796, 673),
    'Torch (north door, west)': R(553, 46, 589, 126), 'Torch (north door, east)': R(775, 46, 812, 126),
    'Torch (west door, north)': R(70, 168, 104, 247), 'Torch (west door, south)': R(43, 385, 78, 464),
    'Torch (east door, north)': R(1296, 170, 1332, 248), 'Torch (east door, south)': R(1322, 390, 1358, 464),
    'Rock (north-west)': R(72, 78, 105, 104), 'Rock (north-east)': R(1351, 109, 1379, 134), 'Rock (east edge)': R(1373, 507, 1400, 567)}
A = json.load(open('../areas.json'))
A['w7-l3'] = {'areas': [{'label': 'Gilded Crypt floor', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
