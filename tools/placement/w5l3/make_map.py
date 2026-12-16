"""W5-L3 trace step 2 (Dec 16, 2026): writes the traced Obsidian Hall map and its tower ground.
- ../../power-plan/step9w5l3/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w5l3.json: the same map in dump_levels.mts form, for compile.py, render.py and spot_check.py.
- the 'w5-l3' entry of ../areas.json (open ground, cuts, rock spots, painted-road settings).
Every shape was measured on the painting (1400 x 782) in painting pixels."""
import json, math
IMG = 'src/assets/images/map_w5_l3_obsidian_hall_1797435344191.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
# The eight obsidian pillars (cap and base about 50 px across), as sketched; no towers on them.
PILLARS = [(700, 152), (367, 308), (1033, 309), (615, 435), (785, 435), (1033, 431), (367, 548), (589, 551)]
R = 28
def circle(x, y, r=R, n=12): return uv([(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)])
pillars = [{'label': 'Obsidian pillar', 'points': circle(x, y)} for x, y in PILLARS]
m = {
    'name': 'Obsidian Hall, traced from the painting (Dec 16)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': [0.505, 0.79], 'wardenUv': [0.42, 0.84], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': pillars, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w5l3/map_traced.json', 'w'), indent=1)
lv = {'id': 'w5-l3', 'world': 'w5', 'name': 'Obsidian Hall', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': pillars}
json.dump({'w5-l3': lv}, open('levels_w5l3.json', 'w'), indent=1)
cuts = [
    {'label': 'West crags, rift and broken wall', 'points': uv([(0, 0), (245, 0), (242, 140), (200, 145), (160, 152), (118, 178), (112, 300),
        (140, 332), (128, 382), (98, 420), (62, 468), (82, 560), (92, 640), (72, 700), (62, 782), (0, 782)])},
    {'label': 'Top wall and ash', 'points': uv([(245, 0), (1165, 0), (1165, 36), (245, 36)])},
    {'label': 'East crags, rift, broken wall and rocks', 'points': uv([(1165, 0), (1400, 0), (1400, 782), (1340, 782), (1340, 700),
        (1300, 645), (1222, 602), (1185, 560), (1240, 522), (1330, 470), (1302, 410), (1290, 320), (1302, 250), (1302, 160),
        (1212, 150), (1207, 40), (1165, 36)])},
    {'label': 'Obsidian Throne and dais', 'points': uv([(652, 540), (758, 540), (762, 638), (802, 690), (812, 765), (598, 765),
        (608, 690), (648, 638)])},
    {'label': 'Fallen pillar (west)', 'points': uv([(298, 185), (322, 168), (390, 214), (378, 240), (360, 242)])},
    {'label': 'Fallen pillar (east)', 'points': uv([(1200, 330), (1265, 282), (1290, 298), (1288, 318), (1222, 356)])},
]
zones = [{'u': round(x / PW, 4), 'v': round(y / PH, 4), 'r': round(R / PW, 4), 'label': 'Obsidian pillar'} for x, y in PILLARS]
zones += [{'u': round(970 / PW, 4), 'v': round(640 / PH, 4), 'r': 0.021, 'label': 'Rocks'},
          {'u': round(960 / PW, 4), 'v': round(735 / PH, 4), 'r': 0.021, 'label': 'Rocks'}]
A = json.load(open('../areas.json'))
A['w5-l3'] = {'areas': [{'label': 'Hall floor', 'points': [[0, 0], [1, 0], [1, 1], [0, 1]]}], 'cuts': cuts, 'zones': zones,
              'roadTol': 36, 'roadReach': 46, 'roadPad': 4}
json.dump(A, open('../areas.json', 'w'))
print('written')
