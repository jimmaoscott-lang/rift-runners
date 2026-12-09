const ROOT = process.env.ROOT!;
const PL: any = await import(`${ROOT}/src/balance/planned/plannedLevels.ts`);
const PC: any = await import(`${ROOT}/src/balance/planned/plannedCreatures.ts`);
for (const id of process.argv.slice(2)) {
  const lv = PL.PLANNED_LEVELS[id]; const tot: Record<string, number> = {};
  lv.waves.forEach((w: any, i: number) => { console.log(id, 'wave', i + 1, 'hp', w.hp, w.groups.map((g: any) => g.type + 'x' + g.count).join(' ')); for (const g of w.groups) tot[g.type] = (tot[g.type] || 0) + g.count; });
  console.log(id, 'TOTAL', JSON.stringify(tot));
  for (const k of Object.keys(tot)) { const c = PC.PLANNED_CREATURES[k]; if (c) console.log('  ', k, JSON.stringify({hp:c.hp,speed:c.speed,armor:c.armor,flying:c.flying,camo:c.camo,phase:c.phase,split:c.splitInto??c.split,splitCount:c.splitCount})); }
}
