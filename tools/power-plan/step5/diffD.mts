const P: any = await import(`${process.env.ROOT}/src/balance/planned/plannedLevels.ts`);
const L: any = await import(`${process.env.ROOT}/src/data/level1.ts`);
const D = L.DEFENDERS; const out = P.buildPowerPlanDefenders(true);
const rows: any[] = [];
for (const t of Object.keys(D)) {
  const a = D[t], b = out[t];
  a.levels.forEach((l: any, i: number) => { for (const k of Object.keys(l)) if (typeof l[k]==='number' && l[k] !== b.levels[i][k]) rows.push([t, 'L'+(i+1), k, l[k], b.levels[i][k], l.range]); });
  for (const s of ['a','b']) { const x = a.spec[s].stats, y = b.spec[s].stats; for (const k of new Set([...Object.keys(x), ...Object.keys(y)])) if (x[k] !== y[k]) rows.push([t, s, k, x[k], y[k], x.range ?? a.levels[2].range]); }
}
for (const r of rows) console.log(r.join('\t'));
