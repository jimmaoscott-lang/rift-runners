// Range fix stand-ins (Power Plan step 2, Dec 5). Mutates DEFENDERS / LEVELS in the scratch copy only.
// FIX=P price, D damage, L later Piercing Rail; combine with commas. K=strength (1 = full time-in-reach match).
import { DEFENDERS, LEVELS } from './scratch/src/data/level1';
const PTS: [number, number][] = [[5.8, 0.238], [8.6, 0.414], [11.0, 0.581]];
export function reachRatio(r: number): number {
  if (!r || r <= 8.6) return 1;
  const v = r <= 11 ? 0.414 + (0.581 - 0.414) * (r - 8.6) / 2.4 : 0.581 + (0.581 - 0.414) * (r - 11) / 2.4;
  return v / 0.414;
}
export function applyFix(levelId?: string) {
  const fx = (process.env.FIX || '').split(',').filter(Boolean); const k = Number(process.env.K || 1);
  const m = (r: number) => 1 + k * (reachRatio(r) - 1);
  for (const d of Object.values(DEFENDERS as any) as any[]) {
    if (!d.levels?.[0]?.range) continue;
    const rs = d.levels.map((l: any) => l.range);
    if (fx.includes('P')) {
      d.cost = Math.round(d.cost * m(rs[0]));
      d.up = d.up.map((c: number, i: number) => Math.round(c * m(rs[i + 1])));
      for (const s of ['a', 'b']) if (d.spec?.[s]) d.spec[s].cost = Math.round(d.spec[s].cost * m(d.spec[s].stats.range ?? rs[2]));
    }
    if (fx.includes('D') && !d.behavior) { // planned stand-ins (behavior set) are already sized with time in reach (Dec 5)
      for (const l of d.levels) if (l.dmg != null || l.damage != null) { const f = m(l.range); if (l.dmg != null) l.dmg /= f; if (l.damage != null) l.damage /= f; }
      for (const s of ['a', 'b']) { const st = d.spec?.[s]?.stats; if (!st) continue; const f = m(st.range ?? rs[2]); if (st.dmg != null) st.dmg /= f; if (st.burnDps != null) st.burnDps /= f; }
    }
  }
  if (fx.includes('L')) for (const L of Object.values(LEVELS as any) as any[]) L.lockedSpecs = { ...(L.lockedSpecs || {}), rail: 'a' };
}
