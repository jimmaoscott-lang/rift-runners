// W7-L3 Gilded Crypt brief (Dec 23, 2026, Claude): builds a scratch LEVELS['w7-l3'] at run time from the built W7-L2
// (Studio e17936f) with the planned Gilded Beetle and Crystal Spider and the Gamma Ray, the radiation beam that takes the
// Nanite Hive's place (Mr. Scott, Dec 12). Lab only; nothing here is game code. Needs patch_rad.py on the scratch sim.
// The ray keeps the Nanite Hive's cost and reach, and hits ground and air. Its hit ignores armor and strips none; the creature
// then glows (glowDps for glowSec seconds, wherever it walks). Lab id 'gammaray'.
// Env: MAP (default ./map.json), EXCLUDE=a,b, RAY_JSON, BEETLE_JSON, SPIDER_JSON, UNLOCKA=1 (Gamma Burst open),
// NANITE=1 (the plan's Nanite Hive under the same id, for comparison), RAY_GROUND=1.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  // BUILT=1 (stage 2, Dec 23): the level as the game file has it. Only EXCLUDE still works (rule 3).
  if (process.env.BUILT) {
    const lv = L.LEVELS['w7-l3'], ex = (process.env.EXCLUDE || '').split(',').filter(Boolean);
    if (ex.length) lv.defenders = lv.defenders.filter((d: string) => !ex.includes(d));
    return L;
  }
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.gammaray) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.nanite)); delete r.reward; delete r.first; delete r.problem;
    r.id = 'gammaray'; r.name = 'Gamma Ray'; r.shortName = 'Gamma'; r.desc = 'Gamma Ray';
    if (!process.env.NANITE) {
      const lv = [{ dmg: 16, glowDps: 14 }, { dmg: 23, glowDps: 20 }, { dmg: 32, glowDps: 28 }];
      r.levels = lv.map((x) => ({ ...x, range: 8.0, rate: 1.0, glowSec: 5 }));
      r.spec.a = { id: 'a', name: 'Gamma Burst', desc: 'Gamma Burst', cost: 250, stats: { dmg: 32, glowDps: 28, glowSec: 5, range: 8.5, rate: 1.0, splash: 2.5 } };
      r.spec.b = { id: 'b', name: 'Core Ray', desc: 'Core Ray', cost: 250, stats: { dmg: 52, glowDps: 42, glowSec: 6, range: 8.5, rate: 1.0 } };
    }
    // The ray hits fliers too (brief, Dec 23: ground only, as the Nanite Hive was planned, it was a weak buy and the best
    // plans left it out). RAY_GROUND=1 gives the ground-only ray.
    if (!process.env.RAY_GROUND) { delete r.groundOnly; r.levels.forEach((x: any) => { x.hitsAir = true; }); }
    L.DEFENDERS.gammaray = r;
  }
  if (process.env.RAY_JSON) { const o = JSON.parse(process.env.RAY_JSON); const A = L.DEFENDERS.gammaray; if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(A.levels[i], x)); delete o.levels; } if (o.all) { for (const x of [...A.levels, A.spec.a.stats, A.spec.b.stats]) Object.assign(x, o.all); delete o.all; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(A.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(A, o); }
  for (const c of ['gildedbeetle', 'crystalspider']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.BEETLE_JSON) Object.assign(L.CREATURES.gildedbeetle, JSON.parse(process.env.BEETLE_JSON));
  if (process.env.SPIDER_JSON) Object.assign(L.CREATURES.crystalspider, JSON.parse(process.env.SPIDER_JSON));
  const P = PL.PLANNED_LEVELS['w7-l3'];
  const base = L.LEVELS['w7-l2'];
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w7-l3', worldId: 'w7', worldName: 'World 7: The Sunken Vault', num: 3, name: 'Gilded Crypt',
    runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'gammaray'], lockedSpecs: process.env.UNLOCKA ? { arclance: 'a' } : { arclance: 'a', gammaray: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders; delete lv.sharesFirstRift;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; if (w.countScale) lv.countScale = w.countScale; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w7-l3'] = lv;
  return L;
}
