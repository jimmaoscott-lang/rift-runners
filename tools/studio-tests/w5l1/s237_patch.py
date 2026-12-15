# S-237 (Claude, Dec 15, W5-L1 stage 2): Cinder Gate's map. Part 1: the bridge rule (no trail defender on a bridge:
# level.bridgePolys) in the game, the Balance Lab and the Lab robot. Part 2 (LEVEL=1, needs S-233's W5_LEVEL1): the
# painted map, the two traced roads, the lava pools, the bridges and the traced tower ground.
# Usage: python3 -I s237_patch.py ROOT [level]
import json, os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
S = 'src/balance/sim.ts'
B = 'src/balance/bot.ts'
E = 'src/game/CanvasBattleEngine.ts'

if 'level' not in sys.argv[2:]:
    rep(L, """  waterPolys?: Array<{ points: [number, number][]; label?: string }>;
  backdropImage: string;""", """  waterPolys?: Array<{ points: [number, number][]; label?: string }>;
  // S-237: bridges (points as fractions of the map, like noBuildPolys). No trail defender (Spike Pit, Stone Golem,
  // Gravity Snare, Poison Fog) can be placed on the road inside one (Mr. Scott, Dec 12). Creatures walk across as usual.
  bridgePolys?: Array<{ points: [number, number][]; label?: string }>;
  backdropImage: string;""")
    rep(E, """      if (nearest.s < TRAIL_MIN_PROGRESS) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Too close to Rift', kind: 'trail' };
      }
      if (u < 0.36 && v > 0.81) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Keep HUD clear', kind: 'trail' };
      }
      if (this.riftsPos.some(""", """      if (nearest.s < TRAIL_MIN_PROGRESS) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Too close to Rift', kind: 'trail' };
      }
      // S-237: no trail defender on a bridge (level.bridgePolys, same rule as the Balance Lab).
      if ((this.level.bridgePolys || []).some((bp) => this.isInsideNoBuildPoly(px, py, bp.points, 0))) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Not on a bridge', kind: 'trail' };
      }
      if (u < 0.36 && v > 0.81) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Keep HUD clear', kind: 'trail' };
      }
      if (this.riftsPos.some(""")
    rep(S, """      if (nearest.s < TRAIL_MIN_PROGRESS) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Too close to Rift', kind: 'trail' };
      }
      if (u < 0.36 && v > 0.81) {""", """      if (nearest.s < TRAIL_MIN_PROGRESS) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Too close to Rift', kind: 'trail' };
      }
      // S-237: no trail defender on a bridge (level.bridgePolys, same rule as the game).
      if ((this.level.bridgePolys || []).some((bp) => this.isInsideNoBuildPoly(px, py, bp.points, 0))) {
        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Not on a bridge', kind: 'trail' };
      }
      if (u < 0.36 && v > 0.81) {""")
    rep(B, """    if (nearest.s < TRAIL_MIN_PROGRESS) return { valid: false, x: px, y: py, pathS: nearest.s };
    if (u < 0.36 && v > 0.81) return { valid: false, x: px, y: py, pathS: nearest.s };""", """    if (nearest.s < TRAIL_MIN_PROGRESS) return { valid: false, x: px, y: py, pathS: nearest.s };
    // S-237: no trail defender on a bridge (level.bridgePolys, same rule as the game).
    if ((level.bridgePolys || []).some((bp) => isInsideNoBuildPoly(px, py, bp.points, 0))) {
      return { valid: false, x: px, y: py, pathS: nearest.s };
    }
    if (u < 0.36 && v > 0.81) return { valid: false, x: px, y: py, pathS: nearest.s };""")
    print('S-237 part 1 (bridge rule) applied')

if 'level' in sys.argv[2:]:
    # Part 2: the level's own map. Needs S-233 (W5_LEVEL1 with Barnacle Wreck's map as a stand-in).
    m = json.load(open(os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l1', 'map_traced.json')))
    pts = lambda a: '[' + ', '.join('[%s, %s]' % (p[0], p[1]) for p in a) + ']'
    polys = lambda a: '[\n' + ''.join("    { label: '%s', points: %s },\n" % (p['label'], pts(p['points'])) for p in a) + '  ]'
    block = """  cutscenes: W5_L1_CUTSCENES,
  // S-237: Cinder Gate's own map, traced by Claude from the painting (1600 x 900; docs/BRIEF-W5-L1.md section 1b in the
  // director's repo). Two roads: road A from the west rift, road B from the east rift. They cross on the bridges over the
  // two lava pools and meet at the Anchor. Lava: no tower (noBuildPolys). Bridges: no trail defender (bridgePolys).
  // Do not move a point without Claude: health is set on these roads.
  backdropImage: '%s',
  pathUv: %s,
  extraPathsUv: [%s],
  riftUv: %s,
  extraRiftsUv: %s,
  campUv: %s,
  wardenUv: %s,
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: %s,
  bridgePolys: %s,
  waterPolys: [],
  separateRoads: false,
  // Stand-in battle (S-233): Barnacle Wreck's towers, waves, health and start crystals, until S-238 gives Cinder Gate its
  // own. Each stand-in is on its own line below.""" % (
        m['backdropImage'], pts(m['pathUv']), pts(m['extraPathsUv'][0]), json.dumps(m['riftUv']), pts(m['extraRiftsUv']),
        json.dumps(m['campUv']), json.dumps(m['wardenUv']), polys(m['noBuildPolys']), polys(m['bridgePolys']))
    rep(L, """  cutscenes: W5_L1_CUTSCENES,
  // Stand-in battle (S-233): Barnacle Wreck's map (spread above), towers, waves, health and start crystals, until the
  // World sitting gives Cinder Gate its own. Each stand-in is on its own line below.""", block)
    SP = 'src/game/sprites.ts'
    rep(SP, """  'w5-l1': '', // S-233: set just below this list
""", """  'w5-l1': '%s', // S-237: Cinder Gate's own painting
""" % m['backdropImage'])
    rep(SP, """// S-233: stand-in until the World sitting wires the Cinder Gate painting: the level shows Barnacle Wreck's map.
MAP_URLS['w5-l1'] = MAP_URLS['w4-l4'];

""", "")
    G = 'src/data/buildGround.ts'
    rows = open(os.path.join(HERE, '..', '..', 'placement', 'w5l1', 'buildGround_w5l1.ts'), encoding='utf-8').read().rstrip('\n')
    assert rows.lstrip().startswith("'w5-l1': ["), rows[:60]
    body = rows[rows.index('['):].rstrip().rstrip(',')
    rep(G, """// S-233: Cinder Gate (W5-L1) uses Barnacle Wreck's map until its own painting is wired in; it shares Barnacle Wreck's ground.
BUILD_GROUND['w5-l1'] = BUILD_GROUND['w4-l4'];
""", """// S-237: Cinder Gate (W5-L1) tower ground, traced by Claude from its painting (Dec 15; the two roads, the lava pools,
// the bridges, the gate and the rocks left out). Same format as the maps above. Do not edit by hand.
BUILD_GROUND['w5-l1'] = %s;
""" % body)
