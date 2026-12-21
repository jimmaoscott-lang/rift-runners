// W6-L5 Overlord Spire brief (Dec 21, 2026, Claude): builds a scratch LEVELS['w6-l5'] at run time from the built W6-L4
// (Studio 98a714c) with the planned Orbital Laser, Escort Gunship and the Skyport Overlord. Lab only.
// The scratch copy needs patch_overlord.py first (Escort Call, and the Orbital beam as light).
// Env: MAP (default ./map.json), EXCLUDE=a,b, ORB_JSON, GUN_JSON, OVL_JSON, RAY_JSON (overrides; RAY_JSON='{"camo":false}').
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.orbital) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.orbital)); delete r.reward; delete r.first; delete r.problem;
    L.DEFENDERS.orbital = r;
  }
  if (process.env.ORB_JSON) { const o = JSON.parse(process.env.ORB_JSON); if (o.levels) { o.levels.forEach((x: any, i: number) => Object.assign(L.DEFENDERS.orbital.levels[i], x)); delete o.levels; } if (o.spec) { for (const k of Object.keys(o.spec)) Object.assign(L.DEFENDERS.orbital.spec[k].stats, o.spec[k]); delete o.spec; } Object.assign(L.DEFENDERS.orbital, o); }
  for (const c of ['gunship', 'overlord']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  // Brief decision (Dec 21): the Overlord at 3,600 health (planned 6,200), a Golem cannot hold it.
  L.CREATURES.overlord.noHold = true; L.CREATURES.overlord.hp = Number(process.env.OVL_HP || 3600);
  if (process.env.RAY_JSON) Object.assign(L.CREATURES.cloudray, JSON.parse(process.env.RAY_JSON));
  if (process.env.GUN_JSON) Object.assign(L.CREATURES.gunship, JSON.parse(process.env.GUN_JSON));
  if (process.env.OVL_JSON) Object.assign(L.CREATURES.overlord, JSON.parse(process.env.OVL_JSON));
  const P = PL.PLANNED_LEVELS['w6-l5'];
  const base = L.LEVELS['w6-l4'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w6-boss') || {};
  // Every word and rune as the built World 6 level has it (tiles, choices), named by the word plan's w6-boss pool.
  const pick = (list: any[], key: string) => list.map((e: any) => { for (const id of ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4']) { const f = L.LEVELS[id][key].find((x: any) => x.w === e.w); if (f) return JSON.parse(JSON.stringify(f)); } throw new Error('not built: ' + e.w); });
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w6-l5', worldId: 'w6', worldName: 'World 6: Skyport Zero', num: 5, name: 'Overlord Spire',
    vowels: ['vccv', 'open', 'cle', 'multi3'], lockGroups: { compound: 'vccv', vcccv: 'vccv', flex: 'open', v_v: 'multi3' }, runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'orbital'], lockedSpecs: { ...(base.lockedSpecs || {}) },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: false, realWords: pick(W.realWords, 'realWords'), runes: pick(W.runes, 'runes'), nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.seal; delete lv.trapPower; delete lv.scoutReports; delete lv.battleOrders;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = w.wavesEasy ? { easy: w.wavesEasy } : undefined; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; if (w.trapPower) lv.trapPower = w.trapPower; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w6-l5'] = lv;
  return L;
}
