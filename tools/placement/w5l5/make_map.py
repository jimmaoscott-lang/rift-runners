"""W5-L5 trace step 2 (Dec 17, 2026): writes the traced Titan Forge map and its tower ground.
- ../../power-plan/step9w5l5/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w5l5.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w5-l5' entry of ../areas.json. Shapes measured on the painting (1400 x 782) in painting pixels."""
import json, math
IMG = 'src/assets/images/map_w5_l5_titan_forge_1797526636604.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
def oval(cx, cy, rx, ry, n=14): return uv([(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)])
paths = json.load(open('fit_paths.json'))
# The forge: anvil and its rock dais, and the white-hot metal pool east of it (inside the first lap). No towers.
polys = [
    {'label': 'Forge: anvil, dais and molten metal', 'points': uv([(638, 318), (785, 318), (800, 332), (895, 330), (902, 365),
        (880, 392), (790, 392), (778, 440), (640, 445)])},
    {'label': 'Lava pool (north-east)', 'points': oval(1177, 180, 88, 66)},
    {'label': 'Lava pool (west)', 'points': oval(162, 515, 90, 66)},
    {'label': 'Lava pool (south-east)', 'points': oval(1186, 560, 96, 66)},
]
m = {
    'name': 'Titan Forge, traced from the painting (Dec 17)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [],
    'riftUv': paths[0][0], 'extraRiftsUv': [],
    'campUv': paths[0][-1], 'wardenUv': [0.14, 0.40], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w5l5/map_traced.json', 'w'), indent=1)
lv = {'id': 'w5-l5', 'world': 'w5', 'name': 'Titan Forge', 'map': IMG, 'paths': [m['pathUv']],
      'river': [], 'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': polys}
json.dump({'w5-l5': lv}, open('levels_w5l5.json', 'w'), indent=1)
cuts = [
    {'label': 'West ash, dead tree and beacon ledge', 'points': uv([(0, 0), (150, 0), (140, 60), (105, 110), (165, 145), (170, 290),
        (110, 305), (140, 345), (260, 410), (250, 432), (150, 442), (80, 468), (40, 520), (0, 520)])},
    {'label': 'East ash, crags, dead trees and rocks', 'points': uv([(1255, 0), (1400, 0), (1400, 782), (1200, 782), (1205, 690),
        (1285, 640), (1290, 560), (1300, 500), (1265, 420), (1270, 330), (1290, 270), (1260, 240), (1270, 150), (1250, 60)])},
]
A = json.load(open('../areas.json'))
A['w5-l5'] = {'areas': [{'label': 'Caldera floor', 'points': [[0, 0], [1, 0], [1, 1], [0, 1]]}], 'cuts': cuts, 'zones': [],
              'roadTol': 36, 'roadReach': 46, 'roadPad': 4}
json.dump(A, open('../areas.json', 'w'))
print('written')
