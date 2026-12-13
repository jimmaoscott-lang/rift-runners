# S-206 (Claude, Dec 13): The Leviathan Deep's own waves, health, start crystals and tower list (the Net Boat joins), plus the three
# Balance Lab robot changes for roads that never meet (level.separateRoads). Usage: python3 -I s206_patch.py ROOT [easy normal hard expert]
import json, os, sys
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

d = json.load(open(os.path.join(RR, 'tools/power-plan/step8w4l5/waves_draft.json')))
num = lambda x: '%g' % x
lines = []
for w in d['waves']:
    lines.append("  { hp: %s, label: '%s', groups: [" % (num(w['hp']), w['label']))
    for g in w['groups']:
        parts = ["type: '%s'" % g['type'], 'count: %d' % g['count'], 'gap: %s' % num(g['gap'])]
        if 'delay' in g: parts.append('delay: %s' % num(g['delay']))
        parts.append("path: " + ("'both'" if g['path'] == 'both' else str(g['path'])))
        if g.get('finalOnly'): parts.append('finalOnly: true')
        lines.append('      { ' + ', '.join(parts) + ' },')
    lines.append('  ] },')
b = dict(easy=0.06, normal=0.10, hard=0.09, expert=0.11)   # the brief's draft (waves_draft.json still has normal 0.11)
if len(sys.argv) > 2: b = dict(zip(['easy', 'normal', 'hard', 'expert'], map(float, sys.argv[2:6])))
block = """

// S-206 (Dec 13, 2026, Claude): The Leviathan Deep's own waves, health and towers. DRAFT: set on the brief's sketched roads with
// the Lab's winning plans, without the Net Boat (the robot has no water spots yet); Claude sets final health on the traced roads at
// stage 6. Both rifts from Wave 1; every group alternates rifts except the Pirate Wraiths and the Leviathan, which come only from
// the east rift (path 1). The first Pirate Wraith comes alone at the end of Wave 1 and the first Eel Strike alone at the end of
// Wave 2. The Leviathan comes only in the Final Wave. Labels are for the Balance Lab. separateRoads tells the Lab robot the two
// roads never meet. The Net Boat joins the tower list; both its specialties are open. Do not change without Claude.
W4_LEVEL5.startCrystals = 700;
W4_LEVEL5.defenders = [...W4_LEVEL4.defenders, 'net'];
W4_LEVEL5.separateRoads = true;
W4_LEVEL5.waves = [
""" + "\n".join(lines) + """
];
W4_LEVEL5.wavesByDifficulty = undefined;
W4_LEVEL5.countScale = undefined;
W4_LEVEL5.balance = { easy: %s, normal: %s, hard: %s, expert: %s };""" % (num(b['easy']), num(b['normal']), num(b['hard']), num(b['expert']))
L = 'src/data/level1.ts'
rep(L, """  cutscenes: W4_L5_CUTSCENES,
};""", """  cutscenes: W4_L5_CUTSCENES,
};""" + block)
rep(L, """  // S-205: deep water (points as fractions of the map, like noBuildPolys).""", """  // S-206: the level's roads never meet (the Lab robot splits its towers between them and owns one Lens per road).
  separateRoads?: boolean;
  // S-205: deep water (points as fractions of the map, like noBuildPolys).""")

B = 'src/balance/bot.ts'
# 1. kill box: a second anchor on the far side and an even split, on roads that never meet (both plan builders)
rep(B, """  let anchor2: PlacementSpot | null = null;
  if (useKillbox && rng() < 0.38 && allSpotsSorted.length > 4) {""", """  let anchor2: PlacementSpot | null = null;
  // S-206: on roads that never meet (level.separateRoads) the kill box always has a second anchor on the far side
  // (more than 500 px away) and towers split between the two (below).
  const sepRoads = Boolean(level.separateRoads);
  if (useKillbox && sepRoads && allSpotsSorted.length > 4) {
    const far = allSpotsSorted.filter((s) => Math.hypot(s.x - anchor1.x, s.y - anchor1.y) > 500);
    if (far.length > 0) anchor2 = pick(rng, far.slice(0, Math.max(1, Math.ceil(far.length * 0.25))));
  } else
  if (useKillbox && rng() < 0.38 && allSpotsSorted.length > 4) {""")
