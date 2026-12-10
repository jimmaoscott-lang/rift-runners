# Scratch-only stand-in for S-162 (Dec 10): the brief's sketched roads (map.json) in place of AI Studio's trace, so
# S-161, S-163 and S-164 can be tested together on a two-road Saltglass Shore. NOT prewritten code: S-162 is
# AI Studio's trace of the painting. Usage: python3 -I p162_standin.py STUDIO_ROOT
import json, os, sys
R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(HERE, '..', 'map.json')))
f = lambda pts: '[' + ', '.join('[%.3f, %.3f]' % (u, v) for u, v in pts) + ']'
fields = (
    "  // S-162 STAND-IN (scratch only): the brief's sketched roads.\n"
    f"  pathUv: {f(m['pathUv'])},\n"
    f"  extraPathsUv: [{f(m['extraPathsUv'][0])}],\n"
    "  extraRiftsUv: [[0.950, 0.180]],\n"
    "  riftUv: [0.050, 0.300],\n  campUv: [0.780, 0.740],\n  wardenUv: [0.840, 0.800],\n  riverUv: [],\n"
    "  noBuildPolys: [\n    { points: [[0.910, 0.110], [0.970, 0.110], [0.970, 0.250], [0.910, 0.250]], label: 'Sea rift reef' },\n"
    "    { points: [[0.740, 0.690], [0.820, 0.690], [0.820, 0.800], [0.740, 0.800]], label: 'Lighthouse point' },\n  ],\n"
    "  backdropImage: '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg',\n"
)
p = f'{R}/src/data/level1.ts'; t = open(p).read()
a = "export const W4_LEVEL1: LevelConfig = {\n  ...W3_LEVEL5,\n"
assert t.count(a) == 1
t = t.replace(a, a + fields); open(p, 'w').write(t)
p = f'{R}/src/game/sprites.ts'; t = open(p).read()
a = "  'w4-l1': '/src/assets/images/map_w3_l5_silver_crown_1796817551972.jpg',"
assert t.count(a) == 1
t = t.replace(a, "  'w4-l1': '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg',"); open(p, 'w').write(t)
print('S-162 stand-in applied')
