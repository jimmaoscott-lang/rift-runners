"""W6-L4 trace step 2 (Dec 20, 2026): writes the traced Storm Gantry map and its tower ground.
- ../../power-plan/step9w6l4/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w6l4.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w6-l4' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 20 px
  grid, guided by the sky colour mask (blue sky and white cloud). Each hole takes in the beams seen through it and the
  broken plank stubs on its rim. The white cloud wisps drifting over the deck, and the blue-grey steel plates the colour
  mask also caught, are deck and stay buildable."""
import json
IMG = 'src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
SKY = 'No tower can stand in open sky'
holes = {
    'the north-west corner': [(0, 0), (350, 0), (352, 60), (362, 180), (360, 264), (330, 270), (250, 274), (160, 277),
                              (100, 270), (40, 264), (0, 264)],
    'the north-east corner': [(1062, 0), (1400, 0), (1400, 277), (1340, 272), (1260, 284), (1180, 270), (1120, 287),
                              (1068, 264), (1058, 200), (1066, 120)],
    'the low corner': [(0, 624), (60, 640), (120, 632), (200, 626), (260, 640), (330, 632), (400, 642), (430, 630),
                       (472, 640), (474, 700), (484, 782), (0, 782)],
}
polys = [{'label': SKY, 'points': uv(p)} for p in holes.values()]
# The storm rod (the Anchor) stands on the deck: no towers on its base or mast. The mast crosses the lower road run.
beacon = [(900, 560), (950, 560), (952, 680), (968, 690), (970, 745), (880, 745), (882, 690), (898, 680)]
polys.append({'label': 'Storm rod', 'points': uv(beacon)})
m = {
    'name': 'Storm Gantry, traced from the painting (Dec 20)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [paths[1]],
    'riftUv': paths[0][0], 'extraRiftsUv': [paths[1][0]],
    'campUv': paths[0][-1], 'wardenUv': [0.56, 0.93], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w6l4/map_traced.json', 'w'), indent=1)
lv = {'id': 'w6-l4', 'world': 'w6', 'name': 'Storm Gantry', 'map': IMG, 'paths': [m['pathUv'], m['extraPathsUv'][0]],
      'river': [], 'rifts': [m['riftUv'], m['extraRiftsUv'][0]], 'camp': m['campUv'], 'warden': m['wardenUv'],
      'zones': [], 'polys': polys}
json.dump({'w6-l4': lv}, open('levels_w6l4.json', 'w'), indent=1)
# Tower ground: the whole deck (planks and steel plates), minus the three holes, the beacon, and the crates, sacks,
# barrels, rope, rails and hooks along the edges. paintedRoad is off, as on Skyport Docks and Hangar Nine (plank road on
# plank deck); the game keeps every point of a tower base 26 px from the road centre line.
R = lambda x0, y0, x1, y1: uv([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
cuts = [{'label': 'Open sky: ' + k, 'points': uv(p)} for k, p in holes.items()] + [
    {'label': 'Storm rod', 'points': uv(beacon)},
    {'label': 'Hook rails (north)', 'points': R(575, 0, 860, 32)},
    {'label': 'Rope coil (west wall)', 'points': R(0, 290, 75, 355)},
    {'label': 'Rail (west wall)', 'points': R(0, 370, 22, 620)},
    {'label': 'Crates (west wall)', 'points': R(15, 420, 85, 525)},
    {'label': 'Bollard (west)', 'points': R(20, 565, 60, 610)},
    {'label': 'Barrel, sack and bollard (east wall)', 'points': R(1315, 295, 1400, 460)},
    {'label': 'Rail and crate (east wall, south)', 'points': R(1350, 570, 1400, 650)},
    {'label': 'Rope coil and crates (south-east)', 'points': R(1215, 665, 1400, 782)},
    {'label': 'Bollard and winch (south)', 'points': R(495, 685, 680, 782)},
    {'label': 'Rail (south)', 'points': R(680, 762, 1215, 782)},
]
A = json.load(open('../areas.json'))
A['w6-l4'] = {'areas': [{'label': 'Deck', 'points': uv([(0, 0), (PW, 0), (PW, PH), (0, PH)])}], 'cuts': cuts,
              'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
print('written')
