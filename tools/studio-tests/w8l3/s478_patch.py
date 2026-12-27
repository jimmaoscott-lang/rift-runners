"""S-478 (Claude, Dec 27): Hydra Pools reading code: 44 more words in the Latin and Greek tables, the mic's word lists, and a name for a
lock that holds two older locks. Applies to Studio 7ba812d. Usage: python3 s478_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l3_list as W
R = sys.argv[1]
back, real, runes = W.rows(); la, gr = W.tables(real + runes); ll, lr, gl, grv = W.vowel_places(); assert not grv
wrap = lambda items: ''.join('  ' + ', '.join(items[i:i + 6]) + ',\n' for i in range(0, len(items), 6))
F = 'src/data/latinWords.ts'
A = "  interflimp: { prefix: 'inter', sounds: ['syl:inter', 'base:flimp'] },\n"
rep(R, F, A, A + '  // S-478 (Claude, Dec 27): W8-L3 Hydra Pools, new words\n' + '\n'.join(la) + '\n')
rep(R, F, "'imperfect', 'impolite'];", "'imperfect', 'impolite', " + ', '.join("'%s'" % w for w in W.NOT) + "]; // S-478: the last two")
A = "  transaction: [5, 10], transit: [5, 7],\n"; rep(R, F, A, A + '  // S-478\n' + wrap(ll))
A = "  transfer: [[6, 7]],\n"; rep(R, F, A, A + '  // S-478\n' + wrap(lr))
F = 'src/data/greekWords.ts'
A = "  zumpgraph: { part: 'graph', sounds: ['base:zump', 'base:graph'] },\n"
rep(R, F, A, A + '  // S-478 (Claude, Dec 27): W8-L3 Hydra Pools, new words\n' + '\n'.join(gr) + '\n')
A = "  diameter: [2, 7], perimeter: [3, 8],\n"; rep(R, F, A, A + '  // S-478\n' + wrap(gl))
rep(R, 'src/lib/tapCheck.ts', "'speedo', 'phono', 'poly'];", "'speedo', 'phono', 'poly', 'zoo', 'odo']; // S-478: zoo (zoology), odo (odometer)")
L = 'src/data/level1.ts'
A = "  lockGroups?: Partial<Record<PatternKey, PatternKey>>;\n"
rep(R, L, A, A + "  /** S-478: names for locks that hold more than one word part (con-, com-, in- and im-). Without one, a lock shows its own card's name. */\n  lockNames?: Partial<Record<PatternKey, { label: string; shortLabel: string }>>;\n")
rep(R, 'src/lib/metrics.ts', "      vowel: p,\n      label: getPatternRule(p).label,\n      recentCount:", "      vowel: p,\n      label: (levelId && LEVELS[levelId]?.lockNames?.[p]?.label) || getPatternRule(p).label, // S-478\n      recentCount:")
rep(R, 'src/components/BattleHUD.tsx', "const shortTag = getPatternRule(lk.vowel).shortLabel || lk.vowel;", "const shortTag = level.lockNames?.[lk.vowel]?.shortLabel || getPatternRule(lk.vowel).shortLabel || lk.vowel; // S-478")
rep(R, 'src/components/TitleScreen.tsx', "lv.vowels.map((k) => getPatternRule(k).shortLabel || k).join(' · ');", "lv.vowels.map((k) => lv.lockNames?.[k]?.shortLabel || getPatternRule(k).shortLabel || k).join(' · '); // S-478")
print('S-478 applied')
