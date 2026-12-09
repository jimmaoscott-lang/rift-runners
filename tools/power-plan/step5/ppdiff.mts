const A: any = (await import(`/tmp/s5/studio/src/balance/planned/plannedLevels.ts`)).buildPowerPlanDefenders(true);
const B: any = (await import(`/tmp/s5/new/src/balance/planned/plannedLevels.ts`)).buildPowerPlanDefenders(true);
let n = 0;
for (const t of Object.keys(A)) {
  const cmp = (x: any, y: any, w: string) => { for (const k of new Set([...Object.keys(x), ...Object.keys(y)])) if (typeof x[k] === 'number' && x[k] !== y[k]) { n++; console.log(t, w, k, x[k].toFixed(3), y[k], ((y[k]/x[k]-1)*100).toFixed(2)+'%'); } };
  A[t].levels.forEach((l: any, i: number) => cmp(l, B[t].levels[i], 'L'+(i+1)));
  cmp(A[t].spec.a.stats, B[t].spec.a.stats, 'a'); cmp(A[t].spec.b.stats, B[t].spec.b.stats, 'b');
}
console.log('changed numbers:', n, 'towers', Object.keys(A).length, Object.keys(B).length);
