import { DEFENDERS, CREATURES, LEVELS, ALL_DEFENDER_ORDER } from './scratch/src/data/level1';
const out: string[] = [];
const lv = Object.values(LEVELS) as any[];
const firstDef: any = {}, firstCr: any = {};
for (const L of lv) { for (const d of L.defenders) firstDef[d] ??= L.id; const waves = [...(L.waves||[]), ...Object.values(L.wavesByDifficulty||{}).flat()]; for (const w of waves as any[]) for (const g of w.groups) firstCr[g.type] ??= L.id; }
console.log(JSON.stringify({ defs: ALL_DEFENDER_ORDER.map(k => ({ k, first: firstDef[k], ...(DEFENDERS as any)[k] })), crs: Object.entries(CREATURES).map(([k, c]: any) => ({ k, first: firstCr[k] || 'none', ...c })) }));
