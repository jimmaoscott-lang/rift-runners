// S-134 engine test. Run: node_modules/.bin/tsx tools/camo-engine.test.ts  (from the repo root)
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
import { LEVELS, CREATURES, DEFENDERS } from '../src/data/level1';
import { isTargetable } from '../src/game/camo';

const results: string[] = [];
function ok(name: string, fn: () => void) { fn(); results.push('PASS ' + name); console.log('PASS ' + name); }

const level = LEVELS['w3-l4'];
function makeEngine(): any {
  const e: any = new CanvasBattleEngine(fakeEl(), level, { onToast: noop, onSnapshot: noop } as any);
  e.disposed = true; // keep the loop off
  e.disposed = false;
  e.crystals = 99999;
  e.pads = [];
  e.defenders = [];
  e.creatures = [];
  e.projectiles = [];
  return e;
}
function padAt(e: any, x: number, y: number, kind = 'tower') {
  const pad: any = { id: 'p' + e.pads.length, kind, x, y, s: kind === 'trail' ? e.path.nearestS(x, y) : 0.5, def: null };
  e.pads.push(pad);
  return pad;
}
function place(e: any, type: string, x: number, y: number, kind = 'tower') {
  e.placeDefender(padAt(e, x, y, kind), type);
  return e.defenders[e.defenders.length - 1];
}
function addCreature(e: any, type: string, x: number, y: number) {
  e.spawnCreature(type, 1, 0.5);
  const c = e.creatures[e.creatures.length - 1];
  c.hp = c.maxHp = 100000;
  c.x = x; c.y = y; c.freezeTimer = 1e9; c.freezeImmuneTimer = 0;
  return c;
}
// freezeTimer holds a creature in place; stepSimulation would otherwise move it
function step(e: any, n = 1, dt = 0.05) { for (let i = 0; i < n; i++) e.stepSimulation(dt); }
const R = 26;

