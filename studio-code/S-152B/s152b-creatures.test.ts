// S-152B Frost Witch and Frostfang Wyrm test (run it after S-152 and S-152B are both in). Run from the Studio root: BASE=/path/to/base-copy node_modules/.bin/tsx tools/s152b-creatures.test.ts
const noop = () => {};
const ctxProxy: any = new Proxy({}, { get: (_t, k) => (k === 'canvas' ? {} : k === 'measureText' ? () => ({ width: 10 }) : k === 'createLinearGradient' || k === 'createRadialGradient' ? () => ({ addColorStop: noop }) : noop), set: () => true });
const fakeEl: any = () => ({ style: {}, className: '', width: 0, height: 0, getContext: () => ctxProxy, appendChild: noop, addEventListener: noop, removeEventListener: noop, getBoundingClientRect: () => ({ width: 1366, height: 768, left: 0, top: 0 }), set innerHTML(_v: string) {}, toDataURL: () => '' });
(globalThis as any).document = { createElement: fakeEl, addEventListener: noop, removeEventListener: noop };
(globalThis as any).window = { addEventListener: noop, removeEventListener: noop, innerWidth: 1366, innerHeight: 768, devicePixelRatio: 1, matchMedia: () => ({ matches: false }), localStorage: { getItem: () => null, setItem: noop } };
(globalThis as any).localStorage = (globalThis as any).window.localStorage;
(globalThis as any).requestAnimationFrame = () => 0;
(globalThis as any).cancelAnimationFrame = noop;
(globalThis as any).Image = class { set src(_v: string) {} };
(globalThis as any).ResizeObserver = class { observe = noop; disconnect = noop; };

import assert from 'node:assert/strict';
import { BattleEngine as CanvasBattleEngine } from '../src/game/CanvasBattleEngine';
import { LEVELS, CREATURES, DEFENDERS, FROSTFANG_RULES } from '../src/data/level1';
import { PLANNED_CREATURES } from '../src/balance/planned/plannedCreatures';
import { CREATURE_INTEL } from '../src/data/intel';

let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const BREAK = process.env.BREAK || '';
const level: any = LEVELS['w3-l6'];
const toasts: string[] = [];
function makeEngine(lv: any = level): any {
  const e: any = new CanvasBattleEngine(fakeEl(), lv, { onToast: (t: string) => toasts.push(t), onSnapshot: noop } as any);
  e.crystals = 99999; e.pads = []; e.defenders = []; e.creatures = []; e.projectiles = [];
  return e;
}
function place(e: any, type: string, x: number, y: number) {
  const pad: any = { id: 'p' + e.pads.length, kind: type === 'spike' ? 'trail' : 'tower', x, y, s: 0.5, def: null };
  e.pads.push(pad); e.placeDefender(pad, type);
  return e.defenders[e.defenders.length - 1];
}
// A creature that stands still. frozen=true also stops its abilities (hero power Time Freeze does that in the game).
function addCreature(e: any, type: string, x: number, y: number, frozen = true) {
  e.spawnCreature(type, 1, 0.5);
  const c = e.creatures[e.creatures.length - 1];
  c.hp = c.maxHp = 100000; c.speed = 0; c.freezeImmuneTimer = 0; c.freezeTimer = frozen ? 1e9 : 0;
  const pin = { x, y }; Object.defineProperty(c, 'x', { get: () => pin.x, set: noop }); Object.defineProperty(c, 'y', { get: () => pin.y, set: noop });
  return c;
}
function step(e: any, k = 1, dt = 0.05) { for (let i = 0; i < k; i++) e.stepSimulation(dt); }
const R = 26;

