// jamstat.mts: counts how long towers stand stopped (jammed). hook(S) wraps the Lab's wave step (scratch copy, in memory only);
// stat() gives tower-seconds in waves, tower-seconds stopped, and per tower id: seconds stopped, seconds with a Rift Leech inside
// REACH (default 8.6 reach units) of it, and seconds stopped out of those.
export const J: any = { towerSec: 0, frozenSec: 0, by: {} as Record<string, any> };
export function reset() { J.towerSec = 0; J.frozenSec = 0; J.by = {}; }
export function hook(S: any) {
  const P = S.__Sim.prototype; if (P.__jamHooked) return; P.__jamHooked = true;
  const orig = P.stepWaveTick; const R = Number(process.env.REACH || 8.6) * 26;
  P.stepWaveTick = function (dt: number) {
    const r = orig.call(this, dt);
    const leeches = this.creatures.filter((c: any) => c.alive && c.type === 'riftleech');
    for (const d of this.defenders) {
      if (this.getDefenderDef(d.type)?.kind !== 'tower') continue;
      const b = (J.by['p' + d.planIndex] ||= { type: d.type, frozen: 0, leechIn: 0, frozenIn: 0 });
      const fr = (d.frozenUntil || 0) > this.simClock; const inn = leeches.some((c: any) => Math.hypot(c.x - d.pad.x, c.y - d.pad.y) <= R);
      J.towerSec += dt; if (fr) { J.frozenSec += dt; b.frozen += dt; } if (inn) { b.leechIn += dt; if (fr) b.frozenIn += dt; }
    }
    return r;
  };
}
