# Mock of S-203 (AI Studio's map trace) for Claude's tests: The Leviathan Deep gets the brief's sketched roads, rifts, Anchor and
# the two deep bays (waterPolys), and loses the stand-in ground. The painting stays the stand-in (no banked picture yet).
# Usage: python3 -I s203_mock.py ROOT
import json, os, sys
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
m = json.load(open(os.path.join(RR, 'tools/power-plan/step8w4l5/map.json')))
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
pts = lambda a: '[' + ', '.join('[%g, %g]' % (x, y) for x, y in a) + ']'
poly = lambda ps: '[' + ', '.join('{ points: %s }' % pts(p['points']) for p in ps) + ']'
rep('src/data/level1.ts', """  name: 'The Leviathan Deep',
  headline""", """  name: 'The Leviathan Deep',
  // MOCK of S-203 (sketched roads)
  pathUv: %s,
  extraPathsUv: [%s],
  riftUv: %s,
  extraRiftsUv: %s,
  campUv: %s,
  wardenUv: %s,
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: [],
  waterPolys: %s,
  headline""" % (pts(m['pathUv']), pts(m['extraPathsUv'][0]), pts([m['riftUv']])[1:-1], pts([m['extraRiftsUv'][0]]), pts([m['campUv']])[1:-1], pts([m['wardenUv']])[1:-1], poly(m['waterPolys'])))
rep('src/data/buildGround.ts', "BUILD_GROUND['w4-l5'] = BUILD_GROUND['w4-l4'];\n", "")
print('mock S-203 applied')
