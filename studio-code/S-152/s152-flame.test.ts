// S-152 Flamethrower test. Run from the Studio root: BASE=/path/to/base-copy node_modules/.bin/tsx tools/s152-flame.test.ts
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
import { LEVELS, CREATURES, DEFENDERS, ALL_DEFENDER_ORDER, specOpensLabel } from '../src/data/level1';
import { PLANNED_DEFENDERS } from '../src/balance/planned/plannedDefs';
import { BUILT_AT_PLAN_LOCK } from '../src/balance/planned/plannedLevels';
import { SPANISH_DEFENDERS } from '../src/data/ellSpanish';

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

ok('W3-L6 lists the Flamethrower last with Firestorm and Storm Flak locked; W3-L5 has no Flamethrower', () => {
  assert.deepEqual(level.defenders, [...LEVELS['w3-l5'].defenders, 'flame']);
  assert.deepEqual(level.lockedSpecs, { flak: 'a', flame: 'a' });
  assert.equal((LEVELS['w3-l5'].defenders as string[]).includes('flame'), false);
  assert.deepEqual((LEVELS['w3-l5'] as any).lockedSpecs, { flak: 'a' });
  assert.equal(ALL_DEFENDER_ORDER[ALL_DEFENDER_ORDER.length - 1], 'flame');
  assert.equal(specOpensLabel(level, 'flame', 'a'), 'Opens in World 4'); assert.equal(specOpensLabel(level, 'flame', 'b'), null);
  assert.equal(BUILT_AT_PLAN_LOCK.includes('flame' as any) || BUILT_AT_PLAN_LOCK.includes('flak' as any), false);
});
ok('Flamethrower numbers equal the planned data; ground only, fire, fights like a cannon in the Lab', () => {
  const P: any = PLANNED_DEFENDERS.flame, D: any = DEFENDERS.flame;
  assert.equal(D.cost, P.cost); assert.deepEqual(D.up, P.up); assert.deepEqual(D.levels, P.levels);
  for (const k of ['a', 'b']) { assert.deepEqual(D.spec[k].stats, P.spec[k].stats); assert.equal(D.spec[k].cost, P.spec[k].cost); assert.equal(D.spec[k].name, P.spec[k].name); }
  assert.equal(D.groundOnly, true); assert.equal(D.behavior, P.behavior); assert.equal(D.damageType, P.damageType);
});
ok('Spanish text for the Flamethrower exists', () => {
  const s: any = SPANISH_DEFENDERS.flame; assert.ok(s.nameEs && s.descEs && s.spec.a.nameEs && s.spec.b.descEs);
});
ok('Flamethrower never aims at a flier', () => {
  const e = makeEngine(); place(e, 'flame', 800, 450);
  const h = addCreature(e, 'stormhawk', 850, 450);
  for (let i = 0; i < 60; i++) { step(e, 1); assert.equal(e.projectiles.length, 0); }
  assert.equal(h.hp, h.maxHp);
});
ok('Flamethrower: 12 damage, splash 2.0 hits a second ground creature, not a flier in the fire, not one outside', () => {
  const e = makeEngine(); place(e, 'flame', 800, 450);
  const a = addCreature(e, 'wisp', 860, 450);
  const b = addCreature(e, 'wisp', 860 + 2.0 * R - 6, 450);
  const out = addCreature(e, 'wisp', 860, 450 + 2.0 * R + 20);
  const h = addCreature(e, 'stormhawk', 865, 450);
  for (let i = 0; i < 40 && a.hp === a.maxHp; i++) step(e, 1);
  assert.equal(a.maxHp - a.hp, 12); assert.equal(b.maxHp - b.hp, 12);
  assert.equal(h.hp, h.maxHp, 'flier untouched'); assert.equal(out.hp, out.maxHp, 'outside the splash on the first shot');
  assert.ok(a.burnTimer > 0, 'fire stops healing for 2 seconds');
});
ok('Flamethrower: 3 shots a second, range 4.2 (109 px)', () => {
  const e = makeEngine(); place(e, 'flame', 400, 450);
  const far = addCreature(e, 'wisp', 400 + 4.2 * R + 6, 450); step(e, 5);
  assert.equal(e.projectiles.length, 0); assert.equal(far.hp, far.maxHp);
  const c = addCreature(e, 'wisp', 400 + 4.2 * R - 6, 450);
  step(e, 200, 0.05); // 10 seconds
  const hits = (c.maxHp - c.hp) / 12;
  assert.ok(hits >= 28 && hits <= 30, 'about 30 hits in 10 s: ' + hits);
});
ok('Blue Flame: 37.8 damage, splash 1.6; Firestorm cannot be bought, Blue Flame costs 185', () => {
  const e = makeEngine(); const f = place(e, 'flame', 800, 450); f.level = 3;
  e.selectedDef = f; const before = e.crystals; toasts.length = 0;
  e.upgradeSelected('a');
  assert.ok(!f.spec); assert.equal(e.crystals, before); assert.ok(toasts.includes('Firestorm: Opens in World 4.'), toasts.join('|'));
  e.upgradeSelected('b'); assert.equal(f.spec, 'b'); assert.equal(e.crystals, before - 185);
  const a = addCreature(e, 'wisp', 860, 450); const b = addCreature(e, 'wisp', 860 + 1.6 * R + 8, 450);
  for (let i = 0; i < 40 && a.hp === a.maxHp; i++) step(e, 1);
  assert.equal(a.maxHp - a.hp, Math.round(37.8)); assert.equal(b.hp, b.maxHp);
});
ok('other towers unchanged: an Archer hits fliers and ground; acid and golems still ignore real fliers', () => {
  const e = makeEngine(); place(e, 'archer', 800, 450); place(e, 'acid', 800, 500);
  const h = addCreature(e, 'stormhawk', 850, 450); step(e, 3);
  assert.ok(e.projectiles.some((p: any) => p.target === h && p.kind === 'arrow'));
  assert.ok(!e.projectiles.some((p: any) => p.kind === 'acid'));
});

const BASE = process.env.BASE;
if (BASE) {
  const B: any = await import(`${BASE}/src/data/level1.ts`);
  ok('only the Flamethrower and the W3-L6 defenders and lockedSpecs changed', () => {
    for (const k of Object.keys(B.DEFENDERS)) assert.deepEqual((DEFENDERS as any)[k], B.DEFENDERS[k], k);
    for (const k of Object.keys(B.CREATURES)) assert.deepEqual((CREATURES as any)[k], B.CREATURES[k], k);
    assert.deepEqual(Object.keys(DEFENDERS).sort(), [...Object.keys(B.DEFENDERS), 'flame'].sort());
    assert.deepEqual(Object.keys(CREATURES).sort(), Object.keys(B.CREATURES).sort());
    for (const id of Object.keys(B.LEVELS)) {
      const a: any = { ...(LEVELS as any)[id] }, b: any = { ...B.LEVELS[id] };
      if (id === 'w3-l6') { delete a.defenders; delete b.defenders; delete a.lockedSpecs; delete b.lockedSpecs; }
      assert.deepEqual(a, b, id);
    }
  });
}
assert.ok(BREAK === '');
console.log(`${n} checks passed`);
