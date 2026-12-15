// dump_plan.mts: prints the locked Power Plan's W5-L2 level (waves, start, health) and the built W5-L1 waves. Lab only.
const root = process.env.ROOT || '/home/claude/tests/scratch';
const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const P = PL.PLANNED_LEVELS['w5-l2'];
console.log(JSON.stringify({ start: P.startCrystals, balance: P.balance, anchor: P.anchor, keys: Object.keys(P) }));
for (const w of P.waves) console.log(w.hp, w.groups.map((g: any) => `${g.count} ${g.type}${g.delay ? ' d' + g.delay : ''}`).join(', '));
const b = L.LEVELS['w5-l1'];
console.log('W5-L1 built: start', b.startCrystals, 'balance', JSON.stringify(b.balance), 'anchor', b.anchor);
for (const w of b.waves) console.log(w.hp, w.groups.map((g: any) => `${g.count} ${g.type} ${g.path || ''}`).join(', '));
console.log('defenders', b.defenders.join(','));
