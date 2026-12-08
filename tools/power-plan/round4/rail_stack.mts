// Fix round 4 (Dec 7, 2026): Rail stack test on a real level (the "human Rail plan").
// search: the Lab robot in Mr. Scott mode at the level's own health; saves its top 20 plans, the best plan with
//         3 Rails (stand-in for the players' Test 69 plans) and the best plan with no Rail.
// play:   replays saved fixed plans on a (Rail-cut) copy over word-roll seeds; prints win %, Anchor %, Rail share.
// Usage: ROOT=<copy> tsx rail_stack.mts search LEVEL DIFF OUT.json [SEED]
//        ROOT=<copy> tsx rail_stack.mts play LEVEL DIFF IN.json      (env SEEDS, SCALE)
const ROOT = process.env.ROOT!;
const sim: any = await import(`${ROOT}/src/balance/sim.ts`);
const bot: any = await import(`${ROOT}/src/balance/bot.ts`);
import { readFileSync, writeFileSync } from 'node:fs';
const [cmd, levelId, diff, file, seedArg] = process.argv.slice(2);
const ACC = ({ easy: 0.4, normal: 0.6, hard: 0.8, expert: 1.0 } as any)[diff];
const rails = (p: any[]) => p.filter((t) => t.type === 'rail').length;
const summary = (p: any[]) => p.map((t) => t.type + (t.upgrades?.find((u: any) => u.spec)?.spec ?? '')).join(' ');

if (cmd === 'search') {
  const t0 = Date.now();
  const rep = bot.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: ACC, robotMode: 'mr_scott', seed: Number(seedArg || 1) });
  const plans = rep.top20.map((e: any) => ({ plan: e.plan, rails: rails(e.plan), summary: summary(e.plan), win: e.result.win, saveHeroPowers: e.saveHeroPowers }));
  const all = [...rep.top20, ...rep.randomPlansEvaluated].sort((a: any, b: any) => b.score - a.score);
  const best3 = all.filter((e: any) => rails(e.plan) >= 3).slice(0, 5).map((e: any) => ({ plan: e.plan, rails: 3, summary: summary(e.plan), saveHeroPowers: e.saveHeroPowers }));
  const best0 = all.filter((e: any) => rails(e.plan) === 0).slice(0, 5).map((e: any) => ({ plan: e.plan, rails: 0, summary: summary(e.plan), saveHeroPowers: e.saveHeroPowers }));
  writeFileSync(file, JSON.stringify({ levelId, diff, optimal: [rep.optimalWinRate, rep.optimalAnchorPct], good: [rep.goodWinRate, rep.goodAnchorPct], noRailBest: rep.noRailBest, railOpenings: rep.railOpenings, top20: plans, best3, best0 }));
  console.log(`${levelId} ${diff} optimal ${Math.round(rep.optimalWinRate * 100)}/${Math.round(rep.optimalAnchorPct * 100)} good ${Math.round(rep.goodWinRate * 100)}/${Math.round(rep.goodAnchorPct * 100)} ${Date.now() - t0}ms`);
  for (const p of plans.slice(0, 8)) console.log(' top', p.rails, 'rails:', p.summary);
  for (const p of best3) console.log(' 3-rail:', p.summary);
  for (const p of best0) console.log(' no-rail:', p.summary);
} else {
  const d = JSON.parse(readFileSync(file, 'utf8'));
  const SEEDS = (process.env.SEEDS || '1,2,3,4,5,6,7,8').split(',').map(Number);
  const SCALE = process.env.SCALE ? Number(process.env.SCALE) : undefined;
  const groups: [string, any[]][] = [['top20', d.top20], ['best3', d.best3], ['best0', d.best0]];
  for (const [name, list] of groups) {
    for (const [i, e] of list.entries()) {
      let w = 0, a = 0, rd = 0, ad = 0;
      for (const seed of SEEDS) {
        const r = sim.simulateBattle({ levelId, difficulty: diff, towerPlan: e.plan, readingAccuracy: ACC, seed,
          strictBuildOrder: false, validatePlacement: true, buyDuringWaves: true, spendLeftoverCrystals: true,
          preservePlanOrder: true, saveHeroPowersForFinal: !!e.saveHeroPowers, overrideBalanceScale: SCALE });
        if (r.win) { w++; a += r.finalAnchor / r.maxAnchor; }
        for (const [k, v] of Object.entries(r.combatReport.damageByWeapon) as any) { ad += v; if (k === 'rail') rd += v; }
      }
      console.log(JSON.stringify({ group: name, i, rails: e.rails, win: Math.round((w / SEEDS.length) * 100), anchor: Math.round((a / SEEDS.length) * 100), railShare: Math.round((rd / Math.max(1, ad)) * 100), summary: e.summary }));
    }
  }
}
