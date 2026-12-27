// W8-L4 Leech Hollow brief (Dec 27, 2026, Claude): builds a scratch LEVELS['w8-l4'] at run time from the BUILT W8-L3
// (Studio 9f75816) with the planned Nova Bomb, Rift Leech and Prism Drake. Lab only; nothing here is game code.
// The Rift Leech's planned flag `disables` has no code. Decided: it uses the built Hornet Drone jam rule as data
// (jam: { range, every, seconds }). The draft numbers are JAM below; env JAM_JSON replaces them, JAM_JSON=null takes the jam off.
// Env: MAP (default ./map.json), EXCLUDE=a,b, NOVA_JSON, LEECH_JSON, DRAKE_JSON, JAM_JSON, LIMS='{"tower":n}'.
import * as fs from 'fs';
export const JAM = { range: 4.5, every: 4, seconds: 2 };
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  if (!L.DEFENDERS.nova) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.nova)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.nova = r;
  }
  if (process.env.LIMS) Object.assign((await import(`${root}/src/balance/sim.ts`)).DEFENDER_FIELD_LIMITS, JSON.parse(process.env.LIMS));
  if (process.env.NOVA_JSON) { const o = JSON.parse(process.env.NOVA_JSON); const A = L.DEFENDERS.nova; const all = [...A.levels, A.spec.a.stats, A.spec.b.stats];
    if (o.dmgX) { for (const x of all) x.dmg = +(x.dmg * o.dmgX).toFixed(1); delete o.dmgX; } if (o.all) { for (const x of all) Object.assign(x, o.all); delete o.all; }
    if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['riftleech', 'prismdrake']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; delete x.disables; L.CREATURES[c] = x; }
  const jam = process.env.JAM_JSON ? JSON.parse(process.env.JAM_JSON) : JAM;
  if (jam) L.CREATURES.riftleech.jam = { ...jam }; else delete L.CREATURES.riftleech.jam;
  if (process.env.LEECH_JSON) Object.assign(L.CREATURES.riftleech, JSON.parse(process.env.LEECH_JSON));
  if (process.env.DRAKE_JSON) Object.assign(L.CREATURES.prismdrake, JSON.parse(process.env.DRAKE_JSON));
  const base = L.LEVELS['w8-l3'];
  const lv: any = {
    ...base,
    id: 'w8-l4', worldId: 'w8', worldName: 'World 8: The Rift Core', num: 4, name: 'Leech Hollow',
    runeRate: 0.15, startCrystals: 820, minWaves: 7,
    // Everything W8-L3 allows but the Net Boat (no deep water here), plus the Nova Bomb.
    defenders: [...base.defenders.filter((d: string) => d !== 'net'), 'nova'], lockedSpecs: {},
    trapPower: { chrono: 0.4, gammaray: 0.5 },
    waves: base.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { easy: 0.28, normal: 0.42, hard: 0.56, expert: 0.56 }, wavesByDifficulty: undefined, countScale: { expert: 1.1 },
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  for (const k of ['cutscenes', 'backdropImage', 'boss', 'seal', 'scoutReports', 'battleOrders', 'sharesFirstRift']) delete lv[k];
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); if (m.pathUv) { lv.riftUv = m.riftUv || m.pathUv[0]; lv.campUv = m.campUv || m.pathUv[m.pathUv.length - 1]; } }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w8-l4'] = lv;
  return L;
}
