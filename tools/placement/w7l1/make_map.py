"""W7-L1 trace step 2 (Dec 22, 2026): writes the traced Vault Gate map and its tower ground.
- ../../power-plan/step9w7l1/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w7l1.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w7-l1' entry of ../areas.json. Shapes in painting pixels (1400 x 782), traced by hand on 2x crops with a 50 px grid.
Water shapes follow the water itself plus the grey broken face above it. The flat slab tops round the pools are floor."""
import json
IMG = 'src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json'))
WATER = 'No tower can stand on the sunken floor'
court = [(368, 272), (420, 270), (520, 270), (600, 271), (700, 272), (790, 270), (835, 272), (905, 266), (940, 268),
         (980, 272), (1016, 268), (1022, 300), (1026, 330), (1022, 360), (1030, 392), (1028, 403), (990, 403), (968, 417),
         (945, 402), (870, 401), (770, 401), (738, 418), (690, 424), (655, 420), (636, 404), (590, 402), (560, 406),
         (515, 418), (480, 408), (430, 402), (382, 401), (384, 372), (374, 340), (381, 318), (380, 285)]
pool = [(0, 626), (60, 634), (130, 628), (250, 628), (262, 640), (300, 640), (302, 626), (345, 626), (440, 624), (456, 632),
        (474, 652), (474, 700), (468, 740), (466, 782), (0, 782)]
wallW = [(0, 0), (592, 0), (592, 155), (0, 155)]
wallE = [(812, 0), (1400, 0), (1400, 155), (812, 155)]
gate = [(592, 0), (812, 0), (812, 172), (775, 172), (770, 166), (742, 166), (742, 150), (660, 150), (660, 166), (630, 167), (625, 172), (592, 172)]
polys = [{'label': WATER, 'points': uv(court)}, {'label': WATER, 'points': uv(pool)},
         {'label': 'The gate wall', 'points': uv(wallW)}, {'label': 'The gate wall', 'points': uv(wallE)},
         {'label': 'The vault gate', 'points': uv(gate)}]
m = {'name': 'Vault Gate, traced from the painting (Dec 22)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [paths[1]], 'riftUv': paths[0][0], 'extraRiftsUv': [],
     'campUv': paths[0][-1], 'wardenUv': [0.42, 0.9], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': []}
json.dump(m, open('../../power-plan/step9w7l1/map_traced.json', 'w'), indent=1)
json.dump({'w7-l1': {'id': 'w7-l1', 'world': 'w7', 'name': 'Vault Gate', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w7l1.json', 'w'), indent=1)
# Tower ground: the whole stone floor, minus the wall and gate, the water, the lighthouse and its crates, the props, and
# the puddles (one rule for a student: water is never tower ground). paintedRoad off, as on the World 6 maps (stone on stone).
cuts = {'The court water': court, 'The corner pool': pool, 'The gate wall (west)': wallW, 'The gate wall (east)': wallE, 'The vault gate': gate,
    'Lighthouse': R(645, 588, 757, 736), 'Crate (west of the lighthouse)': R(612, 620, 668, 678), 'Crates (east of the lighthouse)': R(726, 612, 796, 671),
    'Torch (west)': R(556, 130, 590, 187), 'Torch (east)': R(814, 130, 848, 187),
    'Broken pillar (north-west)': R(118, 88, 180, 192), 'Fallen block (north-west)': R(172, 130, 224, 175),
    'Chain (north-west)': [(95, 130), (112, 130), (112, 175), (90, 215), (72, 268), (54, 268), (54, 240), (8, 232), (10, 205)],
    'Rubble (north-west)': R(166, 200, 202, 222), 'Rubble (west 2)': R(94, 220, 134, 248), 'Stones by the wall (north)': R(430, 144, 478, 173),
    'Fallen blocks (west)': [(0, 320), (22, 322), (85, 338), (120, 372), (118, 396), (80, 398), (0, 378)],
    'Fallen pillar (south-west)': [(0, 416), (12, 418), (100, 490), (100, 548), (64, 570), (0, 570)],
    'Puddle (west)': R(108, 407, 186, 440), 'Block by the wall (north-east)': R(970, 145, 1032, 180), 'Rubble ring (north-east)': R(1106, 154, 1176, 190),
    'Fallen block (north-east)': [(1203, 132), (1230, 132), (1294, 160), (1294, 192), (1270, 192), (1203, 172)],
    'Chain (north-east)': R(1283, 95, 1334, 268), 'Puddle (north-east)': R(1176, 203, 1262, 231), 'Small puddle (north-east)': R(1230, 240, 1268, 254),
    'Fallen pillar (east)': R(1303, 325, 1400, 394), 'Puddle (east)': [(1226, 398), (1282, 385), (1290, 350), (1305, 350), (1305, 385), (1352, 392), (1330, 428), (1300, 430), (1226, 412)],
    'Small puddle (east)': R(1258, 428, 1300, 447), 'Ruined block (east)': R(1344, 492, 1400, 612), 'Chain (east)': [(1250, 572), (1344, 548), (1350, 566), (1270, 588), (1250, 588)],
    'Chain end (east)': R(1360, 606, 1384, 662), 'Puddle (south-east)': R(1254, 592, 1328, 624), 'Fallen block (south-east)': [(1214, 706), (1290, 656), (1318, 668), (1340, 700), (1336, 726), (1290, 744), (1250, 752), (1214, 734)]}
A = json.load(open('../areas.json'))
A['w7-l1'] = {'areas': [{'label': 'Vault floor', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
