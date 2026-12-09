// W3-L5 The Silver Crown brief (Dec 9, 2026, Claude): puts the planned Flak Cannon, Storm Hawk and Ice Gargoyle,
// the sketched map (H2) and a wave draft into a scratch copy at run time. Lab only; nothing here is game code.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const defs = PD.PLANNED_DEFENDERS ?? PD.PLANNED_DEFS ?? PD.default;
  const crs = PC.PLANNED_CREATURES ?? PC.default;
  const f = JSON.parse(JSON.stringify(defs.flak));
  delete f.reward; delete f.first; delete f.problem;
  // Storm Flak opens in World 4 (reward rule): the Lab may buy only Seeker Flak here.
  if (!process.env.STORMFLAK) f.spec.a = JSON.parse(JSON.stringify(f.spec.b)), f.spec.a.id = 'a';
  L.DEFENDERS.flak = f;
  for (const c of ['stormhawk', 'icegargoyle']) { const x = JSON.parse(JSON.stringify(crs[c])); delete x.first; L.CREATURES[c] = x; }
  const lv = L.LEVELS['w3-l5'];
  const m = JSON.parse(fs.readFileSync(new URL('./map_h2.json', import.meta.url), 'utf8'));
  Object.assign(lv, m);
  if (!process.env.NOFLAK) lv.defenders = [...L.LEVELS['w3-l4'].defenders, 'flak'];
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  return L;
}