ok('level lists lens, keeps old defenders', () => {
  for (const d of ['archer', 'spike', 'golem', 'frost', 'ember', 'tesla', 'rail', 'gravity', 'acid', 'foam', 'lens']) assert.ok(level.defenders.includes(d as any), d);
  assert.equal(LEVELS['w3-l3'].defenders.includes('lens' as any), false);
});
ok('isTargetable helper', () => {
  assert.equal(isTargetable(false, 0, 0, []), true);
  assert.equal(isTargetable(true, 0, 0, []), false);
  assert.equal(isTargetable(true, 100, 0, [{ x: 0, y: 0, r: 99 }]), false);
  assert.equal(isTargetable(true, 100, 0, [{ x: 0, y: 0, r: 100 }]), true);
  assert.equal(isTargetable(true, 100, 0, [{ x: 500, y: 0, r: 10 }, { x: 150, y: 0, r: 60 }]), true);
});
ok('archer ignores camo creature with no Lens', () => {
  const e = makeEngine();
  const a = place(e, 'archer', 800, 450);
  const c = addCreature(e, 'miststalker', 850, 450);
  step(e, 40);
  assert.equal(e.projectiles.length, 0); assert.equal(c.hp, c.maxHp);
  assert.ok(a);
});
ok('archer ignores camo creature that is in archer range but outside the only Lens ring', () => {
  const e = makeEngine();
  place(e, 'archer', 800, 450);
  place(e, 'lens', 800 + 8 * R + 200, 450); // lens ring (8*26=208) does not reach x=850
  const c = addCreature(e, 'miststalker', 850, 450);
  step(e, 40);
  assert.equal(c.hp, c.maxHp);
  assert.equal(e.projectiles.filter((p: any) => p.sourceDef.type === 'archer').length, 0);
});
ok('archer targets camo creature inside ANY Lens ring (not the attacker)', () => {
  const e = makeEngine();
  place(e, 'archer', 800, 450);
  place(e, 'lens', 850, 600); // ring covers (850,450); 150px away
  const c = addCreature(e, 'miststalker', 850, 450);
  step(e, 2);
  assert.ok(e.projectiles.some((p: any) => p.sourceDef.type === 'archer' && p.target === c), 'archer shot');
  assert.ok(e.projectiles.some((p: any) => p.sourceDef.type === 'lens' && p.target === c), 'lens shot');
});
ok('normal creature always targetable', () => {
  const e = makeEngine();
  place(e, 'archer', 800, 450);
  const c = addCreature(e, 'wisp', 850, 450);
  step(e, 2);
  assert.ok(e.projectiles.some((p: any) => p.target === c));
});
ok('lens ring = current range (Beacon 10.5 reaches farther than base 8)', () => {
  const e = makeEngine();
  const l = place(e, 'lens', 400, 450);
  assert.equal(e.getLensRings()[0].r, 8 * R);
  l.spec = 'a';
  assert.equal(e.getLensRings()[0].r, 10.5 * R);
  l.spec = 'b';
  assert.equal(e.getLensRings()[0].r, 10 * R);
});
ok('Ember splash from a shot aimed at a normal creature still damages hidden camo creature', () => {
  const e = makeEngine();
  place(e, 'ember', 800, 450);
  const normal = addCreature(e, 'wisp', 860, 450);
  const camo = addCreature(e, 'miststalker', 880, 450); // outside any lens ring; within splash
  for (let i = 0; i < 40 && camo.hp === camo.maxHp; i++) step(e, 1);
  assert.ok(camo.hp < camo.maxHp, 'splash hit camo');
  assert.ok(normal.hp < normal.maxHp);
});
ok('Ember never aims at hidden camo creature', () => {
  const e = makeEngine();
  place(e, 'ember', 800, 450);
  addCreature(e, 'miststalker', 860, 450);
  step(e, 40);
  assert.equal(e.projectiles.length, 0);
});
ok('Spike Pit on the road damages hidden camo creature', () => {
  const e = makeEngine();
  const sp = place(e, 'spike', 800, 450, 'trail');
  const c = addCreature(e, 'miststalker', 805, 450);
  step(e, 10);
  assert.ok(c.hp < c.maxHp, 'spike hit');
  assert.ok(sp);
});
ok('Golem holds camo creature (proximity, not a target pick)', () => {
  const e = makeEngine();
  place(e, 'golem', 800, 450, 'trail');
  const c = addCreature(e, 'miststalker', 810, 450);
  step(e, 4);
  assert.ok(c.heldBy, 'held');
});
ok('Frost aura slows camo creature', () => {
  const e = makeEngine();
  place(e, 'frost', 800, 450);
  const c = addCreature(e, 'miststalker', 820, 450);
  step(e, 4);
  assert.ok(c.slowMult < 1);
});
ok('Tesla chain does not hop to hidden camo; tesla does not pick it', () => {
  const e = makeEngine();
  const t = place(e, 'tesla', 800, 450);
  const n = addCreature(e, 'wisp', 860, 450);
  const c = addCreature(e, 'miststalker', 880, 450);
  step(e, 2);
  assert.ok(n.hp < n.maxHp, 'wisp hit');
  assert.equal(c.hp, c.maxHp, 'camo not chained');
  assert.ok(t);
});
ok('Tesla chain hops to camo when it is inside a Lens ring', () => {
  const e = makeEngine();
  place(e, 'tesla', 800, 450);
  place(e, 'lens', 900, 560);
  const n = addCreature(e, 'wisp', 860, 450);
  const c = addCreature(e, 'miststalker', 880, 450);
  step(e, 2);
  assert.ok(n.hp < n.maxHp); assert.ok(c.hp < c.maxHp);
});
ok('Hunter Lens prefers camo over a normal creature that is further ahead', () => {
  const e = makeEngine();
  const l = place(e, 'lens', 800, 450);
  l.spec = 'b'; l.cd = 0;
  const normal = addCreature(e, 'wisp', 850, 450); normal.s = 0.9;
  const camo = addCreature(e, 'miststalker', 860, 450); camo.s = 0.2;
  step(e, 1);
  const p = e.projectiles.find((q: any) => q.sourceDef === l);
  assert.ok(p && p.target === camo, 'hunter picked camo');
  const e2 = makeEngine();
  const l2 = place(e2, 'lens', 800, 450); l2.cd = 0; // base lens, mode first
  const n2 = addCreature(e2, 'wisp', 850, 450); n2.s = 0.9;
  const c2 = addCreature(e2, 'miststalker', 860, 450); c2.s = 0.2;
  step(e2, 1);
  const p2 = e2.projectiles.find((q: any) => q.sourceDef === l2);
  assert.ok(p2 && p2.target === n2, 'base lens keeps first priority');
});
ok('Hero powers hit camo creatures (Meteor, Freeze)', () => {
  const e = makeEngine();
  const c = addCreature(e, 'miststalker', 800, 450);
  c.freezeTimer = 0;
  e.powers.freeze = 999;
  e.castHeroPower('freeze');
  assert.ok(c.freezeTimer > 0, 'freeze');
  const hp0 = c.hp; c.freezeTimer = 1e9;
  e.meteors.push({ sx: 0, sy: 0, tx: c.x, ty: c.y, age: 0, life: 0.1, impacted: false });
  step(e, 4); e.stepEffects(0.2);
  assert.ok(c.hp < hp0, 'meteor');
});
ok('Avalanche Ram: Frost slow reduced by slowResist 0.5', () => {
  const e = makeEngine();
  place(e, 'frost', 800, 450);
  const slowBase = 1 - 0.35 * (1 - 0.5);
  const ram = addCreature(e, 'avalancheram', 820, 450);
  const wisp = addCreature(e, 'wisp', 790, 450);
  const stat = e.getDefenderStats(e.defenders[0]);
  step(e, 3);
  const exp = 1 - stat.slow * (1 - 0.5);
  assert.ok(Math.abs(ram.slowMult - exp) < 1e-9, `ram ${ram.slowMult} vs ${exp}`);
  assert.ok(Math.abs(wisp.slowMult - (1 - stat.slow)) < 1e-9, 'wisp full slow');
  assert.ok(slowBase);
});
ok('Avalanche Ram: gravity slow uses gravityResist 0.8, armor 0.45 present', () => {
  const e = makeEngine();
  place(e, 'gravity', 800, 450, 'trail');
  const g = e.getDefenderStats(e.defenders[0]);
  const ram = addCreature(e, 'avalancheram', 805, 450);
  step(e, 3);
  const exp = 1 - g.slow * (1 - Math.max(0.8, 0.5 * 0.55));
  assert.ok(Math.abs(ram.slowMult - exp) < 1e-9, `ram ${ram.slowMult} vs ${exp}`);
  assert.equal(CREATURES.avalancheram.armor, 0.45);
});
ok('planned numbers match plannedDefs/plannedCreatures', async () => {});

