// W4-L1 Saltglass Shore brief (Dec 10, 2026, Claude): builds a scratch LEVELS['w4-l1'] at run time from the
// locked planned data (Harpoon Gun, Reef Crab, Gull Swarm, start 580, World 4 economy), the brief's map
// (two rift openings, needs patch_multi.py) and a wave file. Lab only; nothing here is game code.
// Env: MAP (map json), EXCLUDE=a,b, HARPOON_* overrides, NOHARPOON.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const defs = PD.PLANNED_DEFENDERS; const crs = PC.PLANNED_CREATURES;
  const h = JSON.parse(JSON.stringify(defs.harpoon)); delete h.reward; delete h.first; delete h.problem;
  if (process.env.HARPOON_JSON) Object.assign(h, JSON.parse(process.env.HARPOON_JSON));
  L.DEFENDERS.harpoon = h;
  for (const c of ['reefcrab', 'gullswarm']) { const x = JSON.parse(JSON.stringify(crs[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.CRAB_JSON) Object.assign(L.CREATURES.reefcrab, JSON.parse(process.env.CRAB_JSON));
  if (process.env.GULL_JSON) Object.assign(L.CREATURES.gullswarm, JSON.parse(process.env.GULL_JSON));
  const P = PL.PLANNED_LEVELS['w4-l1'];
  const base = L.LEVELS['w3-l6'];
  const words = JSON.parse(fs.readFileSync(new URL('./w4l1_words.json', import.meta.url), 'utf8'));
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w4-l1', worldId: 'w4', num: 1, worldName: 'World 4: The Drowned Coast', name: 'Saltglass Shore',
    vowels: ['ee', 'ea', 'ai', 'ay'], runeRate: 0.25, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'harpoon'], lockedSpecs: { harpoon: 'a' },
    waves: P.waves, balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: words.real, runes: words.runes, nextLevelId: undefined,
  };
  delete lv.cutscenes;
  const mapFile = process.env.MAP || './map.json';
  if (fs.existsSync(new URL(mapFile, import.meta.url))) Object.assign(lv, JSON.parse(fs.readFileSync(new URL(mapFile, import.meta.url), 'utf8')));
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; if (w.finalBoost) lv.finalBoost = w.finalBoost; }
  if (process.env.NOHARPOON) lv.defenders = lv.defenders.filter((d: string) => d !== 'harpoon');
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w4-l1'] = lv;
  return L;
}
