// Prints the planned waves (creature counts per wave) for the levels given. Usage: ROOT=... waves_dump.mjs w8-l1,w8-l4
const ROOT = process.env.ROOT!;
const { PLANNED_LEVELS } = await import(`${ROOT}/src/balance/planned/plannedLevels.ts`);
for (const id of process.argv[2].split(',')) {
  const L = PLANNED_LEVELS[id];
  console.log(`${id} ${L.name} borrowed ${L.borrowedFrom} newest ${L.newestTower} start ${L.startCrystals}`);
  L.waves.forEach((w: any, i: number) => console.log(`  W${i + 1} hp${w.hp}: ` + w.groups.map((g: any) => `${g.type}x${g.count}`).join(' ')));
}