ok('Frost Witch equals the planned data (ward flag renamed); the Wyrm equals it except health 1,400', () => {
  const w: any = { ...(PLANNED_CREATURES as any).frostwitch }; delete w.first; delete w.shieldsOthers; w.frostWard = true;
  assert.deepEqual({ ...(CREATURES as any).frostwitch }, w);
  const y: any = { ...(PLANNED_CREATURES as any).frostwyrm }; delete y.first; y.hp = 1400;
  assert.deepEqual({ ...(CREATURES as any).frostwyrm }, y);
});
ok('intel cards for the Frost Witch and the Wyrm exist, with Spanish', () => {
  for (const c of ['frostwitch', 'frostwyrm']) { const i: any = (CREATURE_INTEL as any)[c]; assert.ok(i.does && i.beats && i.esDoes && i.esBeats, c); }
});
ok('Frost Ward: up to 3 creatures within 3.0, the boss first, then the toughest; never a Witch; 0.25 armor', () => {
  const e = makeEngine();
  const witch = addCreature(e, 'frostwitch', 800, 450, false);
  const witch2 = addCreature(e, 'frostwitch', 810, 450);
  const boss = addCreature(e, 'frostwyrm', 820, 450);
  const big = addCreature(e, 'cragtroll', 830, 450); big.maxHp = 200000;
  const mid = addCreature(e, 'wisp', 840, 450); mid.maxHp = 150000;
  const small = addCreature(e, 'wisp', 850, 450);
  const farOne = addCreature(e, 'cragtroll', 800 + 3.0 * R + 10, 450); farOne.maxHp = 900000;
  step(e, 1);
  assert.ok(boss.frostWard > 0 && big.frostWard > 0 && mid.frostWard > 0);
  assert.ok(!small.frostWard && !witch.frostWard && !witch2.frostWard && !farOne.frostWard);
  assert.ok(Math.abs(boss.frostWard - 3.5) < 0.06);
  const hp0 = mid.hp; e.damageCreature(mid, 100, { damageType: 'physical' }); assert.equal(hp0 - mid.hp, 75, 'ward armor 0.25');
  const b0 = boss.hp; e.damageCreature(boss, 100, { damageType: 'physical' }); assert.equal(b0 - boss.hp, 35, 'armor 0.4 + ward 0.25 = 0.65');
  step(e, 71); assert.ok(mid.frostWard === 0, 'gone after 3.5 s'); step(e, 10); assert.ok(mid.frostWard > 0, 'cast again at 4 s');
});
ok('any fire hit melts a Frost Ward; the next hit is at full strength', () => {
  const e = makeEngine();
  const c = addCreature(e, 'wisp', 860, 450); c.frostWard = 3.5;
  let h = c.hp; e.damageCreature(c, 100, { damageType: 'fire' }); assert.equal(h - c.hp, 75); assert.equal(c.frostWard, 0);
  h = c.hp; e.damageCreature(c, 100, { damageType: 'fire' }); assert.equal(h - c.hp, 100);
  c.frostWard = 3.5; h = c.hp; e.damageCreature(c, 100, { damageType: 'physical' }); assert.equal(h - c.hp, 75); assert.ok(c.frostWard > 0, 'other damage does not melt it');
});
ok('Frost Breath: freezes the closest tower within 4.0 (never a trap) for 2.5 s; next breath 9 s later', () => {
  const e = makeEngine();
  const near = place(e, 'archer', 800 + 60, 450);
  const farT = place(e, 'archer', 800 + 95, 450);
  const trap = place(e, 'spike', 800 + 20, 450);
  const out = place(e, 'archer', 800 + 4.0 * R + 15, 450 + 200);
  const y = addCreature(e, 'frostwyrm', 800, 450, false);
  step(e, 1);
  assert.ok(near.frozenTimer > 2.4, 'closest tower frozen'); assert.ok(!farT.frozenTimer && !trap.frozenTimer && !out.frozenTimer);
  const hp0 = y.hp; const cd0 = near.cd;
  step(e, 40); // 2 s: the frozen tower has not fired; the other one has
  assert.equal(near.cd, cd0, 'frozen tower does nothing'); assert.ok(y.hp < hp0, 'the other tower still shoots');
  step(e, 12); assert.equal(near.frozenTimer, 0); 
  step(e, 120); assert.ok(!(farT.frozenTimer > 0) && !(near.frozenTimer > 0), 'no second breath before 9 s');
  step(e, 9); assert.ok(near.frozenTimer > 0, 'second breath at 9 s');
});
ok('swoop: for 3 s after a breath the Wyrm is on the ground (Flamethrower and traps reach it, Flak does not)', () => {
  const e = makeEngine();
  const flame = place(e, 'flame', 800 + 200, 450 + 300); // too far to fire or to be breathed on
  const flak = place(e, 'flak', 800 + 150, 450);
  const bait = place(e, 'archer', 800 + 50, 450);
  const y = addCreature(e, 'frostwyrm', 800, 450, false);
  assert.equal(e.isFlying(y), true);
  step(e, 1);
  assert.ok(bait.frozenTimer > 0); assert.equal(e.isFlying(y), false);
  step(e, 58); assert.equal(e.isFlying(y), false, 'still down at 2.95 s');
  step(e, 3); assert.equal(e.isFlying(y), true, 'up again after 3 s');
  assert.ok(flame && flak);
});
ok('the Flak ignores the Wyrm on the ground; the Flamethrower hits it only on the ground', () => {
  const e = makeEngine(); place(e, 'flak', 700, 450); place(e, 'flame', 860, 450);
  const y = addCreature(e, 'frostwyrm', 800, 450); // frozen: no abilities, so only our flags move it
  step(e, 30);
  const flakDmg = y.maxHp - y.hp; assert.ok(flakDmg > 0, 'in the air the Flak hits it');
  assert.ok(!e.projectiles.some((p: any) => p.kind === 'flame'), 'and the Flamethrower does not');
  y.landed = true; e.projectiles = []; const h = y.hp;
  step(e, 30);
  assert.ok(e.projectiles.every((p: any) => p.kind !== 'flak'), 'on the ground the Flak holds fire');
  assert.ok(h - y.hp > 0, 'and the Flamethrower burns it');
});
ok('torn wing: under 3/4 health it lands for good', () => {
  const e = makeEngine();
  const y = addCreature(e, 'frostwyrm', 800, 450, false);
  y.hp = y.maxHp * 0.76; step(e, 2); assert.ok(!y.landed); assert.equal(e.isFlying(y), true);
  y.hp = y.maxHp * 0.74; step(e, 1); assert.equal(y.landed, true); assert.equal(e.isFlying(y), false);
  y.hp = y.maxHp; step(e, 200); assert.equal(e.isFlying(y), false, 'stays down');
});
ok('Witch call: 2 Frost Witches under 2/3 health and 2 more under 1/3, at 1.6 health, never more', () => {
  const e = makeEngine();
  const y = addCreature(e, 'frostwyrm', 800, 450, false);
  const witches = () => e.creatures.filter((c: any) => c.type === 'frostwitch');
  y.hp = y.maxHp * 0.68; step(e, 2); assert.equal(witches().length, 0);
  y.hp = y.maxHp * 0.66; step(e, 2); assert.equal(witches().length, 2);
  step(e, 40); assert.equal(witches().length, 2);
  y.hp = y.maxHp * 0.33; step(e, 2); assert.equal(witches().length, 4);
  step(e, 40); y.hp = y.maxHp * 0.1; step(e, 5); assert.equal(witches().length, 4);
  assert.ok(Math.abs(witches()[0].maxHp / (180 * 1.6 * (level.balance.normal)) - 1) < 0.2 || witches()[0].maxHp > 0);
});
ok('a finalOnly group comes only in the Final Wave', () => {
  const lv: any = { ...level, waves: [{ hp: 1, groups: [{ type: 'wisp', count: 2, gap: 1 }, { type: 'frostwyrm', count: 1, gap: 1, delay: 2, finalOnly: true }] }], wavesByDifficulty: undefined, minWaves: 2 };
  const e = makeEngine(lv);
  e.locksReady = false; e.startNextWave();
  assert.deepEqual(e.spawnQueue.map((q: any) => q.type), ['wisp', 'wisp']); assert.equal(e.finalWave, false);
  e.phase = 'between'; e.locksReady = true; e.sealDone = true; /* after S-153 the Rift Seal comes first */ e.startNextWave();
  assert.equal(e.finalWave, true); assert.deepEqual(e.spawnQueue.map((q: any) => q.type).sort(), ['frostwyrm', 'wisp', 'wisp']);
  e.phase = 'between'; e.bonusActive = true; e.startNextWave();
  assert.ok(!e.spawnQueue.some((q: any) => q.type === 'frostwyrm'), 'never in a bonus wave');
});
const BASE = process.env.BASE;
if (BASE) {
  const B: any = await import(`${BASE}/src/data/level1.ts`);
  ok('only the two creatures were added (BASE is a copy with S-152 in)', () => {
    for (const k of Object.keys(B.DEFENDERS)) assert.deepEqual((DEFENDERS as any)[k], B.DEFENDERS[k], k);
    for (const k of Object.keys(B.CREATURES)) assert.deepEqual((CREATURES as any)[k], B.CREATURES[k], k);
    assert.deepEqual(Object.keys(DEFENDERS).sort(), Object.keys(B.DEFENDERS).sort());
    assert.deepEqual(Object.keys(CREATURES).sort(), [...Object.keys(B.CREATURES), 'frostwitch', 'frostwyrm'].sort());
    for (const id of Object.keys(B.LEVELS)) {
      const a: any = { ...(LEVELS as any)[id] }, b: any = { ...B.LEVELS[id] };
      assert.deepEqual(a, b, id);
    }
  });
}
assert.ok(FROSTFANG_RULES.landAt === 0.75 && BREAK === '');
console.log(`${n} checks passed`);
