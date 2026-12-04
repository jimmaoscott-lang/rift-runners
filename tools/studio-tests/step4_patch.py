"""Robot fix plan step 4 (Dec 4): patch a SCRATCH copy of the Studio bot.ts (never the Studio repo).
Adds globalThis switches: __OPEN_MODE ('mix' today, 'none', 'a', 'b', 'c') and __OPEN_SEED ('pool' = S-84 design:
60 opening plans join the search and are scored as their own row in globalThis.__ROW).
Usage: python3 -I step4_patch.py /home/claude/tests/scratch/src/balance/bot.ts
Then run step4.ts (today vs none, plus each opening) or step4b.ts (S-84 design) from /home/claude/tests."""
import sys
p = sys.argv[1]; s = open(p).read()
old = "  if (hasRail) {\n    const openRoll = rng();\n"
new = ("  const __OM = (globalThis as any).__OPEN_MODE ?? 'mix';\n"
       "  if (hasRail && __OM !== 'none') {\n"
       "    const openRoll = __OM === 'a' ? 0.1 : __OM === 'b' ? 0.3 : __OM === 'c' ? 0.5 : rng();\n")
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "  candidates.sort((a, b) => b.evalPlan.score - a.evalPlan.score);\n  let elite = candidates.slice(0, topK);"
new2 = """  const __row: any = { wins: 0, n: 0, a: [0, 0], b: [0, 0], c: [0, 0] };
  if (isMrScott && (globalThis as any).__OPEN_SEED && level.defenders.includes('rail')) {
    const orng = createRng(((seed ^ 0x9e3779b9) >>> 0) || 3);
    const per = Number((globalThis as any).__OPEN_PER ?? 20);
    let k = 0;
    for (const kind of ['a', 'b', 'c']) {
      for (let j = 0; j < per; j++) {
        (globalThis as any).__OPEN_MODE = kind;
        const g = generateRandomGenesMrScott(orng, level, towerSpots, trailSpots, input.readingAccuracy, maxPlanWave, readMode, input.difficulty, input.dials, input.overrideStartCrystals);
        (globalThis as any).__OPEN_MODE = 'none';
        const entry = evaluateGenes(g.genes, 'random', g.saveHeroPowers);
        if ((globalThis as any).__OPEN_SEED === 'pool') candidates.push(entry);
        k += 1;
        const rs = ((seed * 2654435761 + k * 3266489917 + 668265263) >>> 0) || k + 11;
        const rr = runSimWithSeed(entry.evalPlan.plan, rs, g.saveHeroPowers);
        __row.n += 1; __row[kind][1] += 1;
        if (rr.win) { __row.wins += 1; __row[kind][0] += 1; }
      }
    }
  }
  (globalThis as any).__ROW = __row;
  candidates.sort((a, b) => b.evalPlan.score - a.evalPlan.score);
  let elite = candidates.slice(0, topK);"""
assert s.count(old2) == 1; s = s.replace(old2, new2)
open(p, 'w').write(s); print('patched', p)
