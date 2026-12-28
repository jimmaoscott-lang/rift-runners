// W8-L5 Heart of the Rift brief (Dec 28, 2026, Claude): builds a scratch LEVELS['w8-l5'] at run time from the BUILT W8-L4
// (Studio eabd3b4) with the planned Photon Fortress, Rift Champion and the Heart of the Rift. Lab only; nothing here is game code.
// Needs patch_heart.py on the scratch copy (the Heart's call through the side rifts).
// Env: MAP (default ./map.json), EXCLUDE=a,b, FORT_JSON (dmgX, all, spec, rest), CHAMP_JSON, HEART_JSON, HEART_HP, LIMS='{"tower":n}'.
import * as fs from 'fs';
export const HEART_HP = 6000;
// No limit (Dec 28, after Mr. Scott's answer; results/fortress_limit.txt). Every run in the brief before that used 1: LIMS='{"fortress":1}'.
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const S: any = await import(`${root}/src/balance/sim.ts`);
  if (!L.DEFENDERS.fortress) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.fortress)); delete r.reward; delete r.first; delete r.problem; r.spec.b.stats.splash = 5; L.DEFENDERS.fortress = r; // brief: Final Light's blast is 5 wide, the plan said 4 (weaker than the tower it is built on)
  }
  if (process.env.LIMS) Object.assign(S.DEFENDER_FIELD_LIMITS, JSON.parse(process.env.LIMS));
  if (process.env.FORT_JSON) { const o = JSON.parse(process.env.FORT_JSON); const A = L.DEFENDERS.fortress; const all = [...A.levels, A.spec.a.stats, A.spec.b.stats];
    if (o.dmgX) { for (const x of all) x.dmg = +(x.dmg * o.dmgX).toFixed(1); delete o.dmgX; } if (o.all) { for (const x of all) Object.assign(x, o.all); delete o.all; }
    if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['heartrift', 'riftchampion']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  L.CREATURES.heartrift.noHold = true; L.CREATURES.heartrift.hp = Number(process.env.HEART_HP || HEART_HP);
  if (process.env.CHAMP_JSON) Object.assign(L.CREATURES.riftchampion, JSON.parse(process.env.CHAMP_JSON));
  if (process.env.HEART_JSON) Object.assign(L.CREATURES.heartrift, JSON.parse(process.env.HEART_JSON));
  const base = L.LEVELS['w8-l4'];
  const lv: any = {
    ...base,
    id: 'w8-l5', worldId: 'w8', worldName: 'World 8: The Rift Core', num: 5, name: 'Heart of the Rift',
    runeRate: 0.1, startCrystals: 940, minWaves: 7,
    defenders: [...base.defenders, 'fortress'], lockedSpecs: {}, trapPower: { chrono: 0.4, gammaray: 0.5 },
    waves: base.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { easy: 0.28, normal: 0.4, hard: 0.5, expert: 0.5 }, wavesByDifficulty: undefined, countScale: { expert: 1.1 },
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  for (const k of ['cutscenes', 'backdropImage', 'boss', 'seal', 'scoutReports', 'battleOrders', 'sharesFirstRift']) delete lv[k];
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); if (m.pathUv) { lv.riftUv = m.riftUv || m.pathUv[0]; lv.campUv = m.campUv || m.pathUv[m.pathUv.length - 1]; } }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w8-l5'] = lv;
  return L;
}
