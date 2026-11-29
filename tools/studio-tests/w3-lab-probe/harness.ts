import { BattleEngine as CanvasBattleEngine } from './game/CanvasBattleEngine';
import { LEVELS, DEFENDERS } from './data/level1';
const noop = () => {};
const cb: any = new Proxy({}, { get: () => noop });
let E: any = null;
(window as any).H = {
  make(levelId: string, diff: string) {
    this.streak = 0;
    if (E) E.dispose();
    E = new (CanvasBattleEngine as any)(document.getElementById('c'), LEVELS[levelId], cb, diff);
    E.setPaused(true);
    return { crystals: E.crystals, anchor: E.anchor };
  },
  place(type: string, u: number, v: number) {
    const check = E.evaluateFreePlacement(u * 1600, v * 900, type);
    if (!check.valid) return 'invalid:' + check.reason;
    if (E.crystals < DEFENDERS[type as any].cost) return 'poor';
    const pad = { id: `free-${E.idCounter++}`, kind: check.kind, x: check.x, y: check.y, s: check.kind === 'trail' ? check.s : 0, def: null };
    E.pads.push(pad); const n = E.defenders.length; E.placeDefender(pad, type);
    return E.defenders.length > n ? 'ok' : 'refused';
  },
  upgrade(i: number, spec?: 'a' | 'b') {
    const d = E.defenders[i]; if (!d) return 'none';
    const before = E.crystals; E.selectedDef = d; E.upgradeSelected(spec); E.selectedDef = null;
    return E.crystals < before ? 'ok' : 'poor';
  },
  streak: 0,
  fluent() { // what the Fluent button does (RuneForgePanel computeSimRound): 7 clean words, Mega Forge every 8
    const t = this.streak + 7; const megas = Math.floor(t / 8); this.streak = t % 8;
    const c = 140 + megas * 115; E.grantCrystals(c); E.onSimulatedRound(7, E.locksReady, []); return c;
  },
  grant(n: number) { E.grantCrystals(n); },
  setLocks(v: boolean) { E.setLocksReady(v); },
  callWave() { E.callWave(); },
  power(id: string) { E.castHeroPower(id); },
  step(sec: number, dt = 1 / 60) { let t = 0; while (t < sec) { E.stepSimulation(dt); E.stepEffects?.(dt); t += dt; if (E.phase !== 'wave') break; } return this.state(); },
  state() { return { phase: E.phase, wave: E.wave, anchor: E.anchor, crystals: E.crystals, alive: E.creatures.filter((c: any) => c.alive).length, queue: E.spawnQueue.length, defs: E.defenders.map((d: any) => d.type + d.level + (d.spec || '')), powers: { ...E.powers } }; },
};
(window as any).READY = true;
