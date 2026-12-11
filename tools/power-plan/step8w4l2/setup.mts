// W4-L2 The Mirror Shoals brief (Dec 11, 2026, Claude): builds a scratch LEVELS['w4-l2'] at run time from the
// real Saltglass Shore (Studio c5ed3b8: two roads, Harpoon, World 4 rules already in the game) plus the locked
// planned Laser Turret, Mirror Crab and Deep Lurker, the word plan's pool, a sketched map and a wave file.
// BUILT=1 (stage 6): use the synced level as it is, roads and all (ROOT points at the synced Studio).
// Lab only; nothing here is game code. Env: MAP, EXCLUDE=a,b, LASER_JSON, MCRAB_JSON, LURKER_JSON.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) { // Dec 11 stage 6: the level as synced (traced roads, real waves); only EXCLUDE and an optional wave file apply
    const lv: any = L.LEVELS['w4-l2'];
    if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
    if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
    return L;
  }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const lz = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.laser)); delete lz.reward; delete lz.first; delete lz.problem;
  if (process.env.LASER_JSON) Object.assign(lz, JSON.parse(process.env.LASER_JSON));
  L.DEFENDERS.laser = lz;
  for (const c of ['mirrorcrab', 'deeplurker']) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.MCRAB_JSON) Object.assign(L.CREATURES.mirrorcrab, JSON.parse(process.env.MCRAB_JSON));
  if (process.env.LURKER_JSON) Object.assign(L.CREATURES.deeplurker, JSON.parse(process.env.LURKER_JSON));
  const P = PL.PLANNED_LEVELS['w4-l2'];
  const base = L.LEVELS['w4-l1'];
  const words = JSON.parse(fs.readFileSync(new URL('./w4l2_words.json', import.meta.url), 'utf8'));
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w4-l2', worldId: 'w4', num: 2, worldName: 'World 4: The Drowned Coast', name: 'The Mirror Shoals',
    vowels: ['igh', 'oa', 'ow', 'ou'], runeRate: 0.28, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'laser'], lockedSpecs: { harpoon: 'a', laser: 'a' },
    waves: P.waves, balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: words.real, runes: words.runes, nextLevelId: undefined,
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mapFile = process.env.MAP || './map.json';
  const mu = new URL(mapFile, import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w4-l2'] = lv;
  return L;
}
