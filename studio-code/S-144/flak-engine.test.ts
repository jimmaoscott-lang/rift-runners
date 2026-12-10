// S-144 engine and data test. Run from the repo root: BASE=/path/to/base-copy node_modules/.bin/tsx tools/flak-engine.test.ts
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
import { PLANNED_CREATURES } from '../src/balance/planned/plannedCreatures';
import { CREATURE_INTEL } from '../src/data/intel';
import { SPANISH_DEFENDERS } from '../src/data/ellSpanish';

let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }

const level = LEVELS['w3-l5'];
const toasts: string[] = [];
function makeEngine(): any {
  const e: any = new CanvasBattleEngine(fakeEl(), level, { onToast: (t: string) => toasts.push(t), onSnapshot: noop } as any);
  e.crystals = 99999; e.pads = []; e.defenders = []; e.creatures = []; e.projectiles = [];
  return e;
}
function place(e: any, type: string, x: number, y: number) {
  const pad: any = { id: 'p' + e.pads.length, kind: 'tower', x, y, s: 0.5, def: null };
  e.pads.push(pad); e.placeDefender(pad, type);
  return e.defenders[e.defenders.length - 1];
}
function addCreature(e: any, type: string, x: number, y: number) {
  e.spawnCreature(type, 1, 0.5);
  const c = e.creatures[e.creatures.length - 1];
  c.hp = c.maxHp = 100000; c.x = x; c.y = y; c.freezeTimer = 1e9; c.freezeImmuneTimer = 0;
  return c;
}
function step(e: any, k = 1, dt = 0.05) { for (let i = 0; i < k; i++) e.stepSimulation(dt); }
const R = 26;

