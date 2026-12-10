// S-153 Rift Seal gate test (engine). Run from the Studio root: node_modules/.bin/tsx tools/s153-gate.test.ts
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
import { LEVELS } from '../src/data/level1';
import { sealPay } from '../src/data/riftSeal';
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const toasts: string[] = [];
let snap: any = null;
function makeEngine(id: string): any {
  const e: any = new CanvasBattleEngine(fakeEl(), (LEVELS as any)[id], { onToast: (t: string) => toasts.push(t), onSnapshot: (s: any) => { snap = s; } } as any);
  e.creatures = []; e.spawnQueue = [];
  return e;
}
// Finish the running wave with nothing on the field.
function clearWave(e: any) { e.spawnQueue = []; e.creatures = []; for (let i = 0; i < 400 && e.phase === 'wave'; i++) e.stepSimulation(0.05); }
function playWaves(e: any, upTo: number) { while (e.wave < upTo) { e.callWave(); assert.equal(e.phase, 'wave'); clearWave(e); assert.equal(e.phase, 'between'); } }

ok('Stormspire Keep: locks full after Wave 6, the Seal is due and no wave can start (Send now, words, timer)', () => {
  const e = makeEngine('w3-l6'); playWaves(e, 6);
  e.emitSnapshot(); assert.equal(snap.sealDue, false, 'locks not full yet');
  e.onWordRead(true, []); assert.equal(e.locksReady, true); assert.equal(snap.sealDue, true); assert.equal(snap.sealDone, false);
  toasts.length = 0; e.callWave(); assert.equal(e.wave, 6); assert.equal(e.phase, 'between');
  assert.ok(toasts.includes('Read the Rift Seal to bring the Final Wave.'));
  for (let i = 0; i < 30; i++) e.onWordRead(true, []);
  assert.equal(e.wave, 6, 'reading words does not start the wave'); assert.equal(e.wordsUntilWave, 0);
  e.autoWaveTimer = 0.1; for (let i = 0; i < 20; i++) e.stepSimulation(0.05);
  assert.equal(e.wave, 6, 'the 3 second timer does not start it either'); assert.equal(e.phase, 'between');
});
ok('finishing the Seal: the next wave is the Final Wave and the boss group comes', () => {
  const e = makeEngine('w3-l6'); playWaves(e, 6); e.onWordRead(true, []);
  const c0 = e.crystals; e.grantCrystals(sealPay(LEVELS['w3-l6'], true, 'full')); assert.equal(e.crystals, c0 + 90);
  toasts.length = 0; e.completeRiftSeal();
  assert.equal(snap.sealDue, false); assert.equal(snap.sealDone, true);
  assert.ok(toasts.includes('Rift Seal read! The next wave is the Final Wave.'));
  e.callWave(); assert.equal(e.wave, 7); assert.equal(e.finalWave, true);
  e.completeRiftSeal(); // a second call does nothing
});
ok('words already banked: the Final Wave starts 3 seconds after the Seal', () => {
  const e = makeEngine('w3-l6'); playWaves(e, 6); e.onWordRead(true, []);
  for (let i = 0; i < 30; i++) e.onWordRead(true, []);
  toasts.length = 0; e.completeRiftSeal();
  assert.ok(toasts.includes('Rift Seal read! The Final Wave starts in 3 seconds.'));
  for (let i = 0; i < 58; i++) e.stepSimulation(0.05); assert.equal(e.wave, 6);
  for (let i = 0; i < 6; i++) e.stepSimulation(0.05); assert.equal(e.wave, 7); assert.equal(e.finalWave, true);
});
ok('locks full early: waves 1 to 6 run as before; the Seal waits until 6 waves are done', () => {
  const e = makeEngine('w3-l6'); e.onWordRead(true, []);
  for (let w = 1; w <= 6; w++) { assert.equal(snap.sealDue, false, 'before wave ' + w); e.callWave(); assert.equal(e.wave, w); assert.equal(e.finalWave, false); clearWave(e); }
  assert.equal(snap.sealDue, true);
});
ok('locks fill late (during Wave 8): Wave 7 and 8 are not final; the Seal is due when Wave 8 clears', () => {
  const e = makeEngine('w3-l6'); playWaves(e, 7); assert.equal(e.finalWave, false);
  e.callWave(); assert.equal(e.wave, 8); e.onWordRead(true, []); assert.equal(snap.sealDue, false, 'never during a wave');
  clearWave(e); assert.equal(e.phase, 'between'); assert.equal(snap.sealDue, true);
  assert.ok(toasts.some((t) => /All locks filled\. Read the Rift Seal to bring the Final Wave\.$/.test(t)));
  e.completeRiftSeal(); e.callWave(); assert.equal(e.wave, 9); assert.equal(e.finalWave, true);
});
ok('levels with no Seal are unchanged: W3-L5 and W2-L5 go straight to the Final Wave', () => {
  for (const id of ['w3-l5', 'w2-l5', 'w1-l1']) {
    const e = makeEngine(id); const min = (LEVELS as any)[id].minWaves;
    playWaves(e, min - 1); e.onWordRead(true, []); assert.equal(snap.sealDue, false, id);
    if (e.phase !== 'wave') e.callWave();
    assert.equal(e.wave, min, id); assert.equal(e.finalWave, true, id);
  }
});
console.log(`${n} checks passed`);
