// S-470: on which levels does the "later pass" rule change where a road trap may go? Only Null Field should. Usage: tsx later_pass.mts STUDIO_BEFORE STUDIO_AFTER
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const [o, n] = process.argv.slice(2); const A: any = await import(o + '/src/balance/sim.ts'), B: any = await import(n + '/src/balance/sim.ts'), L: any = await import(n + '/src/data/level1.ts');
let ids = 0; const moved: string[] = [];
for (const id of L.LEVEL_ORDER) { const lv = L.LEVELS[id]; if (!lv.freePlacement) continue; ids++; let d = 0;
  const probe = (M: any) => { const out: string[] = []; for (let y = 60; y < 860; y += 24) for (let x = 40; x < 1560; x += 24) { const r = M(x, y); out.push(`${r.valid}|${r.reason}|${Math.round(r.x)}|${Math.round(r.y)}`); } return out; };
  const mk = (S: any) => { const s: any = new S.__Sim({ levelId: id, difficulty: 'normal', towerPlan: [], readingAccuracy: 1, seed: 1 }); return (x: number, y: number) => s.evaluateFreePlacement(x, y, 'spike'); };
  const a = probe(mk(A)), b = probe(mk(B)); a.forEach((q, i) => { if (q !== b[i]) d++; }); if (d) moved.push(`${id} ${d}`); }
console.log(`${ids} levels, changed on: ${moved.join(', ') || 'none'}`); process.exit(moved.length === 1 && moved[0].startsWith('w8-l2') ? 0 : 1);
