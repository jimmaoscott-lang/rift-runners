const S: any = await import(`${process.env.NEW}/src/balance/sim.ts`);
const { PLAN } = await import('./plan.mts');
const probe = (plan: any[]) => S.simulateBattle({ levelId: 'w4-l5', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
const base = PLAN.slice(0, 8).map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] }));
for (const [type, tu, tv] of [['frost', 0.76, 0.40], ['mortar', 0.56, 0.40]] as const) {
  const c: any[] = [];
  for (let du = -0.12; du <= 0.12; du += 0.01) for (let dv = -0.15; dv <= 0.15; dv += 0.015) c.push({ u: +(tu + du).toFixed(4), v: +(tv + dv).toFixed(4), d: Math.hypot(du * 1400, dv * 782) });
  c.sort((a, b) => a.d - b.d);
  for (const p of c) { if (probe([...base, { type, position: { u: p.u, v: p.v }, buyBeforeWave: 1 }]).length === 0) { console.log(type, p.u, p.v); break; } }
}
