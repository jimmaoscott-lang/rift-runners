"""W5-L2 trace step 3 (Dec 15, 2026): writes the traced Lava Steps map.
- ../../power-plan/step9w5l2/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w5l2.json: the same map in dump_levels.mts form, for compile.py, render.py and spot_check.py.
Shapes below were measured on the painting (1400 x 782) in painting pixels."""
import json
IMG = 'src/assets/images/map_w5_l2_lava_steps_1797363845398.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
path = json.load(open('fit_paths.json'))[0]
lava = [
    {'label': 'Lava fall', 'points': uv([(724, 0), (766, 0), (772, 120), (790, 205), (805, 255), (835, 300), (872, 345), (900, 378),
                                          (872, 398), (842, 372), (806, 330), (782, 290), (764, 245), (750, 185), (732, 100)])},
    {'label': 'Lava pool and its crust', 'points': uv([(850, 395), (870, 362), (920, 352), (1000, 360), (1035, 385), (1035, 430),
                                                        (1010, 465), (960, 480), (905, 472), (865, 450), (848, 420)])},
]
bridges = [{'label': 'Bridge over the lava fall', 'points': uv([(752, 222), (858, 222), (858, 292), (752, 292)])}]
m = {
    'name': 'Lava Steps, traced from the painting (Dec 15)',
    'backdropImage': '/' + IMG,
    'pathUv': path, 'riftUv': path[0], 'campUv': [0.5, 0.86], 'wardenUv': [0.42, 0.8], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': lava, 'bridgePolys': bridges, 'waterPolys': [], 'extraPathsUv': [], 'extraRiftsUv': [],
}
json.dump(m, open('../../power-plan/step9w5l2/map_traced.json', 'w'), indent=1)
lv = {'id': 'w5-l2', 'world': 'w5', 'name': 'Lava Steps', 'map': IMG, 'paths': [m['pathUv']], 'river': [],
      'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': lava}
json.dump({'w5-l2': lv}, open('levels_w5l2.json', 'w'), indent=1)
print('written')
