# S-238 (Claude, Dec 15, W5-L1 stage 2): Cinder Gate's own towers, waves, start crystals and health, from the stage 2
# Lab runs (tools/power-plan/step9w5l1/waves_s2.json). Needs S-233 (W5_LEVEL1) and S-235 to S-237.
# Usage: python3 -I s238_patch.py ROOT
import json, os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l1', 'waves_s2.json')))
BAL = {'easy': 0.08, 'normal': 0.17, 'hard': 0.26, 'expert': 0.29}
START = 640
LABELS = ['intro', 'intro', 'normal', 'normal', 'test', 'spike', 'spike']

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

def num(x):
    return json.dumps(x)

def group(g):
    parts = ["type: '%s'" % g['type'], 'count: %d' % g['count'], 'gap: %s' % num(g['gap'])]
    if g.get('delay'): parts.append('delay: %s' % num(g['delay']))
    parts.append("path: 'both'" if g['path'] == 'both' else 'path: %d' % g['path'])
    return '      { ' + ', '.join(parts) + ' },\n'

def waves(name, ws):
    out = 'const %s: WaveDef[] = [\n' % name
    for i, w in enumerate(ws):
        out += "  { hp: %s, label: '%s', groups: [\n" % (num(w['hp']), LABELS[i]) + ''.join(group(g) for g in w['groups']) + '  ] },\n'
    return out + '];\n'

L = 'src/data/level1.ts'
block = """// S-238: Cinder Gate's own battle (Claude, Dec 15; Lab runs on the traced map, tools/power-plan/step9w5l1 in the director's
// repo). Seven waves. Both rifts from Wave 1. One Magma Slug comes alone at the end of Wave 1 (road A) and the first four
// Ash Imps come alone at the end of Wave 2 (road B). Easy has the same waves with half the flocks (Ash Imps and Gull
// Swarms). Health is set with smart plans; the robot is a floor alarm only. Labels are for the Balance Lab.
// Do not change a number without Claude.
""" + waves('W5_L1_WAVES', W['waves']) + waves('W5_L1_WAVES_EASY', W['wavesEasy']) + '\nexport const W5_LEVEL1: LevelConfig = {'
rep(L, 'export const W5_LEVEL1: LevelConfig = {', block)
rep(L, """  // Stand-in battle (S-233): Barnacle Wreck's towers, waves, health and start crystals, until S-238 gives Cinder Gate its
  // own. Each stand-in is on its own line below.
  startCrystals: W4_LEVEL4.startCrystals,
  defenders: [...W4_LEVEL4.defenders],
  lockedSpecs: W4_LEVEL4.lockedSpecs,
  waves: W4_LEVEL4.waves,
  wavesByDifficulty: W4_LEVEL4.wavesByDifficulty,
  countScale: W4_LEVEL4.countScale,
  balance: { ...W4_LEVEL4.balance },
""", """  // S-238: the level's own battle. The Cryo Cannon joins the bar; Deep Freeze opens in World 6. The three upgrades the
  // World 4 levels held back (Chain Harpoon, Twin Laser, Cluster Mortar) are open here.
  minWaves: 7,
  startCrystals: %d,
  defenders: [...W4_LEVEL4.defenders, 'cryo'],
  lockedSpecs: { cryo: 'a' },
  waves: W5_L1_WAVES,
  wavesByDifficulty: { easy: W5_L1_WAVES_EASY },
  countScale: undefined,
  balance: { easy: %s, normal: %s, hard: %s, expert: %s }, // S-238: smart plans on the traced map (Dec 15)
  enemiesSummary: 'Magma Slugs, Ash Imps, Tide Runners, Barnacle Brutes and Gull Swarms',
""" % (START, BAL['easy'], BAL['normal'], BAL['hard'], BAL['expert']))
