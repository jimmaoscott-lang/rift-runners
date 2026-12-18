"""W6-L1 trace step 3 (Dec 18, 2026): writes the traced Skyport Docks map and its tower ground.
- ../../power-plan/step9w6l1/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w6l1.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w6-l1' entry of ../areas.json. Shapes in painting pixels (1400 x 782)."""
import json
from shapely.geometry import Polygon, box
from shapely.ops import unary_union, split
from shapely.geometry import LineString
IMG = 'src/assets/images/map_w6_l1_skyport_docks_1797555230096.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
docks = json.load(open('docks.json'))   # [[centre, points]] from docks.py
names = {}
for (cx, cy), pts in docks:
    names[('West dock' if cx < 400 else 'East dock' if cx > 1000 else 'Hub' if cy < 500 else 'South dock')] = pts
# Open sky: everything off the four docks. No tower of any kind (World 6 message "No tower can stand in open sky").
# Built as the frame minus the docks, split down the middle so no piece has a hole.
land = unary_union([Polygon(p).buffer(0) for p in names.values()])
sky = box(0, 0, PW, PH).difference(land)
pieces = []
for g in getattr(sky, 'geoms', [sky]):
    for h in split(g, LineString([(699, -1), (699, PH + 1)])).geoms:
        h = h.simplify(1.5)
        if h.area > 400: pieces.append(h)
polys = [{'label': 'No tower can stand in open sky', 'points': uv(list(h.exterior.coords)[:-1])} for h in pieces]
# The lighthouse (the Anchor's tower) stands on the south dock: no towers on it.
polys.append({'label': 'Lighthouse', 'points': uv([(672, 585), (728, 585), (735, 700), (765, 720), (765, 770), (635, 770), (635, 720), (665, 700)])})
# Bridges: the three rope bridges from post to post. No trail defender here (the Cinder Gate rule).
bridges = [
    {'label': 'West rope bridge', 'points': uv([(205, 258), (585, 352), (585, 414), (205, 314)])},
    {'label': 'East rope bridge', 'points': uv([(818, 360), (1192, 322), (1192, 388), (818, 414)])},
    {'label': 'South bridge', 'points': uv([(676, 404), (724, 404), (724, 592), (676, 592)])},
]
m = {
    'name': 'Skyport Docks, traced from the painting (Dec 18)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': paths[0][-1], 'wardenUv': [0.58, 0.93], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': bridges, 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w6l1/map_traced.json', 'w'), indent=1)
lv = {'id': 'w6-l1', 'world': 'w6', 'name': 'Skyport Docks', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': polys}
json.dump({'w6-l1': lv}, open('levels_w6l1.json', 'w'), indent=1)
# Tower ground: the four dock tops, minus crates, coiled rope and the lighthouse. paintedRoad is off: the plank road and
# the plank deck are too close in colour, and the game keeps every point of a tower base 26 px from the road centre
# line, wider than the painted road (about 25 px across).
cuts = [
    {'label': 'West dock crates and rope (south-west)', 'points': uv([(0, 235), (65, 235), (105, 278), (100, 308), (60, 318), (0, 318)])},
    {'label': 'East dock crates and lantern', 'points': uv([(1300, 340), (1350, 268), (1400, 258), (1400, 402), (1288, 396)])},
    {'label': 'South dock crates and rope', 'points': uv([(470, 573), (588, 573), (588, 610), (545, 648), (470, 648)])},
    {'label': 'Lighthouse', 'points': polys[-1]['points']},
]
zones = [
    {'u': round(240 / PW, 4), 'v': round(30 / PH, 4), 'r': round(40 / PW, 4), 'label': 'Crates (west dock)'},
    {'u': round(1148 / PW, 4), 'v': round(122 / PH, 4), 'r': round(30 / PW, 4), 'label': 'Crate (east dock)'},
    {'u': round(628 / PW, 4), 'v': round(316 / PH, 4), 'r': round(24 / PW, 4), 'label': 'Crate (hub)'},
    {'u': round(892 / PW, 4), 'v': round(742 / PH, 4), 'r': round(32 / PW, 4), 'label': 'Crate and rope (south dock)'},
]
A = json.load(open('../areas.json'))
A['w6-l1'] = {'areas': [{'label': k, 'points': uv(v)} for k, v in names.items()], 'cuts': cuts, 'zones': zones,
              'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
print('written;', len(pieces), 'sky pieces', [len(h.exterior.coords) for h in pieces])
