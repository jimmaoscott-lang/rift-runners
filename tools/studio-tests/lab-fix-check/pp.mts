// pp.mts ROOT LEVEL DIFF MODE SCALE : one Power Plan cell. Lab only.
const [root, levelId, diff, mode, scale] = process.argv.slice(2);
const PR: any = await import(`${root}/src/balance/powerPlanRunner.ts`);
const r = await PR.runPowerPlan({ config: { levelId, difficulty: diff, balanceScale: Number(scale), mode } });
const cs: any = r.combatSummary;
console.log(JSON.stringify({ level: levelId, diff, mode, lab: [Math.round(r.labWinRate*100), Math.round(r.labAnchorPct*100)], best: [Math.round(r.bestWinRate*100), Math.round(r.bestAnchorPct*100)], good: [Math.round(r.goodWinRate*100), Math.round(r.goodAnchorPct*100)], ramp: r.rampStatus, share: cs.weapons.slice(0,6).map((w: any) => `${w.weaponId}:${Math.round(w.damageSharePct)}`).join(' '), ms: Math.round(r.elapsedMs) }));
