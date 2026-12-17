// W5-L5 Titan Forge brief (Dec 17, 2026, Claude): builds a scratch LEVELS['w5-l5'] at run time from the built W5-L4
// (Studio 3540788) with the planned Plasma Cannon, the Ashfall Titan and the Fire Elemental, locks ar or er air (each
// counting every spelling of its sound: see the brief), rune share 0.30. The Titan's Eruption is added to the scratch sim.ts
// by patch_titan.py. Lab only; nothing here is game code.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, TITAN_JSON, ELEM_JSON, PLASMA_JSON, ELEM_SLIP=1 (Golems can not
// hold Fire Elementals), SEP=1 (separateRoads).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.plasma) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.plasma)); delete r.reward; delete r.first; delete r.problem;
    r.damageType = 'physical'; // brief decision: the plasma blast is a blast, so fireproof creatures take it (section 3)
    L.DEFENDERS.plasma = r;
  }
  if (process.env.PLASMA_JSON) Object.assign(L.DEFENDERS.plasma, JSON.parse(process.env.PLASMA_JSON));
  for (const c of ['ashtitan', 'fireelemental']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  L.CREATURES.ashtitan.noHold = true;
  if (process.env.ELEM_SLIP) L.CREATURES.fireelemental.noHold = true;
  if (process.env.TITAN_JSON) Object.assign(L.CREATURES.ashtitan, JSON.parse(process.env.TITAN_JSON));
  if (process.env.ELEM_JSON) Object.assign(L.CREATURES.fireelemental, JSON.parse(process.env.ELEM_JSON));
  const P = PL.PLANNED_LEVELS['w5-l5'];
  const base = L.LEVELS['w5-l4'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w5-l5');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w5-l5', num: 5, name: 'Titan Forge',
    vowels: ['ar', 'or', 'er', 'air'], runeRate: 0.30, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'plasma'], lockedSpecs: { ...(base.lockedSpecs || {}), plasma: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: Boolean(process.env.SEP), realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  (globalThis as any).__LOCK_GROUPS = { ore: 'or', oar: 'or', ir: 'er', ur: 'er', are: 'air' };
  L.LEVELS['w5-l5'] = lv;
  return L;
}
