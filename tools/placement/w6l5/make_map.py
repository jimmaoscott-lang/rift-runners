"""W6-L5 trace step 2 (Dec 22, 2026): writes the traced Overlord Spire map and its tower ground.
- ../../power-plan/step9w6l5/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w6l5.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w6-l5' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 50 px
  grid. Each open sky shape takes in the broken stones, beams, wood wall and low parapets on its rim, and the bits of
  ruined floor on the far side of the drop (no road or tower reaches them)."""
import json
IMG = 'src/assets/images/map_w6_l5_overlord_spire_1797947591203.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
paths = json.load(open('fit_paths.json'))
SKY = 'No tower can stand in open sky'
holes = {
    'the west flank': [(0, 0), (438, 0), (420, 20), (450, 38), (482, 48), (468, 62), (490, 76), (452, 92), (425, 102),
                       (402, 128), (370, 136), (348, 158), (334, 172), (332, 200), (326, 250), (312, 296), (298, 325),
                       (290, 350), (296, 372), (306, 385), (300, 405), (318, 428), (298, 450), (268, 458), (258, 475),
                       (244, 480), (242, 495), (215, 575), (196, 652), (0, 652)],
    'the east flank': [(1000, 0), (1400, 0), (1400, 654), (1190, 654), (1168, 570), (1140, 478), (1128, 478),
                       (1122, 455), (1110, 430), (1102, 400), (1098, 365), (1094, 340), (1086, 310), (1072, 280),
                       (1052, 248), (1060, 200), (1050, 155), (1030, 115), (1016, 60)],
}
spire = [(502, 0), (504, 92), (580, 138), (614, 150), (628, 134), (772, 134), (786, 150), (820, 142), (896, 94),
         (898, 60), (890, 0)]
beacon = [(684, 505), (716, 505), (725, 530), (722, 562), (716, 582), (736, 605), (736, 630), (718, 648), (682, 648),
          (664, 630), (664, 605), (684, 582), (678, 562), (675, 530)]
polys = [{'label': SKY, 'points': uv(p)} for p in holes.values()]
polys += [{'label': 'The spire', 'points': uv(spire)}, {'label': 'Signal beacon', 'points': uv(beacon)}]
m = {
    'name': 'Overlord Spire, traced from the painting (Dec 22)',
    'backdropImage': '/' + IMG,
    'pathUv': paths[0], 'extraPathsUv': [],
    'riftUv': paths[0][0], 'extraRiftsUv': [],
    'campUv': paths[0][-1], 'wardenUv': [0.59, 0.77], 'riverUv': [],
    'noBuildZones': [], 'noBuildPolys': polys, 'bridgePolys': [], 'waterPolys': [],
}
json.dump(m, open('../../power-plan/step9w6l5/map_traced.json', 'w'), indent=1)
lv = {'id': 'w6-l5', 'world': 'w6', 'name': 'Overlord Spire', 'map': IMG, 'paths': [m['pathUv']],
      'river': [], 'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}
json.dump({'w6-l5': lv}, open('levels_w6l5.json', 'w'), indent=1)
# Tower ground: the whole fortress floor (stone and steel plates), minus the sky, the spire, the beacon, the low wall and
# steps under each terrace railing, and the props. The railings are drawn standing up: the floor behind them runs to the
# foot of the posts (y 213, 347, 495), so a tower may stand right behind a railing and cover a piece of it. Cutting the
# whole railing drawing (y 196, 328, 476) left 552 spots and almost no ground on the middle terraces. paintedRoad is off, as on the other World 6 maps (stone road on
# stone floor); the game keeps every point of a tower base 26 px from the road centre line.
R = lambda x0, y0, x1, y1: uv([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
cuts = [{'label': 'Open sky: ' + k, 'points': uv(p)} for k, p in holes.items()] + [
    {'label': 'The spire', 'points': uv(spire)},
    {'label': 'Signal beacon', 'points': uv(beacon)},
    {'label': 'Terrace edge and step (terrace 1)', 'points': R(326, 213, 1060, 229)},
    {'label': 'Terrace edge and step (terrace 2)', 'points': R(288, 347, 1100, 368)},
    {'label': 'Terrace edge (terrace 3, west)', 'points': R(242, 495, 633, 505)},
    {'label': 'Terrace edge (terrace 3, east)', 'points': R(767, 495, 1140, 505)},
    {'label': 'Crates (terrace 1, east)', 'points': R(986, 168, 1044, 200)},
    {'label': 'Bollard (terrace 2, west)', 'points': R(318, 306, 368, 330)},
    {'label': 'Crates (terrace 3, east)', 'points': R(1052, 360, 1102, 394)},
    {'label': 'Vents (west)', 'points': R(219, 577, 340, 624)},
    {'label': 'Cables (west)', 'points': uv([(226, 622), (322, 622), (320, 665), (300, 690), (0, 690), (0, 650), (196, 650)])},
    {'label': 'Vents (east)', 'points': R(1052, 538, 1138, 605)},
    {'label': 'Bollard and valve box (east)', 'points': R(1084, 508, 1160, 562)},
    {'label': 'Cables (east)', 'points': uv([(1078, 603), (1136, 603), (1148, 645), (1190, 652), (1400, 652), (1400, 690), (1140, 690), (1100, 672), (1084, 640)])},
    {'label': 'Sack, bollard and crates (south-west)', 'points': uv([(0, 640), (48, 650), (60, 742), (150, 742), (150, 782), (0, 782)])},
    {'label': 'Crates (south-east)', 'points': uv([(1360, 695), (1400, 695), (1400, 782), (1296, 782), (1296, 748), (1336, 740)])},
]
A = json.load(open('../areas.json'))
A['w6-l5'] = {'areas': [{'label': 'Fortress floor', 'points': uv([(0, 0), (PW, 0), (PW, PH), (0, PH)])}], 'cuts': cuts,
              'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
print('written')
