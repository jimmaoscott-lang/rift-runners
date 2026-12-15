# S-251 (Claude, Dec 15, W5-L2 stage 2): Lava Steps' own towers, waves, start crystals and health, from the Lab runs on
# the traced map (tools/power-plan/step9w5l2/waves_traced.json). Needs S-246 and S-248 to S-249.
# Usage: python3 -I s251_patch.py ROOT
import json, os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l2', 'waves_traced.json')))
BAL = W['balance']
LABELS = ['intro', 'intro', 'normal', 'normal', 'test', 'spike', 'spike']
assert len(W['waves']) == 7 and len(W['wavesEasy']) == 7

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

def group(g):
    parts = ["type: '%s'" % g['type'], 'count: %d' % g['count'], 'gap: %s' % json.dumps(g['gap'])]
    if g.get('delay'): parts.append('delay: %s' % json.dumps(g['delay']))
    parts.append("path: 'both'" if g['path'] == 'both' else 'path: %d' % g['path'])
    return '      { ' + ', '.join(parts) + ' },\n'

def waves(name, ws):
    out = 'const %s: WaveDef[] = [\n' % name
    for i, w in enumerate(ws):
        out += "  { hp: %s, label: '%s', groups: [\n" % (json.dumps(w['hp']), LABELS[i]) + ''.join(group(g) for g in w['groups']) + '  ] },\n'
    return out + '];\n'

L = 'src/data/level1.ts'
block = """// S-251: Lava Steps' own battle (Claude, Dec 15; Lab runs on the traced map, tools/power-plan/step9w5l2 in the director's
// repo). Seven waves on one road. Lava Drakes fly from Wave 1; Spark Mites come in packs from Wave 2. Easy has the same
// waves with smaller flocks. Health is set with smart plans; the robot is a floor alarm only. Labels are for the Balance
// Lab. Do not change a number without Claude.
""" + waves('W5_L2_WAVES', W['waves']) + waves('W5_L2_WAVES_EASY', W['wavesEasy']) + '\nexport const W5_LEVEL2: LevelConfig = {'
rep(L, 'export const W5_LEVEL2: LevelConfig = {', block)
rep(L, """  // Stand-in battle (S-246): Cinder Gate's towers, waves, health and start crystals (spread above), until S-251 gives
  // Lava Steps its own.
""", """  // S-251: the level's own battle. The Rocket Launcher joins the bar; Swarm Rockets opens in World 6.
  minWaves: 7,
  startCrystals: %d,
  defenders: [...W5_LEVEL1.defenders, 'rocket'],
  lockedSpecs: { cryo: 'a', rocket: 'a' },
  waves: W5_L2_WAVES,
  wavesByDifficulty: { easy: W5_L2_WAVES_EASY },
  countScale: undefined,
  balance: { easy: %s, normal: %s, hard: %s, expert: %s }, // S-251: smart plans on the traced map (Dec 15)
  enemiesSummary: 'Lava Drakes, Spark Mites, Magma Slugs, Ash Imps, Tide Runners, Barnacle Brutes and Jelly Drifters',
""" % (W['start'], BAL['easy'], BAL['normal'], BAL['hard'], BAL['expert']))
print('S-251 applied')
