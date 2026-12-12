// W4-L4 Barnacle Wreck brief (Dec 12, 2026, Claude): builds a scratch LEVELS['w4-l4'] at run time from the real
// Siren Reef (Studio 19b5501: two roads, Harpoon, Laser, Tide Mortar, the healer rule) plus the locked planned
// Poison Fog, Barnacle Brute and Jelly Drifter, the word plan's pool, a sketched map and a wave file.
// Lab only; nothing here is game code. Env: MAP, EXCLUDE=a,b, FOG_JSON, BRUTE_JSON, JELLY_JSON.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) {
    const lv: any = L.LEVELS['w4-l4'];
    if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
    if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
    return L;
  }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const fog = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.fog)); delete fog.reward; delete fog.first; delete fog.problem;
  if (process.env.FOG_JSON) Object.assign(fog, JSON.parse(process.env.FOG_JSON));
  L.DEFENDERS.fog = fog;
  for (const c of ['barnaclebrute', 'jellydrifter']) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.BRUTE_JSON) Object.assign(L.CREATURES.barnaclebrute, JSON.parse(process.env.BRUTE_JSON));
  if (process.env.JELLY_JSON) Object.assign(L.CREATURES.jellydrifter, JSON.parse(process.env.JELLY_JSON));
  const P = PL.PLANNED_LEVELS['w4-l4'];
  const base = L.LEVELS['w4-l3'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w4-l4');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w4-l4', worldId: 'w4', num: 4, worldName: 'World 4: The Drowned Coast', name: 'Barnacle Wreck',
    vowels: ['oo', 'ew', 'ue'], runeRate: 0.32, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'fog'], lockedSpecs: { harpoon: 'a', laser: 'a', mortar: 'a' },
    waves: P.waves, balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W ? W.realWords : base.realWords, runes: W ? W.runes : base.runes, nextLevelId: undefined,
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mapFile = process.env.MAP || './map.json';
  const mu = new URL(mapFile, import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w4-l4'] = lv;
  return L;
}
