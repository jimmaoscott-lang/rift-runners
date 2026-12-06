// S-124 check: prints the card slots getGapExtra gives on a 7-wave level for sample levels.
// Usage: ROOT=/path/to/copy tsx schedule_check.mts (or bundle with tools/lab-speed/bundle.sh)
const ROOT = process.env.ROOT!;
const R = await import(`${ROOT}/src/balance/readingExtras.ts`);
for (const [w,n] of [[3,5],[4,1],[4,5],[5,1],[5,2],[6,1],[8,5]]) {
  const rule = R.getReadingExtrasRule({ worldId: 'w'+w, num: n, id: `w${w}-l${n}` } as any);
  const row = rule ? [2,3,4,5,6,7,8,9].map(k => `${k}:${R.getGapExtra(rule,k,7)??'-'}`).join(' ') : 'none';
  console.log(`w${w}-l${n}`, rule?.cards, rule?.seal, row);
}
const r8 = R.getReadingExtrasRule({ worldId: 'w4', num: 1, id: 'x' } as any);
console.log('w4 with 10 waves', [2,3,4,5,6,7,8,9,10].map(k=>`${k}:${R.getGapExtra(r8,k,10)??'-'}`).join(' '));
