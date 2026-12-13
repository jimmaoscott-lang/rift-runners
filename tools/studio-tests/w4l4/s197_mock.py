# Mock of S-197 (AI Studio's map trace) for Claude's tests: Barnacle Wreck gets the brief's sketched roads, rifts,
# Anchor and the no-build outlines the prompt asks for, and loses the Siren Reef ground stand-in. The painting stays
# Siren Reef's (no banked picture yet). Usage: python3 -I s197_mock.py ROOT
import os, sys
ROOT = sys.argv[1]
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
A = "[0.040, 0.260], [0.150, 0.360], [0.200, 0.460]"
B = "[0.040, 0.700], [0.150, 0.580], [0.200, 0.460]"
SH = "[0.305, 0.220], [0.380, 0.220], [0.455, 0.660], [0.530, 0.660], [0.605, 0.220], [0.680, 0.220], [0.775, 0.540]"
rep('src/data/level1.ts', """  num: 4,
  name: 'Barnacle Wreck',
""", """  num: 4,
  name: 'Barnacle Wreck',
  // MOCK of S-197 (sketched roads)
  pathUv: [%s, %s],
  extraPathsUv: [[%s, %s]],
  riftUv: [0.040, 0.260],
  extraRiftsUv: [[0.040, 0.700]],
  campUv: [0.775, 0.540],
  wardenUv: [0.745, 0.640],
  riverUv: [],
  noBuildPolys: [
    { points: [[0, 0], [0.075, 0], [0.075, 0.80], [0, 0.80]], label: 'West cliff and sea cave' },
    { points: [[0.80, 0.10], [1, 0.10], [1, 0.80], [0.80, 0.80]], label: 'The wreck' },
    { points: [[0, 0], [1, 0], [1, 0.06], [0, 0.06]], label: 'Sea along the top edge' },
    { points: [[0.95, 0], [1, 0], [1, 1], [0.95, 1]], label: 'Sea behind the wreck' },
    { points: [[0.75, 0.50], [0.80, 0.50], [0.80, 0.58], [0.75, 0.58]], label: 'Bell rock' },
  ],
""" % (A, SH, B, SH))
rep('src/data/buildGround.ts', """// Barnacle Wreck (W4-L4) uses Siren Reef's map until its own painting is wired in; it shares Siren Reef's ground.
BUILD_GROUND['w4-l4'] = BUILD_GROUND['w4-l3'];
""", "")
print('mock S-197 applied')
