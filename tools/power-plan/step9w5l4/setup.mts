// W5-L4 Charger Ridge brief (Dec 17, 2026, Claude): builds a scratch LEVELS['w5-l4'] at run time from the built W5-L3
// (Studio 409fc2f) with the planned Shock Trap, Rock Charger and Ember Hound, locks air are ear eer, rune share 0.32.
// The charge rule is added to the scratch sim.ts by patch_charge.py (Dec 17, second half). separateRoads: true (the robot
// splits towers between the two roads). Lab only; nothing here is game code.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, CHARGER_JSON, HOUND_JSON, TRAP_JSON, WAVES via the second argument.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.shocktrap) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.shocktrap)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.shocktrap = r;
  }
  if (process.env.TRAP_JSON) Object.assign(L.DEFENDERS.shocktrap, JSON.parse(process.env.TRAP_JSON));
  for (const c of ['rockcharger', 'emberhound']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.CHARGER_JSON) Object.assign(L.CREATURES.rockcharger, JSON.parse(process.env.CHARGER_JSON));
  if (process.env.HOUND_JSON) Object.assign(L.CREATURES.emberhound, JSON.parse(process.env.HOUND_JSON));
  const P = PL.PLANNED_LEVELS['w5-l4'];
  const base = L.LEVELS['w5-l3'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w5-l4');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w5-l4', num: 4, name: 'Charger Ridge',
    vowels: ['air', 'are', 'ear', 'eer'], runeRate: 0.32, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'shocktrap'], lockedSpecs: { ...(base.lockedSpecs || {}) },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: true, realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w5-l4'] = lv;
  return L;
}
