// W7-L1 Vault Gate brief (Dec 22, 2026, Claude): builds a scratch LEVELS['w7-l1'] at run time from the built W6-L5
// (Studio cfc7afe) with the planned Chrono Tower, Vault Guardian and Tomb Swarm, world 7 pay and kill cap (worldId w7),
// and the reward specialties that open at W7-L1 (Drone Swarm; Cluster Missiles and Sweeping Orbit were never locked in
// the built levels). Lab only; nothing here is game code.
// The Vault Guardian is stone: arrows do nothing (arrowResist 1, the Obsidian Knight's rule) and, the brief's call, a
// Rail slug does nothing either (railProof; needs patch_stone.py on the scratch sim). GUARD_JSON overrides.
// Env: MAP (default ./map.json), EXCLUDE=a,b, CHRONO_JSON, GUARD_JSON, SWARM_JSON.
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.chrono) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.chrono)); delete r.reward; delete r.first; delete r.problem;
    // Stage 1b (Dec 22): at most 2 on the field. Three or four Chronos plus the road traps held Expert with nothing else,
    // with either specialty, so the slow is the cause and a lower Decay Field damage did not fix it. CHRONO_LIM=9 lifts it.
    // Slow 50% (plan 55%), Time Lock 55 (60), Decay Field 45 (50): at the plan's slow, rule 3 on Hard was 19 to 20 under
    // without the Chrono (limit 15); Decay Field damage 20 only brought it to 18. CHRONO_PLAN=1 keeps the plan's slow.
    if (!process.env.CHRONO_PLAN) { r.levels.forEach((x: any) => { x.slow = 0.5; }); r.spec.a.stats.slow = 0.55; r.spec.b.stats.slow = 0.45; }
    r.fieldLimit = Number(process.env.CHRONO_LIM || 2);
    L.DEFENDERS.chrono = r;
  }
  if (process.env.CHRONO_JSON) { const o = JSON.parse(process.env.CHRONO_JSON); if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(L.DEFENDERS.chrono.levels[i], x)); delete o.levels; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(L.DEFENDERS.chrono.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(L.DEFENDERS.chrono, o); }
  for (const c of ['vaultguardian', 'tombswarm']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  L.CREATURES.vaultguardian.railProof = !process.env.NO_RAILPROOF;
  if (process.env.GUARD_JSON) Object.assign(L.CREATURES.vaultguardian, JSON.parse(process.env.GUARD_JSON));
  if (process.env.SWARM_JSON) Object.assign(L.CREATURES.tombswarm, JSON.parse(process.env.SWARM_JSON));
  const P = PL.PLANNED_LEVELS['w7-l1'];
  const base = L.LEVELS['w6-l5'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w7-l1');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w7-l1', worldId: 'w7', worldName: 'World 7: The Sunken Vault', num: 1, name: 'Vault Gate',
    vowels: W.locks, runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'chrono'], lockedSpecs: {},
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders; delete lv.lockGroups;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w7-l1'] = lv;
  if (process.env.NOCAMO) L.CREATURES.cloudray.camo = false; // what-if: the rays in sight, as W6-L5's Test Plans
  // The Test Plans read the limit from this list; the game will too (stage 2).
  (await import(`${root}/src/balance/sim.ts`)).DEFENDER_FIELD_LIMITS.chrono = L.DEFENDERS.chrono.fieldLimit;
  return L;
}
