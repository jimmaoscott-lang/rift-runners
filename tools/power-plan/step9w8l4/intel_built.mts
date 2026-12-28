// intel.mts WAVES DIFF h1,h2 ["Plan name"]: one fixed Test Plan (default Intel cards), both build orders, on the 8 report rolls:
// (the four versions the Test Plans page picks the best of: tall or wide, set or varied)
// wins, the Anchor lost in each wave (average), and what got through. Stage 1b, Dec 27: used to tune the early waves. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const [waves, diff, hs, name] = process.argv.slice(2);
const L: any = await import(`${root}/src/data/level1.ts`); void waves; void apply;
const TP: any = await import(`${root}/src/balance/testPlans.ts`); const S: any = await import(`${root}/src/balance/sim.ts`); const BT: any = await import(`${root}/src/balance/labTypes.ts`);
// SEEDS=a,b,... replaces the 8 report rolls; ORDER=wide or tall runs one build order (stage 1b, W8-L4).
const ROLLS: number[] = process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : TP.TEST_PLAN_REPORT_SEEDS;
for (const h of hs.split(',')) { L.LEVELS['w8-l4'].balance[diff] = Number(h);
  for (const d of TP.plansFor('w8-l4', diff)) if (d.name === (name || 'Intel cards')) for (const order of (d.noUp ? ['wide'] : ['tall', 'wide'])) if (!process.env.ORDER || process.env.ORDER === order) for (const vary of [false, true]) {
    const plan = TP.buildTestPlan('w8-l4', d.wants, order, vary, d.noUp); let wins = 0; const leak: any = {}; const lost: number[] = []; let anchor = 0;
    for (const seed of ROLLS) {
      const r = S.simulateBattle({ levelId: 'w8-l4', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: BT.TARGET_ACCURACY_BY_DIFF[diff], dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true });
      if (r.win) wins++; anchor += r.finalAnchor / ROLLS.length; for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = +((leak[k] || 0) + v.count / ROLLS.length).toFixed(2);
      r.waves.forEach((w: any, i: number) => { if (i < 9) lost[i] = (lost[i] || 0) + w.anchorLost / ROLLS.length; });
    }
    console.log(waves.split('/').pop(), diff, h, d.name, order + (vary ? '/varied' : '/set'), `${wins}/${ROLLS.length}`, 'Anchor left', anchor.toFixed(1), 'lost by wave', lost.map((x) => x.toFixed(1)).join(' '), JSON.stringify(leak));
  } }
