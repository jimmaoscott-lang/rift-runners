// W7-L5 Keeper Throne brief (Dec 24, 2026, Claude): builds a scratch LEVELS['w7-l5'] at run time from the built W7-L4
// (Studio ae3b413) with the planned Phase Sniper, Vault Drake and the Vault Keeper. Lab only; nothing here is game code.
// Needs patch_keeper.py on the scratch copy (the sniper's own sight of hidden creatures, the Keeper's Sand Form).
// Env: MAP (default ./map.json), EXCLUDE=a,b, SNIPER_JSON, DRAKE_JSON, KPR_JSON, KPR_HP (default 4400), SNIPER_RING=1
// (the sniper lights a ring for every tower, the planned "detects"), UNLOCKA=1 (opens Ghost Round).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  // BUILT=1 (stage 6): the level as the game file has it, with no setup.
  if (process.env.BUILT) { const lv = L.LEVELS['w7-l5']; if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d)); return L; }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.phasesniper) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.phasesniper)); delete r.reward; delete r.first; delete r.problem;
    for (const x of [...r.levels, r.spec.a.stats, r.spec.b.stats]) x.hitsAir = true;
    if (!process.env.SNIPER_RING) { delete r.detects; r.seesHidden = true; }
    L.DEFENDERS.phasesniper = r;
  }
  if (process.env.SNIPER_JSON) { const o = JSON.parse(process.env.SNIPER_JSON); const A = L.DEFENDERS.phasesniper; if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(A.levels[i], x)); delete o.levels; } if (o.all) { for (const x of [...A.levels, A.spec.a.stats, A.spec.b.stats]) Object.assign(x, o.all); delete o.all; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['vaultkeeper', 'vaultdrake']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  L.CREATURES.vaultkeeper.noHold = true; L.CREATURES.vaultkeeper.hp = Number(process.env.KPR_HP || 4400);
  L.CREATURES.vaultdrake.hp = Number(process.env.DRAKE_HP || 300); // brief: 300 (planned 420), the Rule 3 fix
  if (process.env.DRAKE_JSON) Object.assign(L.CREATURES.vaultdrake, JSON.parse(process.env.DRAKE_JSON));
  if (process.env.KPR_JSON) Object.assign(L.CREATURES.vaultkeeper, JSON.parse(process.env.KPR_JSON));
  const P = PL.PLANNED_LEVELS['w7-l5'];
  const base = L.LEVELS['w7-l4'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w7-l5', worldId: 'w7', worldName: 'World 7: The Sunken Vault', num: 5, name: 'Keeper Throne',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'phasesniper'], lockedSpecs: process.env.UNLOCKA ? { ...(base.lockedSpecs || {}) } : { ...(base.lockedSpecs || {}), phasesniper: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders; delete lv.sharesFirstRift;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy, ...(w.wavesNormal ? { normal: w.wavesNormal } : {}) } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w7-l5'] = lv;
  return L;
}
