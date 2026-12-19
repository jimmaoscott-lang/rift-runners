// W6-L2 Hangar Nine brief (Dec 19, 2026, Claude): builds a scratch LEVELS['w6-l2'] at run time from the built W6-L1
// (Studio c77e4ae) with the planned Sonic Cannon, Jet Trooper and Riot Mech, world 6 pay and kill cap. Lab only.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, SONIC_JSON, JET_JSON, MECH_JSON (overrides), SCOUT (see scout.mts).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.sonic) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.sonic)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.sonic = r;
  }
  if (process.env.SONIC_JSON) { const o = JSON.parse(process.env.SONIC_JSON); if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(L.DEFENDERS.sonic.levels[i], x)); delete o.levels; } Object.assign(L.DEFENDERS.sonic, o); }
  for (const c of ['jettrooper', 'riotmech']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.JET_JSON) Object.assign(L.CREATURES.jettrooper, JSON.parse(process.env.JET_JSON));
  if (process.env.MECH_JSON) Object.assign(L.CREATURES.riotmech, JSON.parse(process.env.MECH_JSON));
  const P = PL.PLANNED_LEVELS['w6-l2'];
  const base = L.LEVELS['w6-l1'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w6-l2');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w6-l2', worldId: 'w6', worldName: 'World 6: Skyport Zero', num: 2, name: 'Hangar Nine',
    vowels: W.locks || base.vowels, runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'sonic'], lockedSpecs: { ...(base.lockedSpecs || {}) },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: Boolean(process.env.SEP), realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.lockGroups; delete lv.seal; delete lv.trapPower;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w6-l2'] = lv;
  return L;
}
