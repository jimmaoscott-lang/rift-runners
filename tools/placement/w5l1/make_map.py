"""W5-L1 trace step 3 (Dec 15, 2026): writes the traced Cinder Gate map.
- ../../power-plan/step9w5l1/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w5l1.json: the same map in dump_levels.mts form, for compile.py, render.py and spot_check.py."""
import json
IMG = 'src/assets/images/map_w5_l1_cinder_gate_1797305116088.jpg'
PW, PH = 1400, 782   # painting size; shapes below were measured on it in painting pixels
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
# Lava: each crossing sits in a lava pool; the pool shows as four crusted lava pockets around the platform.
# One no-build shape per pool covers the pockets, platform and bridges (lava pockets measured on the painting).
lava = [
    {'label': 'Upper lava pool', 'points': uv([(700, 188), (742, 214), (798, 262), (742, 316), (700, 340), (658, 316), (602, 262), (658, 214)])},
    {'label': 'Lower lava pool', 'points': uv([(700, 396), (742, 420), (798, 467), (742, 518), (700, 542), (658, 518), (602, 467), (658, 420)])},
]
# Bridges: the platform plus the four short stone bridges, out to where the pale road starts again. No trail defender here.
bridges = [
    {'label': 'Upper crossing bridges', 'points': uv([(625, 212), (775, 212), (775, 322), (625, 322)])},
    {'label': 'Lower crossing bridges', 'points': uv([(625, 400), (775, 400), (775, 530), (625, 530)])},
]
m = {
    'name': 'Cinder Gate, traced from the painting (Dec 15)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': [0.5, 0.86], 'wardenUv': [0.5, 0.72], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': lava, 'bridgePolys': bridges, 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w5l1/map_traced.json', 'w'), indent=1)
lv = {'id': 'w5-l1', 'world': 'w5', 'name': 'Cinder Gate', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': lava}
json.dump({'w5-l1': lv}, open('levels_w5l1.json', 'w'), indent=1)
print('written')
