// W5-L1 Cinder Gate brief (Dec 15, 2026, Claude): builds a scratch LEVELS['w5-l1'] at run time from the built
// W4-L5 (Studio 5a8080d) with World 5 rules, the planned Cryo Cannon, Magma Slug and Ash Imp, the World 5 reward
// upgrades open (Chain Harpoon, Twin Laser, Cluster Mortar), Deep Freeze locked. Lab only; nothing here is game code.
// The scratch copy also carries patch_lab.py (fireproof, frost stops regrowth, no traps on a bridge).
// Dec 15 (stage 1b): a waves file's wavesEasy list now goes to wavesByDifficulty.easy (before, Easy silently used the full
// flocks unless waves_v4easy.json was passed). Use MAP=./map_traced.json for the traced map.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, SLUG_JSON, IMP_JSON, CRYO_JSON, SEP=1 (separateRoads), NOCAMO=1 (Pirate Wraiths visible: the Golem test).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const cryo = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.cryo)); delete cryo.reward; delete cryo.first; delete cryo.problem;
  if (process.env.CRYO_JSON) Object.assign(cryo, JSON.parse(process.env.CRYO_JSON));
  // Stage 2 (Dec 15): once the scratch copy has the built Cryo Cannon and creatures (S-235, S-236), keep them.
  if (!L.DEFENDERS.cryo || process.env.CRYO_JSON) L.DEFENDERS.cryo = { ...cryo, ...(L.DEFENDERS.cryo || {}), ...(process.env.CRYO_JSON ? JSON.parse(process.env.CRYO_JSON) : {}) };
  if (!L.CREATURES.magmaslug) {
    for (const c of ['magmaslug', 'ashimp']) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
    L.CREATURES.magmaslug.frostStopsRegen = true;
  }
  if (process.env.SLUG_JSON) Object.assign(L.CREATURES.magmaslug, JSON.parse(process.env.SLUG_JSON));
  if (process.env.IMP_JSON) Object.assign(L.CREATURES.ashimp, JSON.parse(process.env.IMP_JSON));
  const P = PL.PLANNED_LEVELS['w5-l1'];
  const base = L.LEVELS['w4-l5'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w5-l1');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w5-l1', worldId: 'w5', num: 1, worldName: 'World 5: Ashfall', name: 'Cinder Gate',
    vowels: ['ar', 'or'], runeRate: 0.25, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders.filter((d: string) => d !== 'net'), 'cryo'], lockedSpecs: { cryo: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W.realWords, runes: W.runes, nextLevelId: undefined, separateRoads: Boolean(process.env.SEP), waterPolys: [],
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.NOCAMO) L.CREATURES.piratewraith = { ...L.CREATURES.piratewraith, camo: false };
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w5-l1'] = lv;
  return L;
}
