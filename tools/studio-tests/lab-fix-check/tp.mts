// tp.mts ROOT LEVEL : full Test Plans run, verdicts per plan and difficulty. Lab only.
const [root, levelId] = process.argv.slice(2);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const r = TP.runTestPlans({ runId: 1, levelIds: [levelId] });
const res = r.resultsByLevel[levelId];
const rows: any = {};
for (const [num, byD] of Object.entries<any>(res.plans)) for (const [d, c] of Object.entries<any>(byD)) {
  if (!c.available) continue; (rows[c.planName] ||= {})[d] = `${c.wins}/${c.total} a${Math.round(c.anchorPct*100)} ${c.verdict}`;
}
for (const [k, byD] of Object.entries<any>(res.extras || {})) for (const [d, c] of Object.entries<any>(byD)) {
  if (!c?.available) continue; (rows['x:' + (c.label || k)] ||= {})[d] = `${c.wins}/${c.total}${c.verdict ? ' ' + c.verdict : ''}`;
}
console.log(JSON.stringify({ level: levelId, ms: Math.round(r.elapsedMs), alarms: res.alarms || [], rows }));
