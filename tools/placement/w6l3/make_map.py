"""W6-L3 trace step 2 (Dec 20, 2026): writes the traced Cloud Deck map and its tower ground.
- ../../power-plan/step9w6l3/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w6l3.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w6-l3' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 20 px
  grid, guided by the sky colour mask (blue sky and white cloud). Each hole takes in the beams seen through it and the
  broken plank stubs on its rim. The white cloud wisps drifting over the deck, and the blue-grey steel plates the colour
  mask also caught, are deck and stay buildable."""
import json
IMG = 'src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
SKY = 'No tower can stand in open sky'
holes = {
    'the well': [(478, 202), (600, 200), (720, 200), (850, 202), (852, 300), (846, 420), (842, 470), (700, 472),
                 (560, 472), (490, 470), (478, 420), (476, 300)],
    'the broken corner': [(1045, 0), (1400, 0), (1400, 250), (1385, 282), (1330, 285), (1316, 340), (1296, 300),
                          (1240, 280), (1180, 276), (1120, 282), (1080, 286), (1062, 255), (1050, 200), (1045, 100)],
    'the low corner': [(0, 628), (60, 636), (200, 642), (300, 640), (370, 640), (455, 645), (470, 700), (478, 782),
                       (0, 782)],
}
polys = [{'label': SKY, 'points': uv(p)} for p in holes.values()]
# The beacon (the Anchor's lamp mast) stands on the deck: no towers on it.
beacon = [(890, 612), (950, 612), (960, 690), (965, 735), (940, 748), (890, 745), (884, 690)]
polys.append({'label': 'Beacon', 'points': uv(beacon)})
m = {
    'name': 'Cloud Deck, traced from the painting (Dec 20)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': paths[0][-1], 'wardenUv': [0.59, 0.88], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w6l3/map_traced.json', 'w'), indent=1)
lv = {'id': 'w6-l3', 'world': 'w6', 'name': 'Cloud Deck', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': polys}
json.dump({'w6-l3': lv}, open('levels_w6l3.json', 'w'), indent=1)
# Tower ground: the whole deck (planks and steel plates), minus the three holes, the beacon, and the crates, sacks,
# barrels, rope, rails and hooks along the edges. paintedRoad is off, as on Skyport Docks and Hangar Nine (plank road on
# plank deck); the game keeps every point of a tower base 26 px from the road centre line.
R = lambda x0, y0, x1, y1: uv([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
cuts = [{'label': 'Open sky: ' + k, 'points': uv(p)} for k, p in holes.items()] + [
    {'label': 'Beacon', 'points': uv(beacon)},
    {'label': 'Crates, rope and barrel (north-west)', 'points': uv([(40, 0), (195, 0), (195, 45), (160, 58), (60, 72), (40, 60)])},
    {'label': 'Hook rail (north, west)', 'points': R(340, 0, 505, 30)},
    {'label': 'Hook rail (north, east)', 'points': R(575, 0, 690, 30)},
    {'label': 'Sack and crates (north)', 'points': R(730, 0, 865, 48)},
    {'label': 'Rail (west wall, north)', 'points': R(0, 180, 28, 250)},
    {'label': 'Rail (west wall, south)', 'points': R(0, 375, 20, 620)},
    {'label': 'Crates and rope (west wall)', 'points': R(15, 420, 85, 525)},
    {'label': 'Bollard (west)', 'points': R(25, 570, 58, 608)},
    {'label': 'Crate, sack and bollard (east wall)', 'points': R(1340, 295, 1400, 460)},
    {'label': 'Pipe, rope and crate (south-east)', 'points': R(1325, 570, 1400, 782)},
    {'label': 'Bollard and crates (south)', 'points': R(495, 725, 640, 782)},
    {'label': 'Sack (south)', 'points': R(685, 740, 805, 782)},
    {'label': 'Sack and crates (south-east)', 'points': R(1075, 740, 1305, 782)},
]
A = json.load(open('../areas.json'))
A['w6-l3'] = {'areas': [{'label': 'Deck', 'points': uv([(0, 0), (PW, 0), (PW, PH), (0, PH)])}], 'cuts': cuts,
              'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
print('written')
