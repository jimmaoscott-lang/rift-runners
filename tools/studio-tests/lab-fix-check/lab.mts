import { createRequire } from 'module'; const require = createRequire(import.meta.url);
// lab.mts ROOT LEVEL : main Lab run for one level (seed 101). Lab only.
const [root, levelId] = process.argv.slice(2);
const LR: any = await import(`${root}/src/balance/labRunner.ts`);
const r = LR.runBalanceLab({ runId: 1, levelIds: [levelId] });
const lv: any = r.resultsByLevel[levelId];
const cells = Object.values(lv.cells).flatMap((m: any) => Object.values(m)).filter((c: any) => c && c.isTarget);
require('fs').writeFileSync(process.argv[4] || '/dev/null', JSON.stringify(lv));
console.log(JSON.stringify({ level: levelId, ms: Math.round(r.elapsedMs), cells: cells.map((c: any) => `${c.difficulty}: any ${Math.round(c.anyPlanWinRate*100)} good/best ${Math.round(c.winRate*100)} anchor ${Math.round(c.anchorPct*100)} ${c.targetStatus || ''}`) }));
