// W3-L6 Stormspire Keep brief (Dec 10, 2026, Claude): puts the planned Flamethrower, Frostfang Wyrm and Frost Witch,
// the sketched map (K5) and a wave draft into a scratch copy at run time. Lab only; nothing here is game code.
// The scratch sim.ts must be patched first with patch_sim.py (Frost Ward, Frost Breath, Witch calls).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const defs = PD.PLANNED_DEFENDERS ?? PD.PLANNED_DEFS ?? PD.default;
  const crs = PC.PLANNED_CREATURES ?? PC.default;
  const f = JSON.parse(JSON.stringify(defs.flame));
  delete f.reward; delete f.first; delete f.problem;
  // Firestorm opens in World 4 (reward rule): the Lab may buy only Blue Flame here.
  if (!process.env.FIRESTORM) f.spec.a = JSON.parse(JSON.stringify(f.spec.b)), f.spec.a.id = 'a';
  L.DEFENDERS.flame = f;
  for (const c of ['frostwyrm', 'frostwitch']) { const x = JSON.parse(JSON.stringify(crs[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.WYRM_HP) L.CREATURES.frostwyrm.hp = Number(process.env.WYRM_HP);
  if (process.env.WYRM_ARMOR) L.CREATURES.frostwyrm.armor = Number(process.env.WYRM_ARMOR);
  if (process.env.WITCH_HP) L.CREATURES.frostwitch.hp = Number(process.env.WITCH_HP);
  const lv = L.LEVELS['w3-l6'];
  const m = JSON.parse(fs.readFileSync(new URL(process.env.MAP || './map_k5.json', import.meta.url), 'utf8'));
  Object.assign(lv, m);
  if (!process.env.NOFLAME) lv.defenders = [...L.LEVELS['w3-l5'].defenders, 'flame'];
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; if (w.finalBoost) lv.finalBoost = w.finalBoost; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  return L;
}
