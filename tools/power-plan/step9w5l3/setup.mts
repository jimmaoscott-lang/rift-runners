// W5-L3 Obsidian Hall brief (Dec 16, 2026, Claude): builds a scratch LEVELS['w5-l3'] at run time from the built W5-L2
// (Studio 0ea83e6) with the planned Prism Tower, Obsidian Knight and Smoke Phantom, locks ore oar w-rule, rune share 0.30,
// Rainbow Prism locked (opens in World 6, the Power Plan reward). Lab only; nothing here is game code.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, KNIGHT_JSON, PHANTOM_JSON, PRISM_JSON, WAVES via the second argument.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.prism) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.prism)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.prism = r;
  }
  if (process.env.PRISM_JSON) Object.assign(L.DEFENDERS.prism, JSON.parse(process.env.PRISM_JSON));
  for (const c of ['obsidianknight', 'smokephantom']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.KNIGHT_JSON) Object.assign(L.CREATURES.obsidianknight, JSON.parse(process.env.KNIGHT_JSON));
  // Claude's call (Dec 16): on Easy a Smoke Phantom is plainly visible, the Pirate Wraith rule (S-204).
  L.CREATURES.smokephantom.camoEasyVisible = true;
  if (process.env.PHANTOM_JSON) Object.assign(L.CREATURES.smokephantom, JSON.parse(process.env.PHANTOM_JSON));
  const P = PL.PLANNED_LEVELS['w5-l3'];
  const base = L.LEVELS['w5-l2'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w5-l3');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w5-l3', num: 3, name: 'Obsidian Hall',
    vowels: ['ore', 'oar', 'w_rule'], runeRate: 0.30, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'prism'], lockedSpecs: { ...(base.lockedSpecs || {}), prism: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w5-l3'] = lv;
  return L;
}