(async () => {
  const { PLANNED_DEFENDERS } = await import('../src/balance/planned/plannedDefs');
  const { PLANNED_CREATURES } = await import('../src/balance/planned/plannedCreatures');
  const pl: any = (PLANNED_DEFENDERS as any).lens, d: any = (DEFENDERS as any).lens;
  assert.equal(d.cost, pl.cost); assert.deepEqual(d.up, pl.up); assert.deepEqual(d.levels, pl.levels);
  assert.deepEqual(d.spec.a.stats, pl.spec.a.stats); assert.deepEqual(d.spec.b.stats, pl.spec.b.stats);
  assert.equal(d.spec.a.cost, pl.spec.a.cost); assert.equal(d.spec.b.cost, pl.spec.b.cost); assert.equal(d.detects, true);
  for (const id of ['miststalker', 'avalancheram']) {
    const p: any = (PLANNED_CREATURES as any)[id], c: any = (CREATURES as any)[id];
    for (const k of Object.keys(p)) if (!['first', 'name'].includes(k)) assert.equal(c[k], p[k], id + '.' + k);
    for (const k of Object.keys(c)) assert.ok(k in p, 'extra field ' + k);
  }
  console.log('PASS data matches planned numbers');
  // existing data unchanged vs base
  const fs = await import('node:fs');
  const base = JSON.parse(fs.readFileSync(process.env.BASE_JSON || '/tmp/base.json', 'utf8'));
  const now = JSON.parse(JSON.stringify({ DEFENDERS, CREATURES }));
  for (const k of Object.keys(base.DEFENDERS)) assert.deepEqual(now.DEFENDERS[k], base.DEFENDERS[k], 'defender ' + k);
  for (const k of Object.keys(base.CREATURES)) assert.deepEqual(now.CREATURES[k], base.CREATURES[k], 'creature ' + k);
  const lv = JSON.parse(JSON.stringify(LEVELS));
  for (const k of Object.keys(base.LEVELS)) {
    const a = { ...base.LEVELS[k] }, b = { ...lv[k] };
    if (k !== 'w3-l4' && !['w3-l5', 'w3-l6', 'w3-l7', 'w3-l8'].includes(k)) assert.deepEqual(b, a, 'level ' + k);
    else { delete a.defenders; delete b.defenders; assert.deepEqual(b, a, 'level (minus defenders) ' + k); }
  }
  console.log('PASS existing defenders, creatures, levels unchanged (only defenders list of w3-l4 and later W3 levels gain lens)');
  process.exit(0);
})().catch((e) => { console.error('FAIL', e); process.exit(1); });
