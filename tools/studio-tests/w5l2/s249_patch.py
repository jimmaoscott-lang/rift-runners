# S-249 (Claude, Dec 15, W5-L2 stage 2): Lava Steps' own map: the painting, the one traced road, the lava fall and pool,
# the bridge and the traced tower ground. Needs S-246 (W5_LEVEL2 with Cinder Gate's map as a stand-in).
# Usage: python3 -I s249_patch.py ROOT
import json, os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l2', 'map_traced.json')))

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

pts = lambda a: '[' + ', '.join('[%s, %s]' % (p[0], p[1]) for p in a) + ']'
def polys(a):
    if not a:
        return '[]'
    return '[\n' + ''.join("    { label: '%s', points: %s },\n" % (p['label'], pts(p['points'])) for p in a) + '  ]'

assert not m['extraPathsUv'] and not m['extraRiftsUv'] and not m['waterPolys'] and not m['noBuildZones']

block = """  cutscenes: W5_L2_CUTSCENES,
  // S-249: Lava Steps' own map, traced by Claude from the painting (1600 x 900; docs/BRIEF-W5-L2.md in the director's
  // repo). One road from the west rift down the steps to the Anchor. Lava: no tower (noBuildPolys). Bridge: no trail
  // defender (bridgePolys). Do not move a point without Claude: health is set on this road.
  backdropImage: '%s',
  pathUv: %s,
  extraPathsUv: [],
  riftUv: %s,
  extraRiftsUv: [],
  campUv: %s,
  wardenUv: %s,
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: %s,
  bridgePolys: %s,
  waterPolys: [],
  separateRoads: false,
  // Stand-in battle (S-246): Cinder Gate's towers, waves, health and start crystals (spread above), until S-251 gives
  // Lava Steps its own.
};""" % (m['backdropImage'], pts(m['pathUv']), json.dumps(m['riftUv']), json.dumps(m['campUv']), json.dumps(m['wardenUv']),
         polys(m['noBuildPolys']), polys(m['bridgePolys']))

rep('src/data/level1.ts', """  cutscenes: W5_L2_CUTSCENES,
  // Stand-in battle (S-246): Cinder Gate's map (spread above), towers, waves, health and start crystals, until the
  // World sitting gives Lava Steps its own.
};""", block)

SP = 'src/game/sprites.ts'
p = os.path.join(ROOT, SP)
lines = open(p, encoding='utf-8').read().split('\n')
hit = [i for i, l in enumerate(lines) if l.startswith("  'w5-l2': '") and 'S-246' in l]
assert len(hit) == 1, (SP, hit)
lines[hit[0]] = "  'w5-l2': '%s', // S-249: Lava Steps' own painting" % m['backdropImage']
open(p, 'w', encoding='utf-8').write('\n'.join(lines))

G = 'src/data/buildGround.ts'
rows = open(os.path.join(HERE, '..', '..', 'placement', 'w5l2', 'buildGround_w5l2.ts'), encoding='utf-8').read().rstrip('\n')
assert rows.lstrip().startswith("'w5-l2': ["), rows[:60]
body = rows[rows.index('['):].rstrip().rstrip(',')
p = os.path.join(ROOT, G)
s = open(p, encoding='utf-8').read()
start = s.index("BUILD_GROUND['w5-l2'] = BUILD_GROUND['w5-l1'];")
# The stand-in's own comment lines sit just above it; replace them with it.
head = s[:start].rstrip('\n').split('\n')
while head and head[-1].startswith('//'):
    head.pop()
s = ('\n'.join(head) + "\n// S-249: Lava Steps (W5-L2) tower ground, traced by Claude from its painting (Dec 15; the road, the lava fall and\n"
     "// pool, the bridge, the gate and the rocks left out). Same format as the maps above. Do not edit by hand.\n"
     "BUILD_GROUND['w5-l2'] = %s;" % body) + s[start + len("BUILD_GROUND['w5-l2'] = BUILD_GROUND['w5-l1'];"):]
open(p, 'w', encoding='utf-8').write(s)
print('S-249 applied')
