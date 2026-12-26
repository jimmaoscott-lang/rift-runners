// W8-L2 Null Field brief (Dec 26, 2026, Claude): builds a scratch LEVELS['w8-l2'] at run time from the built W8-L1
// (Studio 7c82bbf) with the planned Photon Spire, Null Swarm and Mirror Knight. Lab only; nothing here is game code.
// Env: MAP (default ./map.json), EXCLUDE=a,b, SPIRE_JSON, SWARM_JSON, KNIGHT_JSON, SPIRE_LIM, LIMS='{"tower":n}', BUILT=1.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  if (process.env.BUILT) { const lv = L.LEVELS['w8-l2']; if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d)); return L; }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.photonspire) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.photonspire)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.photonspire = r;
  }
  if (process.env.SPIRE_LIM) L.DEFENDERS.photonspire.fieldLimit = Number(process.env.SPIRE_LIM);
  if (process.env.LIMS) Object.assign((await import(`${root}/src/balance/sim.ts`)).DEFENDER_FIELD_LIMITS, JSON.parse(process.env.LIMS));
  if (process.env.SPIRE_JSON) { const o = JSON.parse(process.env.SPIRE_JSON); const A = L.DEFENDERS.photonspire; const all = [...A.levels, A.spec.a.stats, A.spec.b.stats];
    if (o.dmgX) { for (const x of all) x.dmg = +(x.dmg * o.dmgX).toFixed(1); delete o.dmgX; } if (o.all) { for (const x of all) Object.assign(x, o.all); delete o.all; }
    if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['nullswarm', 'mirrorknight']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.SWARM_JSON) Object.assign(L.CREATURES.nullswarm, JSON.parse(process.env.SWARM_JSON));
  if (process.env.KNIGHT_JSON) Object.assign(L.CREATURES.mirrorknight, JSON.parse(process.env.KNIGHT_JSON));
  const P = PL.PLANNED_LEVELS['w8-l2'];
  const base = L.LEVELS['w8-l1'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w8-l2', worldId: 'w8', worldName: 'World 8: The Rift Core', num: 2, name: 'Null Field',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'photonspire'], lockedSpecs: {},
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  for (const k of ['cutscenes', 'backdropImage', 'boss', 'seal', 'trapPower', 'scoutReports', 'battleOrders', 'sharesFirstRift']) delete lv[k];
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); if (m.pathUv) { lv.riftUv = m.riftUv || m.pathUv[0]; lv.campUv = m.campUv || m.pathUv[m.pathUv.length - 1]; } }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w8-l2'] = lv;
  return L;
}
