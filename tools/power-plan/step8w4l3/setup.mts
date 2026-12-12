// W4-L3 Siren Reef brief (Dec 11, 2026, Claude): builds a scratch LEVELS['w4-l3'] at run time from the real
// The Mirror Shoals (Studio eff4008: two roads, Harpoon, Laser, World 4 rules already in the game) plus the locked
// planned Mortar, Siren and Tide Runner, the word plan's pool, a sketched map and a wave file.
// BUILT=1 (stage 6): use the synced level as it is, roads and all (ROOT points at the synced Studio).
// Lab only; nothing here is game code. Env: MAP, EXCLUDE=a,b, MORTAR_JSON, SIREN_JSON, RUNNER_JSON.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) { // Dec 12 stage 6: the level as synced (traced roads, real waves); only EXCLUDE and an optional wave file apply
    const lv: any = L.LEVELS['w4-l3'];
    if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
    if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
    return L;
  }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const mo = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.mortar)); delete mo.reward; delete mo.first; delete mo.problem;
  if (process.env.MORTAR_JSON) Object.assign(mo, JSON.parse(process.env.MORTAR_JSON));
  L.DEFENDERS.mortar = mo;
  for (const c of ['siren', 'tiderunner']) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.SIREN_JSON) Object.assign(L.CREATURES.siren, JSON.parse(process.env.SIREN_JSON));
  if (process.env.RUNNER_JSON) Object.assign(L.CREATURES.tiderunner, JSON.parse(process.env.RUNNER_JSON));
  const P = PL.PLANNED_LEVELS['w4-l3'];
  const base = L.LEVELS['w4-l2'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w4-l3');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w4-l3', worldId: 'w4', num: 3, worldName: 'World 4: The Drowned Coast', name: 'Siren Reef',
    vowels: ['oi', 'oy', 'aw', 'au'], runeRate: 0.30, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'mortar'], lockedSpecs: { harpoon: 'a', laser: 'a', mortar: 'a' },
    waves: P.waves, balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W.realWords, runes: W.runes, nextLevelId: undefined,
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mapFile = process.env.MAP || './map.json';
  const mu = new URL(mapFile, import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w4-l3'] = lv;
  return L;
}
