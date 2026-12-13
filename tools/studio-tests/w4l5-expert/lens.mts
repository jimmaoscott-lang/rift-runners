const N: any = await import(`${process.env.NEW}/src/balance/bot.ts`);
const BL: any = await import(`${process.env.NEW}/src/balance/labRunner.ts`);
const BT: any = await import(`${process.env.NEW}/src/balance/labTypes.ts`);
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const r = N.runBalanceBot({ levelId: 'w4-l5', difficulty: 'expert', readingAccuracy: 1, randomPlans: 60, topK: 4, refineRounds: 1, mutationsPerPlan: 2, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed: 101, robotMode: 'mr_scott', overrideBalanceScale: 0.2 });
const lens = r.optimal.plan.filter((p: any) => p.type === 'lens');
console.log('lenses in best plan:', lens.length, JSON.stringify(lens.map((p: any) => [p.position, p.buyBeforeWave])));
