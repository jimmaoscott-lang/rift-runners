// Prints the W4-L5 tower list with cost, upgrade costs, specialty names and costs, range and damage, as JSON.
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const lvl = L.LEVELS ? L.LEVELS['w4-l5'] : L.W4_LEVEL5;
const out: any = {};
for (const t of L.W4_LEVEL5.defenders) { const d = L.DEFENDERS[t]; if (!d) continue;
  out[t] = { name: d.name, cost: d.cost, upgradeCosts: d.upgradeCosts ?? d.up ?? d.upgrades?.map((u: any) => u.cost), range: d.range, damage: d.damage, rate: d.fireRate ?? d.rate, behavior: d.behavior, targets: d.targets,
    specs: d.specs ? Object.fromEntries(Object.entries<any>(d.specs).map(([k, s]) => [k, { name: s.name, cost: s.cost, desc: s.description ?? s.desc }])) : undefined, desc: d.description ?? d.desc }; }
console.log(JSON.stringify(out, null, 1));
