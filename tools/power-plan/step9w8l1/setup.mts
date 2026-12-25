// W8-L1 Rift Edge brief (Dec 25, 2026, Claude): builds a scratch LEVELS['w8-l1'] at run time from the built W7-L5
// (Studio 41341d5) with the planned Photon Cannon, Rift Wraith and Void Hulk. Lab only; nothing here is game code.
// Env: MAP (default ./map.json), EXCLUDE=a,b, PHOTON_JSON, WRAITH_JSON, HULK_JSON, PHOTON_LIM, BUILT=1.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) { const lv = L.LEVELS['w8-l1']; if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d)); return L; }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.photon) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.photon)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.photon = r;
  }
  if (process.env.PHOTON_LIM) L.DEFENDER_FIELD_LIMITS.photon = Number(process.env.PHOTON_LIM);
  if (process.env.PHOTON_JSON) { const o = JSON.parse(process.env.PHOTON_JSON); const A = L.DEFENDERS.photon; const all = [...A.levels, A.spec.a.stats, A.spec.b.stats];
    if (o.dmgX) { for (const x of all) x.dmg = +(x.dmg * o.dmgX).toFixed(1); delete o.dmgX; } if (o.all) { for (const x of all) Object.assign(x, o.all); delete o.all; }
    if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['riftwraith', 'voidhulk']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.WRAITH_JSON) Object.assign(L.CREATURES.riftwraith, JSON.parse(process.env.WRAITH_JSON));
  if (process.env.HULK_JSON) Object.assign(L.CREATURES.voidhulk, JSON.parse(process.env.HULK_JSON));
  const P = PL.PLANNED_LEVELS['w8-l1'];
  const base = L.LEVELS['w7-l5'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w8-l1', worldId: 'w8', worldName: 'World 8: The Rift Core', num: 1, name: 'Rift Edge',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'photon'], lockedSpecs: {},
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  for (const k of ['cutscenes', 'backdropImage', 'boss', 'seal', 'trapPower', 'scoutReports', 'battleOrders', 'sharesFirstRift', 'finalBoost']) delete lv[k];
  if (base.finalBoost !== undefined) lv.finalBoost = L.LEVELS['w7-l1'].finalBoost;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w8-l1'] = lv;
  return L;
}