ok('W3-L5 and W3-L6 list flak with Storm Flak locked; W3-L4 does not list flak', () => {
  for (const id of ['w3-l5', 'w3-l6']) {
    const L: any = LEVELS[id];
    assert.deepEqual(L.defenders, [...LEVELS['w3-l4'].defenders, 'flak'], id);
    assert.deepEqual(L.lockedSpecs, { flak: 'a' }, id);
  }
  assert.equal(LEVELS['w3-l4'].defenders.includes('flak' as any), false);
  assert.equal((LEVELS['w3-l4'] as any).lockedSpecs, undefined);
  assert.equal(ALL_DEFENDER_ORDER[ALL_DEFENDER_ORDER.length - 1], 'flak');
});
ok('Flak numbers equal the planned data', () => {
  const P: any = PLANNED_DEFENDERS.flak, D: any = DEFENDERS.flak;
  assert.equal(D.cost, P.cost); assert.deepEqual(D.up, P.up); assert.deepEqual(D.levels, P.levels);
  for (const k of ['a', 'b']) { assert.deepEqual(D.spec[k].stats, P.spec[k].stats); assert.equal(D.spec[k].cost, P.spec[k].cost); assert.equal(D.spec[k].name, P.spec[k].name); }
  assert.equal(D.airOnly, true); assert.equal(D.behavior, P.behavior); assert.equal(D.damageType, P.damageType);
});
ok('Storm Hawk and Ice Gargoyle equal the planned data', () => {
  for (const c of ['stormhawk', 'icegargoyle']) {
    const p: any = { ...(PLANNED_CREATURES as any)[c] }; delete p.first;
    assert.deepEqual({ ...(CREATURES as any)[c] }, p, c);
  }
});
ok('intel cards and Spanish text exist', () => {
  for (const c of ['stormhawk', 'icegargoyle']) { const i: any = (CREATURE_INTEL as any)[c]; assert.ok(i.does && i.beats && i.esDoes && i.esBeats, c); }
  const s: any = SPANISH_DEFENDERS.flak; assert.ok(s.nameEs && s.descEs && s.spec.a.nameEs && s.spec.b.descEs);
});
ok('specOpensLabel', () => {
  assert.equal(specOpensLabel(level, 'flak', 'a'), 'Opens in World 4');
  assert.equal(specOpensLabel(level, 'flak', 'b'), null);
  assert.equal(specOpensLabel(LEVELS['w3-l6'], 'flak', 'a'), 'Opens in World 4');
  assert.equal(specOpensLabel(LEVELS['w3-l4'], 'flak', 'a'), null);
  assert.equal(specOpensLabel(level, 'ember', 'a'), null);
});
ok('Flak never aims at a ground creature', () => {
  const e = makeEngine(); place(e, 'flak', 800, 450);
  const g = addCreature(e, 'wisp', 850, 450);
  for (let i = 0; i < 60; i++) { step(e, 1); assert.equal(e.projectiles.length, 0, 'no shell fired'); }
  assert.equal(g.hp, g.maxHp);
});
ok('Flak splash hits nearby fliers and not the ground creature under the burst', () => {
  const e = makeEngine(); place(e, 'flak', 800, 450);
  const h1 = addCreature(e, 'stormhawk', 900, 450);
  const h2 = addCreature(e, 'stormhawk', 930, 450); // 30 px away, inside splash 2.6*26 = 67.6
  const far = addCreature(e, 'stormhawk', 900 + 2.6 * R + 40, 450 + 40); // outside splash, still in range
  const g = addCreature(e, 'avalancheram', 905, 450);
  for (let i = 0; i < 40 && h1.hp === h1.maxHp; i++) step(e, 1);
  assert.ok(h1.hp < h1.maxHp, 'target hit');
  assert.ok(h2.hp < h2.maxHp, 'splash hit second hawk');
  assert.equal(g.hp, g.maxHp, 'ground creature untouched');
  assert.equal(far.hp, far.maxHp, 'far hawk untouched on the first burst');
  assert.equal(h1.maxHp - h1.hp, Math.round(16.3), 'base damage 16.3 (the engine rounds each hit)');
});
ok('Flak range 10 (260 px): shoots a hawk at 255 px, not at 265 px', () => {
  const e = makeEngine(); place(e, 'flak', 400, 450);
  addCreature(e, 'stormhawk', 400 + 265, 450); step(e, 3);
  assert.equal(e.projectiles.length, 0);
  addCreature(e, 'stormhawk', 400 + 255, 450); step(e, 3);
  assert.equal(e.projectiles.length > 0, true);
});
ok('Seeker Flak hits one flier only (no splash), 69.2 damage', () => {
  const e = makeEngine(); const f = place(e, 'flak', 800, 450); f.level = 3; f.spec = 'b';
  const h1 = addCreature(e, 'stormhawk', 900, 450);
  const h2 = addCreature(e, 'stormhawk', 910, 450);
  e.defenders[0].targetMode = 'first';
  for (let i = 0; i < 40 && h1.hp === h1.maxHp && h2.hp === h2.maxHp; i++) step(e, 1);
  const hit = [h1, h2].filter((h) => h.hp < h.maxHp);
  assert.equal(hit.length, 1, 'exactly one hawk hit');
  assert.equal(hit[0].maxHp - hit[0].hp, Math.round(69.2));
});
ok('Ice Gargoyle armor 0.4 cuts Flak damage like any physical hit', () => {
  const e = makeEngine(); place(e, 'flak', 800, 450);
  const gg = addCreature(e, 'icegargoyle', 900, 450);
  for (let i = 0; i < 40 && gg.hp === gg.maxHp; i++) step(e, 1);
  const dmg = gg.maxHp - gg.hp;
  assert.equal(dmg, Math.round(16.3 * 0.6), `armor 0.4: ${dmg}`);
});
ok('Storm Flak cannot be bought on W3-L5; Seeker Flak can', () => {
  const e = makeEngine(); const f = place(e, 'flak', 800, 450); f.level = 3;
  e.selectedDef = f; const before = e.crystals; toasts.length = 0;
  e.upgradeSelected('a');
  assert.ok(!f.spec, 'not specialized');
  assert.equal(e.crystals, before, 'no crystals spent');
  assert.ok(toasts.some((t) => t === 'Storm Flak: Opens in World 4.'), toasts.join('|'));
  e.upgradeSelected('b');
  assert.equal(f.spec, 'b'); assert.equal(e.crystals, before - 180);
});
ok('Archer still shoots fliers and ground (unchanged)', () => {
  const e = makeEngine(); place(e, 'archer', 800, 450);
  const h = addCreature(e, 'stormhawk', 850, 450); step(e, 2);
  assert.ok(e.projectiles.some((p: any) => p.target === h));
});

// Every other defender, creature and level equals the base copy.
const BASE = process.env.BASE;
if (BASE) {
  const B: any = await import(`${BASE}/src/data/level1.ts`);
  ok('only flak, the two creatures and W3-L5/W3-L6 defenders and lockedSpecs changed', () => {
    for (const k of Object.keys(B.DEFENDERS)) assert.deepEqual((DEFENDERS as any)[k], B.DEFENDERS[k], k);
    for (const k of Object.keys(B.CREATURES)) assert.deepEqual((CREATURES as any)[k], B.CREATURES[k], k);
    assert.deepEqual(Object.keys(DEFENDERS).sort(), [...Object.keys(B.DEFENDERS), 'flak'].sort());
    assert.deepEqual(Object.keys(CREATURES).sort(), [...Object.keys(B.CREATURES), 'stormhawk', 'icegargoyle'].sort());
    for (const id of Object.keys(B.LEVELS)) {
      const a: any = { ...(LEVELS as any)[id] }, b: any = { ...B.LEVELS[id] };
      if (id === 'w3-l5' || id === 'w3-l6') { delete a.defenders; delete b.defenders; delete a.lockedSpecs; }
      assert.deepEqual(a, b, id);
    }
  });
}
console.log(`${n} checks passed`);
