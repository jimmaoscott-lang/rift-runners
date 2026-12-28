// trim.mts (Dec 28, Test 242): makes a plan a person can play. Drops towers from a smart plan one at a time while it still wins, on the BUILT level.
// tsx trim.mts trim PLAN.json OUT.json   |   tsx trim.mts score PLAN.json h1,h2 acc1,acc2 [ROLLS] [DIFF]      env ROOT = a Studio copy
import * as fs from 'fs'; import { spawn } from 'child_process';
const root = process.env.ROOT || '/home/claude/labroot'; const [mode, a, b, c, d, e] = process.argv.slice(2);
const ID = 'w8-l4';
if (mode === 'work') {
  const S: any = await import(`${root}/src/balance/sim.ts`);
  const jobs = JSON.parse(fs.readFileSync(a, 'utf8')); const out = [];
  for (const j of jobs) { let w = 0, an = 0; const per: number[] = [], late: number[] = []; let cr = 0, words = 0;
    for (const s of j.seeds) { const r = S.simulateBattle({ levelId: ID, difficulty: j.diff || 'hard', towerPlan: JSON.parse(JSON.stringify(j.plan)), readingAccuracy: j.acc, dt: 0.05, seed: s, readMode: j.read || 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: !!process.env.STRICT, validatePlacement: true, useHeroPowers: j.hero ?? true, buyDuringWaves: j.during ?? true, spendLeftoverCrystals: !process.env.STRICT, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: j.h });
      if (r.win) w++; an += r.finalAnchor; words += r.totalWordsRead; cr += r.waves.reduce((x: number, y: any) => x + y.crystalsFromReading + y.crystalsFromLocks + y.crystalsFromKills + y.crystalsFromWaveBonus, 0);
      r.waves.forEach((y: any, i: number) => { per[i] = (per[i] || 0) + y.anchorLost; }); if (process.env.WARN && r.placementWarnings.length) console.error(r.placementWarnings); }
    out.push({ k: j.k, w, an: an / j.seeds.length, lost: per.map((x) => +(x / j.seeds.length).toFixed(1)), cr: Math.round(cr / j.seeds.length), words: Math.round(words / j.seeds.length) }); }
  fs.writeFileSync(b, JSON.stringify(out)); process.exit(0);
}
let n = 0; const T = fs.mkdtempSync('/tmp/trim');
async function run(jobs: any[]) { const W = 4, parts: any[][] = Array.from({ length: W }, () => []); jobs.forEach((j, i) => parts[i % W].push(j));
  const res = await Promise.all(parts.filter((p) => p.length).map((p) => new Promise<any[]>((ok, no) => { const i = ++n; fs.writeFileSync(`${T}/${i}.in`, JSON.stringify(p)); const pr = spawn(`${root}/node_modules/.bin/tsx`, [process.argv[1], 'work', `${T}/${i}.in`, `${T}/${i}.out`], { stdio: ['ignore', 'inherit', 'inherit'] }); pr.on('exit', (x) => x ? no(new Error('worker')) : ok(JSON.parse(fs.readFileSync(`${T}/${i}.out`, 'utf8')))); })));
  return res.flat(); }
const seeds = (k: number, from = 9001) => Array.from({ length: k }, (_, i) => from + i * 7919);
if (mode === 'score') { const plan = JSON.parse(fs.readFileSync(a, 'utf8')); const k = Number(d || 40), jobs: any[] = [];
  for (const h of b.split(',').map(Number)) for (const acc of c.split(',').map(Number)) for (let q = 0; q < 4; q++) jobs.push({ k: `${h}|${acc}`, plan, h, acc, diff: e || 'hard', seeds: seeds(k).filter((_, i) => i % 4 === q), hero: process.env.NOHERO ? false : true, during: process.env.NODURING ? false : true, read: process.env.READ });
  const r = await run(jobs); for (const key of [...new Set(jobs.map((j) => j.k))]) { const g = r.filter((x) => x.k === key), m = (f: any) => g.reduce((x, y) => x + f(y), 0) / g.length; console.log(key, `wins ${g.reduce((x, y) => x + y.w, 0)}/${k}`, `anchor ${m((x: any) => x.an).toFixed(1)}`, 'lost by wave', [0, 1, 2, 3, 4, 5, 6, 7].map((i) => m((x: any) => x.lost[i] || 0).toFixed(1)).join(' '), `crystals ${Math.round(m((x: any) => x.cr))} words ${Math.round(m((x: any) => x.words))}`); }
} else { let plan = JSON.parse(fs.readFileSync(a, 'utf8')); const h = Number(process.env.H || 0.64), t0 = Date.now(), floor = Number(process.env.FLOOR || 0.5);
  let base = (await run([{ k: 0, plan, h, acc: 0.8, seeds: seeds(16) }]))[0]; console.log('start', plan.length, base.w, base.an.toFixed(1));
  while (plan.length > 6 && Date.now() - t0 < 100000) { const r = await run(plan.map((_: any, i: number) => ({ k: i, plan: plan.filter((_: any, x: number) => x !== i), h, acc: 0.8, seeds: seeds(16) }))); r.sort((x, y) => y.w * 100 + y.an - x.w * 100 - x.an);
    const top = r[0]; if (top.w < base.w - 1 && top.an < base.an - floor) break; console.log('drop', plan[top.k].type, plan[top.k].id, '->', plan.length - 1, 'wins', top.w, top.an.toFixed(1)); plan = plan.filter((_: any, x: number) => x !== top.k); base = { ...top, w: Math.max(base.w, top.w), an: Math.max(base.an, top.an) }; fs.writeFileSync(b, JSON.stringify(plan)); }
  console.log(plan.map((p: any) => p.type).join(' '));
}
