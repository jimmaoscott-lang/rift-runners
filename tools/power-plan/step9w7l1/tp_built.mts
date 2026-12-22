// tp_built.mts DIFF HEALTH: tp_one.mts on the level as the game file has it (no setup). Several can run side by side.
const root = process.env.ROOT!; const [diff, h] = process.argv.slice(2);
const L: any = await import(`${root}/src/data/level1.ts`);
if (h) L.LEVELS['w7-l1'].balance[diff] = Number(h);
L.DIFFICULTY_ORDER.splice(0, L.DIFFICULTY_ORDER.length, diff);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const r = TP.runTestPlans({ runId: 1, levelIds: ['w7-l1'] }).resultsByLevel['w7-l1'];
console.log(diff, h, Object.values<any>(r.plans).map((b: any) => b[diff]).filter((c: any) => c?.available).map((c: any) => `${c.planName} ${c.wins}/${c.total}`).join(', '), JSON.stringify(TP.missingIntel('w7-l1')));
