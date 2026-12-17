"""W5-L4 trace step 2 (Dec 17, 2026): writes the traced Charger Ridge map and its tower ground.
- ../../power-plan/step9w5l4/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=).
- levels_w5l4.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w5-l4' entry of ../areas.json. Shapes measured on the painting (1400 x 782) in painting pixels."""
import json
IMG = 'src/assets/images/map_w5_l4_charger_ridge_1797475931697.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
GORGE = [(588, 0), (812, 0), (800, 100), (792, 250), (770, 400), (742, 470), (700, 528), (658, 470), (630, 400), (608, 250), (600, 100)]
gorge = {'label': 'gorge', 'points': uv(GORGE)}
m = {
    'name': 'Charger Ridge, traced from the painting (Dec 17)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': paths[0][-1], 'wardenUv': [0.42, 0.86], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': [gorge], 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w5l4/map_traced.json', 'w'), indent=1)
lv = {'id': 'w5-l4', 'world': 'w5', 'name': 'Charger Ridge', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': [gorge]}
json.dump({'w5-l4': lv}, open('levels_w5l4.json', 'w'), indent=1)
cuts = [
    {'label': 'Gorge and its cliffs', 'points': uv(GORGE)},
    {'label': 'West crags and dead trees', 'points': uv([(0, 0), (70, 0), (115, 70), (115, 175), (70, 235), (105, 300),
        (115, 390), (75, 470), (30, 500), (0, 500)])},
    {'label': 'East crags and dead trees', 'points': uv([(1225, 0), (1400, 0), (1400, 782), (1195, 782), (1205, 705),
        (1280, 640), (1295, 560), (1345, 470), (1295, 400), (1290, 300), (1300, 200), (1255, 140), (1235, 60)])},
    {'label': 'West rift crags', 'points': uv([(272, 8), (440, 8), (445, 128), (272, 128)])},
    {'label': 'East rift crags', 'points': uv([(960, 8), (1128, 8), (1128, 128), (955, 128)])},
    {'label': 'Flare and its outcrop', 'points': uv([(560, 695), (640, 640), (760, 640), (840, 695), (880, 782), (520, 782)])},
]
A = json.load(open('../areas.json'))
A['w5-l4'] = {'areas': [{'label': 'Ridge rock', 'points': [[0, 0], [1, 0], [1, 1], [0, 1]]}], 'cuts': cuts, 'zones': [],
              'roadTol': 36, 'roadReach': 46, 'roadPad': 4}
json.dump(A, open('../areas.json', 'w'))
print('written')
