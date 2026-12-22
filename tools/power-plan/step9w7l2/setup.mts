// W7-L2 Rune Hall brief (Dec 22, 2026, Claude): builds a scratch LEVELS['w7-l2'] at run time from the built W7-L1
// (Studio f7ab2cb) with the planned Arc Lance, Rune Golem and Glyph Wisp. Lab only; nothing here is game code.
// The Rune Golem carries a rune shield (runeShield; needs patch_rune.py on the scratch sim; env RUNE_PASS, RUNE_DOWN) in
// place of the plan's plain shield. NO_RUNE=1 gives the plan's golem (shielded, as a Riot Mech).
// Env: MAP (default ./map.json), EXCLUDE=a,b, ARC_JSON, GOLEM_JSON, WISP_JSON, UNLOCKA=1 (Arc Spear open), NOCAMO=1.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.arclance) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.arclance)); delete r.reward; delete r.first; delete r.problem;
    // Brief (Dec 22): the plan's Arc Lance fires 0.7 times a second (Breaker Lance 0.65). At that rate the Tesla Spire was a
    // must-have on Hard (20 under without it, limit 15), since nothing else kept the rune shields down. At one bolt a second
    // (Breaker Lance 0.9) no tower is more than 15 under. ARC_PLAN=1 keeps the plan's rate.
    if (!process.env.ARC_PLAN) { r.levels.forEach((x: any) => { x.rate = 1.0; }); r.spec.a.stats.rate = 1.0; r.spec.b.stats.rate = 0.9; }
    L.DEFENDERS.arclance = r;
  }
  if (process.env.ARC_JSON) { const o = JSON.parse(process.env.ARC_JSON); const A = L.DEFENDERS.arclance; if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(A.levels[i], x)); delete o.levels; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['runegolem', 'glyphwisp']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (!process.env.NO_RUNE) { delete L.CREATURES.runegolem.shielded; delete L.CREATURES.runegolem.shieldRegrows; L.CREATURES.runegolem.runeShield = true; }
  // Mr. Scott, Dec 20 (Cloud Ray): a hidden creature is plainly visible on Easy. The wisp follows that rule.
  L.CREATURES.glyphwisp.camoEasyVisible = true;
  if (process.env.GOLEM_JSON) Object.assign(L.CREATURES.runegolem, JSON.parse(process.env.GOLEM_JSON));
  if (process.env.WISP_JSON) Object.assign(L.CREATURES.glyphwisp, JSON.parse(process.env.WISP_JSON));
  const P = PL.PLANNED_LEVELS['w7-l2'];
  const base = L.LEVELS['w7-l1'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w7-l2', worldId: 'w7', worldName: 'World 7: The Sunken Vault', num: 2, name: 'Rune Hall',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'arclance'], lockedSpecs: process.env.UNLOCKA ? {} : { arclance: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders; delete lv.sharesFirstRift;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w7-l2'] = lv;
  if (process.env.NOCAMO) L.CREATURES.glyphwisp.camo = false;
  return L;
}
