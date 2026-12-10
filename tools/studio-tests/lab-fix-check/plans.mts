// plans.mts ROOT LEVEL : which towers each test plan uses (Normal), and Intel coverage. Lab only.
import * as fs from 'fs';
const [root, levelId] = process.argv.slice(2);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const lv = L.LEVELS[levelId];
const src = fs.readFileSync(`${root}/src/balance/testPlans.ts`, 'utf8');
const intelBlock = src.slice(src.indexOf('const INTEL'), src.indexOf('};', src.indexOf('const INTEL')));
const intelKeys = [...intelBlock.matchAll(/^\s+(\w+):/gm)].map((m) => m[1]);
const crs = new Set<string>();
for (const d of L.DIFFICULTY_ORDER) for (const w of L.getLevelWaves(lv, d)) for (const g of w.groups) crs.add(g.type);
const out: any = { level: levelId, defenders: lv.defenders.join(' '), missingIntel: [...crs].filter((c) => !intelKeys.includes(c)) };
for (const def of TP.plansFor(levelId, 'normal')) {
  if (![1, 8, 9, 10, 11].includes(def.num)) continue;
  const m: any = {}; for (const w of def.wants || []) m[w.type] = (m[w.type] || 0) + 1;
  out[def.name] = def.wants ? Object.entries(m).map(([k, v]) => `${k}${v}`).join(' ') : 'off';
}
console.log(JSON.stringify(out));
