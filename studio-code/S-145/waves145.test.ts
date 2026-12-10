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

import { BattleEngine } from '../src/game/CanvasBattleEngine';
import { LEVELS } from '../src/data/level1';
const e: any = new BattleEngine(fakeEl(), LEVELS['w3-l5'], { onToast: noop, onSnapshot: noop, onBattleEnd: noop } as any);
const seen: Record<number, Record<string, number>> = {};
const counted = new Set<any>();
for (let w = 1; w <= 7; w++) {
  e.anchor = 1e9;
  e.startNextWave();
  for (let i = 0; i < 8000 && e.phase === 'wave'; i++) {
    e.anchor = 1e9; e.stepSimulation(0.05);
    for (const c of e.creatures) if (!counted.has(c)) { counted.add(c); const s = (seen[e.wave] ||= {}); s[c.type] = (s[c.type] || 0) + 1; }
  }
}
for (const [w, s] of Object.entries(seen)) console.log('wave', w, JSON.stringify(s));
