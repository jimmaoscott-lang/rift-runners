"""W6-L2 trace step 2 (Dec 19, 2026): writes the traced Hangar Nine map and its tower ground.
- ../../power-plan/step9w6l2/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w6l2.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w6-l2' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 20 px
  grid, guided by the sky colour mask (blue sky and white cloud). Each pit takes in the dark beams seen through it and
  the broken plank stubs on its rim: a tower may not stand on a broken plank over open sky."""
import json
IMG = 'src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
SKY = 'No tower can stand in open sky'
pits = {
    'hangar mouth': [(545, 0), (862, 0), (864, 120), (860, 282), (805, 300), (740, 292), (700, 286), (640, 300),
                     (598, 296), (545, 296), (538, 200), (540, 100)],
    'west launch shaft': [(72, 178), (352, 178), (360, 300), (356, 440), (300, 452), (240, 472), (170, 472),
                          (110, 446), (78, 424), (70, 300)],
    'east launch shaft': [(1036, 240), (1326, 240), (1328, 300), (1322, 446), (1272, 464), (1180, 458),
                          (1110, 452), (1056, 448), (1034, 380)],
}
polys = [{'label': SKY, 'points': uv(p)} for p in pits.values()]
# The radar post (the Anchor's tower) stands on the floor: no towers on it.
post = [(676, 600), (756, 600), (758, 640), (775, 690), (775, 720), (758, 730), (758, 782), (672, 782), (672, 640)]
polys.append({'label': 'Radar post', 'points': uv(post)})
m = {
    'name': 'Hangar Nine, traced from the painting (Dec 19)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': paths[0][-1], 'wardenUv': [0.44, 0.94], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w6l2/map_traced.json', 'w'), indent=1)
lv = {'id': 'w6-l2', 'world': 'w6', 'name': 'Hangar Nine', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': polys}
json.dump({'w6-l2': lv}, open('levels_w6l2.json', 'w'), indent=1)
# Tower ground: the whole hangar floor (planks and steel plates), minus the pits, the radar post, and the crates,
# barrels, rope and tool rack along the walls. paintedRoad is off: the plank road and the plank floor are too close in
# colour for the colour test, and the game keeps every point of a tower base 26 px from the road centre line, wider than
# the painted road (about 45 px across here, so a base edge can touch the road's rim; same rule as every free map).
cuts = [{'label': 'Open sky: ' + k, 'points': uv(p)} for k, p in pits.items()] + [
    {'label': 'Radar post', 'points': uv(post)},
    {'label': 'Crates, rack and barrel (north-west)', 'points': uv([(110, 0), (305, 0), (305, 50), (250, 80), (170, 80), (110, 70)])},
    {'label': 'Crates and rope (west wall)', 'points': uv([(0, 238), (58, 238), (60, 380), (48, 410), (0, 412)])},
    {'label': 'Crates and barrel (north-east)', 'points': uv([(1150, 0), (1290, 0), (1290, 100), (1150, 70)])},
    {'label': 'Barrels and rope (east wall)', 'points': uv([(1330, 255), (1400, 255), (1400, 405), (1325, 400)])},
    {'label': 'Crates and barrel (south-east)', 'points': uv([(1255, 495), (1385, 495), (1385, 595), (1255, 595)])},
    {'label': 'Barrel and rope (south-east corner)', 'points': uv([(1270, 705), (1400, 705), (1400, 782), (1270, 782)])},
]
A = json.load(open('../areas.json'))
A['w6-l2'] = {'areas': [{'label': 'Hangar floor', 'points': uv([(0, 0), (PW, 0), (PW, PH), (0, PH)])}], 'cuts': cuts,
              'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
print('written')
