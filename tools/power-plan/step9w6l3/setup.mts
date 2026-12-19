// W6-L3 Cloud Deck brief (Dec 19, 2026, Claude): builds a scratch LEVELS['w6-l3'] at run time from the built W6-L2
// (Studio 6ead68e) with the planned Radar Tower, Cloud Ray and Storm Mech, world 6 pay and kill cap. Lab only.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, RADAR_JSON, RAY_JSON, MECH_JSON (overrides), NO_EASYVIS (Cloud Ray hidden on Easy too).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.radar) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.radar)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.radar = r;
  }
  if (process.env.RADAR_JSON) { const o = JSON.parse(process.env.RADAR_JSON); if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(L.DEFENDERS.radar.levels[i], x)); delete o.levels; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(L.DEFENDERS.radar.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(L.DEFENDERS.radar, o); }
  for (const c of ['cloudray', 'stormmech']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (!process.env.NO_EASYVIS) L.CREATURES.cloudray.camoEasyVisible = true;
  if (process.env.RAY_JSON) Object.assign(L.CREATURES.cloudray, JSON.parse(process.env.RAY_JSON));
  if (process.env.MECH_JSON) Object.assign(L.CREATURES.stormmech, JSON.parse(process.env.MECH_JSON));
  const P = PL.PLANNED_LEVELS['w6-l3'];
  const base = L.LEVELS['w6-l2'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w6-l3');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w6-l3', worldId: 'w6', worldName: 'World 6: Skyport Zero', num: 3, name: 'Cloud Deck',
    vowels: W.locks || base.vowels, runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'radar'], lockedSpecs: { ...(base.lockedSpecs || {}) },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: Boolean(process.env.SEP), realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.lockGroups; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w6-l3'] = lv;
  return L;
}
