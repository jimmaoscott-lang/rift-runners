// Counts the Lab robot tower spots that reach no road (no road within 195 px) on every map.
// Usage: NEW=<studio copy> tsx dead_spots.mts   (columns: tower spots, coverage 0, farther than 156 px, farther than 195 px, ms)
const S = process.env.NEW!;
const B: any = await import(`${S}/src/balance/bot.ts`);
const L: any = await import(`${S}/src/data/level1.ts`);
const ids = Object.keys(L.LEVELS).filter((k) => /^w[1-4]-l\d$/.test(k));
for (const id of ids) {
  const lvl = L.LEVELS[id];
  const t0 = performance.now();
  const spots = B.samplePlacementSpots(id, 50, lvl).filter((s: any) => s.kind === 'tower');
  const ms = Math.round(performance.now() - t0);
  // distance from each spot to nearest road point (any path)
  const paths = [lvl.pathUv, ...(lvl.extraPathsUv || [])];
  const dist = (x: number, y: number) => {
    let best = Infinity;
    for (const p of paths) for (let i = 1; i < p.length; i++) {
      const ax = p[i-1][0]*1600, ay = p[i-1][1]*900, bx = p[i][0]*1600, by = p[i][1]*900;
      const dx = bx-ax, dy = by-ay; const t = Math.max(0, Math.min(1, ((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy||1)));
      best = Math.min(best, Math.hypot(ax+dx*t-x, ay+dy*t-y));
    }
    return best;
  };
  const d = spots.map((s: any) => dist(s.x, s.y));
  const c0 = spots.filter((s: any) => s.coverage === 0).length;
  const far = (r: number) => d.filter((v: number) => v > r).length;
  console.log(id.padEnd(6), 'towers', String(spots.length).padStart(3), 'cov0', String(c0).padStart(3), '>156', String(far(156)).padStart(3), '>195', String(far(195)).padStart(3), 'ms', ms);
}
