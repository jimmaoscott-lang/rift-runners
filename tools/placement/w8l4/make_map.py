"""W8-L4 trace step 2 (Dec 27, 2026): writes the traced Blackout Hollow map and its tower ground.
- ../../power-plan/step9w8l4/map_traced.json: level fields for the Lab scratch copy (setup.mts MAP=) and the World prompt.
- levels_w8l4.json: the same map in dump_levels.mts form, for compile.py and render.py.
- the 'w8-l4' entry of ../areas.json. Shapes in painting pixels (1400 x 782).
The slope comes from its own colour (slope.json, slope_mask.py; checked by eye on the overlay): one band round the floor, open only where the road comes in."""
import json
IMG = 'src/assets/images/map_w8_l4_blackout_hollow_1798404605990.jpg'
PW, PH = 1400, 782
def uv(pts): return [[round(x / PW, 4), round(y / PH, 4)] for x, y in pts]
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
paths = json.load(open('fit_paths.json')); slope = json.load(open('slope.json')); assert len(slope) == 1; slope = slope[0]
north = R(0, 0, 1400, 76)
polys = [{'label': 'No tower can stand over the rift', 'points': uv(north)}, {'label': 'No tower can stand on the slope', 'points': uv(slope)}]
# hollowUv: the slope's outer edge, closed over the way in. The Lab map tools use it to tell floor from rim; the game does not need it.
import numpy as np, cv2
f = np.zeros((PH, PW), 'uint8'); cv2.fillPoly(f, [np.array(slope)], 1); f[72:80, 735:842] = 1
cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); outer = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 3, True)[:, 0].tolist()
m = {'name': 'Blackout Hollow, traced from the painting (Dec 27)', 'backdropImage': '/' + IMG,
     'pathUv': paths[0], 'extraPathsUv': [], 'riftUv': paths[0][0], 'extraRiftsUv': [],
     'campUv': paths[0][-1], 'wardenUv': [0.5344, 0.6611], 'riverUv': [], 'noBuildZones': [], 'noBuildPolys': polys,
     'bridgePolys': [], 'waterPolys': [], 'hollowUv': uv(outer)}
json.dump(m, open('../../power-plan/step9w8l4/map_traced.json', 'w'), indent=1)
json.dump({'w8-l4': {'id': 'w8-l4', 'world': 'w8', 'name': 'Blackout Hollow', 'map': IMG, 'paths': paths, 'river': [],
    'rifts': [m['riftUv']], 'camp': m['campUv'], 'warden': m['wardenUv'], 'zones': [], 'polys': polys}},
    open('levels_w8l4.json', 'w'), indent=1)
# Tower ground: floor and rim, minus the open rift, the swirl, the slope, the three crystal clusters, the lamp and the two crates. Cracks and loose stones are rock.
cuts = {'The rift edge': north, 'The slope': slope,
    'Swirl': [(738, 65), (755, 30), (785, 22), (818, 34), (834, 65), (826, 98), (800, 116), (768, 114), (746, 98)],
    'Crystals (north-west)': R(4, 62, 94, 164), 'Crystals (north-east)': R(1318, 64, 1400, 152), 'Crystals (south-east)': R(1278, 684, 1400, 782),
    'Camp lamp': [(650, 450), (682, 450), (684, 480), (692, 498), (682, 514), (650, 514), (642, 498), (648, 480)],
    'Crates': R(624, 494, 664, 532)}
A = json.load(open('../areas.json'))
A['w8-l4'] = {'areas': [{'label': 'Blackout Hollow floor and rim', 'points': uv(R(0, 0, PW, PH))}],
              'cuts': [{'label': k, 'points': uv(p)} for k, p in cuts.items()], 'zones': [], 'paintedRoad': False}
json.dump(A, open('../areas.json', 'w'))
