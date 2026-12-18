// W6-L1 Skyport Docks brief (Dec 17, 2026, Claude): builds a scratch LEVELS['w6-l1'] at run time from the built W5-L5
// (Studio b6c337d) with the planned Drone Bay, Sky Glider and Hover Bot, world 6 pay and kill cap, Drone Swarm locked.
// Lab only; nothing here is game code.
// Env: MAP (map file, default ./map.json), EXCLUDE=a,b, DRONE_JSON, GLIDER_JSON, BOT_JSON, DRONE_TYPE (damage type, default
// electric: the brief's call that drones zap, so a Hover Bot's shield does not halve them), SEP=1 (separateRoads).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  if (!L.DEFENDERS.drone) {
    const r = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.drone)); delete r.reward; delete r.first; delete r.problem;
    r.damageType = process.env.DRONE_TYPE || 'electric';
    L.DEFENDERS.drone = r;
  }
  if (process.env.DRONE_JSON) Object.assign(L.DEFENDERS.drone, JSON.parse(process.env.DRONE_JSON));
  for (const c of ['skyglider', 'hoverbot']) if (!L.CREATURES[c]) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  if (process.env.GLIDER_JSON) Object.assign(L.CREATURES.skyglider, JSON.parse(process.env.GLIDER_JSON));
  if (process.env.BOT_JSON) Object.assign(L.CREATURES.hoverbot, JSON.parse(process.env.BOT_JSON));
  const P = PL.PLANNED_LEVELS['w6-l1'];
  const base = L.LEVELS['w5-l5'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w6-l1');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w6-l1', worldId: 'w6', worldName: 'World 6: Skyport Zero', num: 1, name: 'Skyport Docks',
    vowels: W.locks || base.vowels, runeRate: 0.15, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'drone'], lockedSpecs: { drone: 'a' },
    waves: P.waves.map((w: any) => ({ ...w, groups: w.groups.map((g: any) => ({ ...g, path: 'both' })) })),
    balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    separateRoads: Boolean(process.env.SEP), realWords: W.realWords, runes: W.runes, nextLevelId: undefined, waterPolys: [], bridgePolys: [], noBuildPolys: [], extraPathsUv: [], extraRiftsUv: [],
  };
  delete lv.cutscenes; delete lv.backdropImage; delete lv.boss; delete lv.lockGroups; delete lv.seal;
  // Stage 2 (Dec 18): W5-L5's trapPower (S-284) is not copied. Skyport Docks runs road traps at full power (ground-hold
  // check passes at full power: the Sky Gliders fly over traps).
  delete lv.trapPower;
  const mu = new URL(process.env.MAP || './map.json', import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.wavesEasy) lv.wavesByDifficulty = { easy: w.wavesEasy }; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  L.LEVELS['w6-l1'] = lv;
  return L;
}