rep(B, """  let anchor2: PlacementSpot | null = null;
  if (useKillbox && rng() < 0.42 && allSpotsSorted.length > 4) {""", """  let anchor2: PlacementSpot | null = null;
  // S-206: on roads that never meet (level.separateRoads) the kill box always has a second anchor on the far side
  // (more than 500 px away) and towers split between the two (below).
  const sepRoads = Boolean(level.separateRoads);
  if (useKillbox && sepRoads && allSpotsSorted.length > 4) {
    const far = allSpotsSorted.filter((s) => Math.hypot(s.x - anchor1.x, s.y - anchor1.y) > 500);
    if (far.length > 0) anchor2 = pick(rng, far.slice(0, Math.max(1, Math.ceil(far.length * 0.25))));
  } else
  if (useKillbox && rng() < 0.42 && allSpotsSorted.length > 4) {""")
rep(B, """      const targetAnchor = anchor2 && rng() < 0.3 ? anchor2 : anchor1;""", """      const targetAnchor = anchor2 && rng() < (sepRoads ? 0.5 : 0.3) ? anchor2 : anchor1;""", count=2)
# 2. one Sentinel Lens per road
rep(B, """      if (detectors.length > 0 && !ownedByWave().some((g) => Boolean(getDef(g.type)?.detects))) {
        addTower(pick(rng, detectors), w);
      }""", """      // S-206: roads that never meet need one detector per road (level.separateRoads).
      const needDet = level.separateRoads ? 1 + (level.extraPathsUv?.length || 0) : 1;
      for (let k = ownedByWave().filter((g) => Boolean(getDef(g.type)?.detects)).length; detectors.length > 0 && k < needDet; k++) {
        addTower(pick(rng, detectors), w);
      }""", count=2)
# 3. each Lens goes to the free spot nearest the air towers on its side of the map
rep(B, """  ): { genes: InternalTowerGene[]; saveHeroPowers: boolean; evalPlan: EvaluatedPlan } => {
    const plan = genesToTowerPlan(genes, freePlacement, isMrScott);""", """  ): { genes: InternalTowerGene[]; saveHeroPowers: boolean; evalPlan: EvaluatedPlan } => {
    // S-206 (roads that never meet only): a student who reads the Intel card puts the Sentinel Lens among the towers that can hit
    // fliers. Each Lens moves to the free tower spot nearest the middle of the air towers on its side of the map (the left or the
    // right half).
    if (level.separateRoads && freePlacement) {
      const lensIdx = genes.map((g, i) => (getDef(g.type)?.detects ? i : -1)).filter((i) => i >= 0);
      for (const li of lensIdx) {
        const me = genes[li];
        const side = me.spot.x < MAP_W / 2;
        const air = genes.filter((g, i) => i !== li && !getDef(g.type)?.detects && getDef(g.type)?.kind === 'tower' && canTowerDamageAir(g.type) && (g.spot.x < MAP_W / 2) === side);
        if (air.length === 0) continue;
        const cx = air.reduce((a, g) => a + g.spot.x, 0) / air.length, cy = air.reduce((a, g) => a + g.spot.y, 0) / air.length;
        let best: PlacementSpot | null = null, bd = Infinity;
        for (const sp of towerSpots) {
          if (!canPlaceAtSpot(sp, genes, li)) continue;
          const d = Math.hypot(sp.x - cx, sp.y - cy);
          if (d < bd) { bd = d; best = sp; }
        }
        if (best) genes[li] = { ...me, spot: best };
      }
    }
    const plan = genesToTowerPlan(genes, freePlacement, isMrScott);""")
print('S-206 patch applied')
