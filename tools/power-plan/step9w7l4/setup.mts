// W7-L4 Shifting Sands brief (Dec 24, 2026, Claude): builds a scratch LEVELS['w7-l4'] at run time from the built W7-L3
// (Studio dfa11ff) with the planned Ion Beam, Sand Wraith and Shadow Twin. Lab only; nothing here is game code.
// Needs patch_phase.py on the scratch copy. Ion Storm is locked (UNLOCKA=1 opens it).
// Env: MAP (default ./map.json), EXCLUDE=a,b, ION_JSON, WRAITH_JSON, TWIN_JSON, BREAK (seconds a wraith stays solid).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) {
    const lv = L.LEVELS['w7-l4'], ex = (process.env.EXCLUDE || '').split(',').filter(Boolean);
    if (ex.length) lv.defenders = lv.defenders.filter((d: string) => !ex.includes(d));
    return L;
  }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.ion) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.ion)); delete r.reward; delete r.first; delete r.problem;
    r.levels.forEach((x: any) => { x.hitsAir = true; });
    if (process.env.BREAK) r.breaksPhase = Number(process.env.BREAK);
    L.DEFENDERS.ion = r;
  }
  if (process.env.ION_JSON) { const o = JSON.parse(process.env.ION_JSON); const A = L.DEFENDERS.ion; if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(A.levels[i], x)); delete o.levels; } if (o.all) { for (const x of [...A.levels, A.spec.a.stats, A.spec.b.stats]) Object.assign(x, o.all); delete o.all; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['sandwraith', 'shadowtwin']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  L.CREATURES.shadowtwin.camoEasyVisible = true;
  if (process.env.WRAITH_JSON) Object.assign(L.CREATURES.sandwraith, JSON.parse(process.env.WRAITH_JSON));
  if (process.env.TWIN_JSON) Object.assign(L.CREATURES.shadowtwin, JSON.parse(process.env.TWIN_JSON));
  const P = PL.PLANNED_LEVELS['w7-l4'];
  const base = L.LEVELS['w7-l3'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w7-l4', worldId: 'w7', worldName: 'World 7: The Sunken Vault', num: 4, name: 'Shifting Sands',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'ion'], lockedSpecs: process.env.UNLOCKA ? { arclance: 'a', gammaray: 'a' } : { arclance: 'a', gammaray: 'a', ion: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders; delete lv.sharesFirstRift;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w7-l4'] = lv;
  return L;
}
