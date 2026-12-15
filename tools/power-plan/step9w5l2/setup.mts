// W5-L2 Lava Steps brief (Dec 15, 2026, Claude): builds a scratch LEVELS['w5-l2'] at run time from the built W5-L1
// (Studio a10568b) with the planned Rocket Launcher, Lava Drake and Cinder Swarm, locks er ir ur, rune share 0.28,
// Swarm Rockets locked (opens in World 6, the Power Plan reward). Lab only; nothing here is game code.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, DRAKE_JSON, SWARM_JSON, ROCKET_JSON, WAVES via the second argument.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.rocket) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.rocket)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.rocket = r;
  }
  if (process.env.ROCKET_JSON) Object.assign(L.DEFENDERS.rocket, JSON.parse(process.env.ROCKET_JSON));
  for (const c of ['lavadrake', 'cinderswarm']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.DRAKE_JSON) Object.assign(L.CREATURES.lavadrake, JSON.parse(process.env.DRAKE_JSON));
  if (process.env.SWARM_JSON) Object.assign(L.CREATURES.cinderswarm, JSON.parse(process.env.SWARM_JSON));
  const P = PL.PLANNED_LEVELS['w5-l2'];
  const base = L.LEVELS['w5-l1'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w5-l2');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w5-l2', num: 2, name: 'Lava Steps',
    vowels: ['er', 'ir', 'ur'], runeRate: 0.28, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'rocket'], lockedSpecs: { ...(base.lockedSpecs || {}), rocket: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w5-l2'] = lv;
  return L;
}
