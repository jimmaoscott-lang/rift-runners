// W4-L5 The Leviathan Deep brief (Dec 13, 2026, Claude): builds a scratch LEVELS['w4-l5'] at run time from the
// built Barnacle Wreck (Studio 7722e98) plus the planned Net Launcher as the Net Boat (deep water only), the planned
// Leviathan and Pirate Wraith, and a new Eel Strike that leaps Golems and Spike Pits. Lab only; nothing here is game
// code. The scratch copy also carries lab_patch_sim.diff and lab_patch_bot.diff.
// Env: MAP (map file), EXCLUDE=a,b, EEL_JSON, LEV_JSON, WRAITH_JSON, NET_JSON, LEV_CALL (JSON for the Deep Call),
// NO_LEAP=1 (Eel Strike does not leap: the control for the Golem test).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const PD: any = await import(`${root}/src/balance/planned/plannedDefs.ts`);
  const PC: any = await import(`${root}/src/balance/planned/plannedCreatures.ts`);
  const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
  const net = JSON.parse(JSON.stringify(PD.PLANNED_DEFENDERS.net)); delete net.reward; delete net.first; delete net.problem;
  Object.assign(net, { name: 'Net Boat', shortName: 'Net Boat', desc: 'Net Boat', waterOnly: true });
  if (process.env.NET_JSON) Object.assign(net, JSON.parse(process.env.NET_JSON));
  L.DEFENDERS.net = net;
  for (const c of ['leviathan', 'piratewraith']) { const x = JSON.parse(JSON.stringify(PC.PLANNED_CREATURES[c])); delete x.first; L.CREATURES[c] = x; }
  // Draft (brief): health 1,600 (planned 3,200); a Golem cannot hold it.
  L.CREATURES.leviathan.noHold = true; L.CREATURES.leviathan.hp = 1600;
  L.CREATURES.eelstrike = { id: 'eelstrike', name: 'Eel Strike', hp: 150, speed: 2.2, anchor: 2, shards: 5, hit: 10, size: 1.0, slowResist: 0.3, leapsTraps: !process.env.NO_LEAP };
  if (process.env.EEL_JSON) Object.assign(L.CREATURES.eelstrike, JSON.parse(process.env.EEL_JSON));
  if (process.env.LEV_JSON) Object.assign(L.CREATURES.leviathan, JSON.parse(process.env.LEV_JSON));
  if (process.env.WRAITH_JSON) Object.assign(L.CREATURES.piratewraith, JSON.parse(process.env.WRAITH_JSON));
  (globalThis as any).__LEV = { callAt: [0.66, 0.33], callCount: 3, callHp: 1, callType: 'eelstrike', ...(process.env.LEV_CALL ? JSON.parse(process.env.LEV_CALL) : {}) };
  const P = PL.PLANNED_LEVELS['w4-l5'];
  const base = L.LEVELS['w4-l4'];
  const wp = JSON.parse(fs.readFileSync(new URL('../../../docs/word-plan.json', import.meta.url), 'utf8'));
  const W = wp.levels.find((l: any) => l.id === 'w4-l5' || l.id === 'w4-boss');
  const lv: any = {
    ...JSON.parse(JSON.stringify(base)),
    id: 'w4-l5', worldId: 'w4', num: 5, worldName: 'World 4: The Drowned Coast', name: 'The Leviathan Deep',
    vowels: ['ea', 'ow', 'oo'], runeRate: 0.30, startCrystals: P.startCrystals, minWaves: 7,
    defenders: [...base.defenders, 'net'], lockedSpecs: { harpoon: 'a', laser: 'a', mortar: 'a' },
    waves: P.waves, balance: { ...P.balance }, wavesByDifficulty: undefined, countScale: undefined,
    realWords: W ? W.realWords : base.realWords, runes: W ? W.runes : base.runes, nextLevelId: undefined,
  };
  delete lv.cutscenes; delete lv.backdropImage;
  const mapFile = process.env.MAP || './map.json';
  const mu = new URL(mapFile, import.meta.url);
  if (fs.existsSync(mu)) { const m = JSON.parse(fs.readFileSync(mu, 'utf8')); delete m.name; Object.assign(lv, m); }
  if (wavesFile) { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; if (w.balance) lv.balance = w.balance; if (w.start) lv.startCrystals = w.start; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  if (process.env.LENS_RANGE) { const R = Number(process.env.LENS_RANGE); for (const l of L.DEFENDERS.lens.levels) l.range = R; }
  (globalThis as any).__LENS_FIX = !process.env.NO_LENS_FIX;
  L.LEVELS['w4-l5'] = lv;
  return L;
}
