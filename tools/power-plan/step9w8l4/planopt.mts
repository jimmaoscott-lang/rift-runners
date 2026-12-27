// planopt.mts START.json DIFF H OUT.json: hill-climb a smart plan on the 8 report seeds (score = wins x 100 + Anchor left).
// Moves: add a tower (type and legal spot at random, upgrades to L3 and a specialty), drop one, move one, shift a buy or
// upgrade wave, swap a specialty, change aim. ITER (default 400), ACC (Expert 0.95), WAVES (default ./waves_v2.json),
// MUST=type (every plan keeps at least one), RNG seed SEED. Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const [startPath, diff, hs, out] = process.argv.slice(2);
// BUILT=1 (Dec 22, S-380): the level as the game file has it, with no setup.
if (!process.env.BUILT) await apply(root, process.env.WAVES || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const h = Number(hs), acc = Number(process.env.ACC || 0.95);
let rs = Number(process.env.SEED || 7); const rnd = () => ((rs = (rs * 1103515245 + 12345) % 2147483648) / 2147483648);
const pick = <T,>(a: T[]) => a[Math.floor(rnd() * a.length)];
const lv = L.LEVELS['w8-l4'];
const NOT = (process.env.NOT || '').split(',');   // NOT=nova,starfall: the search never adds these (strip them from the start plan too)
const types: string[] = lv.defenders.filter((t: string) => L.DEFENDERS[t] && !L.DEFENDERS[t].waterOnly && !NOT.includes(t));
const sim0: any = new S.__Sim({ levelId: 'w8-l4', difficulty: 'easy', towerPlan: [], readingAccuracy: 1 });
const spots: Record<string, any[]> = { tower: [], trail: [] };
// SPOTSET=floor or rim (W8-L4): tower spots only inside or only outside the slope ring (hollowUv of the MAP file); NOTRAPS=1: no road pieces.
const HO: number[][] = (JSON.parse(fs.readFileSync(new URL(process.env.MAP || './map.json', import.meta.url), 'utf8')).hollowUv || []).map((p: number[]) => [p[0] * 1600, p[1] * 900]);
const inHollow = (x: number, y: number) => { let ins = false; for (let i = 0, j = HO.length - 1; i < HO.length; j = i++) { const [xi, yi] = HO[i], [xj, yj] = HO[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi) ins = !ins; } return ins; };
const SET = process.env.SPOTSET;
for (let x = 20; x < 1600; x += 20) for (let y = 20; y < 900; y += 20) for (const probeT of ['archer', 'spike']) { const ev = sim0.evaluateFreePlacement(x, y, probeT); if (ev.valid && ev.kind === 'tower' && SET && (SET === 'floor') !== inHollow(x, y)) continue; if (ev.valid && ev.kind === 'trail' && process.env.NOTRAPS) continue; if (ev.valid) spots[ev.kind]?.push({ u: +(x / 1600).toFixed(4), v: +(y / 900).toFixed(4) }); }
const legal = (plan: any[]) => S.simulateBattle({ levelId: 'w8-l4', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings.length === 0;
const seeds = process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : TP.TEST_PLAN_REPORT_SEEDS;
function score(plan: any[]) { let w = 0, a = 0; for (const seed of seeds) { const r = S.simulateBattle({ levelId: 'w8-l4', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h }); if (r.win) w++; a += r.finalAnchor; } return w * 100 + a / seeds.length; }
const must = process.env.MUST ? process.env.MUST.split(',') : [];
// A plan may not buy a specialty the level locks (stage 1b, Dec 23).
const lockOk = (p: any[]) => !p.some((t) => (t.upgrades || []).some((u: any) => u.spec && lv.lockedSpecs?.[t.type] === u.spec));
const ok = (p: any[]) => lockOk(p) && must.every((m) => p.some((t) => t.type === m)) && legal(p);
let P = JSON.parse(fs.readFileSync(startPath, 'utf8')); let best = score(P); let n = 1000;
console.log('start', best.toFixed(1));
const ITER = Number(process.env.ITER || 400);
for (let it = 0; it < ITER; it++) {
  const Q = JSON.parse(JSON.stringify(P)); const m = rnd();
  if (m < 0.22) { const ty = pick(types); const kind = L.DEFENDERS[ty].kind === 'trail' ? 'trail' : 'tower'; if (!spots[kind].length) continue; const w = 1 + Math.floor(rnd() * 7);
    const ups: any[] = []; const w2 = Math.min(8, w + Math.floor(rnd() * 3)); ups.push({ level: 2, buyBeforeWave: w2, order: n++ }); if (rnd() < 0.7) { const w3 = Math.min(8, w2 + Math.floor(rnd() * 2)); ups.push({ level: 3, buyBeforeWave: w3, order: n++ }); if (rnd() < 0.6 && L.DEFENDERS[ty].spec) ups.push({ spec: pick(Object.keys(L.DEFENDERS[ty].spec)), buyBeforeWave: Math.min(8, w3 + Math.floor(rnd() * 2)), order: n++ }); }
    Q.push({ id: 'o' + n, type: ty, position: pick(spots[kind]), buyBeforeWave: w, upgrades: ups, targetMode: ty === 'orbital' ? 'strong' : pick(['first', 'first', 'strong']), order: n++ }); }
  else if (m < 0.36 && Q.length > 3) Q.splice(Math.floor(rnd() * Q.length), 1);
  else if (m < 0.52) { const t = pick(Q); const kind = L.DEFENDERS[t.type].kind === 'trail' ? 'trail' : 'tower'; const near = spots[kind].filter((s) => Math.abs(s.u - t.position.u) < 0.08 && Math.abs(s.v - t.position.v) < 0.14); if (near.length) t.position = pick(near); }
  else if (m < 0.7) { const t = pick(Q); t.buyBeforeWave = Math.max(1, Math.min(8, t.buyBeforeWave + (rnd() < 0.5 ? -1 : 1))); }
  else if (m < 0.85) { const t = pick(Q); if (!t.upgrades?.length) continue; const u = pick(t.upgrades as any[]); u.buyBeforeWave = Math.max(1, Math.min(8, u.buyBeforeWave + (rnd() < 0.5 ? -1 : 1))); }
  else if (m < 0.93) { const t = pick(Q); const sp = (t.upgrades || []).find((u: any) => u.spec); if (sp) sp.spec = sp.spec === 'a' ? 'b' : 'a'; else continue; }
  else { const t = pick(Q); t.targetMode = pick(['first', 'strong', 'last']); }
  if (!ok(Q)) continue;
  const s = score(Q);
  if (s >= best) { if (s > best) console.log(it, s.toFixed(1), Q.length); best = s; P = Q; }
}
fs.writeFileSync(out, JSON.stringify(P)); console.log('best', best.toFixed(1));
