// Draft of robot test plans 1 to 16 (docs/TEST-PLANS.md). Claude's tested reference for prompt S-82. Scratch only.
// From /home/claude/tests: scratch/node_modules/.bin/tsx testPlans_proto.ts LEVELS [DIFFS]   (env V=1 shows variants)
import { simulateBattle, DEFENDER_FIELD_LIMITS } from './scratch/src/balance/sim';
import { samplePlacementSpots, runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { LEVELS, DEFENDERS, CREATURES, DIFFICULTY_ORDER, getLevelWaves } from './scratch/src/data/level1';

const SPEC: any = { archer: 'b', spike: 'a', golem: 'a', frost: 'a', ember: 'a', tesla: 'a', rail: 'b', gravity: 'a', acid: 'a', foam: 'a' };
const AIR = ['archer', 'ember', 'tesla', 'rail'];
const DMG = ['rail', 'tesla', 'ember', 'acid', 'archer'];
const INTEL: any = { wisp: [], thornback: ['spike', 'golem'], bramble: ['ember', 'archer'], bat: ['archer'], splitter: ['ember'], brute: [], thornking: [],
  cinderimp: ['archer', 'tesla'], shieldbearer: ['rail'], shrieker: ['rail', 'archer'], weaver: ['rail'], ironwarden: ['rail', 'archer', 'tesla'],
  galewraith: ['frost', 'ember'], cragtroll: ['acid', 'ember'], shellback: ['acid', 'rail'], rimehound: ['foam', 'golem', 'tesla'], wyvern: ['archer', 'tesla', 'rail'] };
const SEL = [5003, 12922, 20841, 28760];
const ROLLS = Array.from({ length: 8 }, (_, i) => 7001 + i * 7919);

type Want = { type: string; at: 'rift' | 'anchor' | 'choke' | 'mid' | 'spread' | 'line'; target?: string };

function build(levelId: string, wants: Want[], order: 'tall' | 'wide', vary: boolean, noUp = false) {
  const L: any = (LEVELS as any)[levelId];
  const spots: any[] = samplePlacementSpots(levelId as any, 50);
  const trail = spots.filter((s) => s.kind === 'trail');
  const choke = [...(trail.length ? trail : spots)].sort((a, b) => spots.filter((t) => t.kind === 'tower' && Math.hypot(t.x - b.x, t.y - b.y) < 200).length - spots.filter((t) => t.kind === 'tower' && Math.hypot(t.x - a.x, t.y - a.y) < 200).length)[0];
  const mid = [...(trail.length ? trail : spots)].sort((a, b) => Math.abs(a.pathS - 0.55) - Math.abs(b.pathS - 0.55))[0];
  const used: any[] = [], items: any[] = [], count: any = {};
  for (const w of wants) {
    const lim = (DEFENDER_FIELD_LIMITS as any)[w.type];
    if (lim !== undefined && (count[w.type] || 0) >= lim) continue;
    const kind = (DEFENDERS as any)[w.type].kind;
    const pool = spots.filter((s) => s.kind === kind && !used.some((u) => u.id === s.id || (u.kind === s.kind && Math.hypot(u.x - s.x, u.y - s.y) < (kind === 'trail' ? 46 : 48))));
    if (!pool.length) continue;
    const cost = (s: any) => {
      if (w.at === 'rift') return s.pathS * 2000 - s.coverage;
      if (w.at === 'anchor') return (1 - s.pathS) * 2000 - s.coverage;
      if (w.at === 'choke') return Math.hypot(s.x - choke.x, s.y - choke.y) - s.coverage * 2.4;
      if (w.at === 'mid') return Math.hypot(s.x - mid.x, s.y - mid.y) - s.coverage * 2.4;
      if (w.at === 'line') return -s.coverage;
      const near = used.some((u) => Math.hypot(u.x - s.x, u.y - s.y) < 150) ? 10000 : 0;
      return near - s.coverage;
    };
    const s = pool.sort((a, b) => cost(a) - cost(b) || a.pathS - b.pathS)[0];
    used.push(s); count[w.type] = (count[w.type] || 0) + 1;
    items.push({ w, s });
  }
  let n = 0;
  const plan = items.map(({ w, s }, i) => ({ type: w.type, position: !L.freePlacement && s.padId ? s.padId : { u: s.u, v: s.v }, buyBeforeWave: 1,
    targetMode: vary ? ['first', 'last', 'strong'][i % 3] : (w.target || (w.type === 'rail' ? 'strong' : 'first')), order: 0, upgrades: [] as any[] }));
  const ups = [{ level: 2 }, { level: 3 }, { spec: '' }];
  const add = (p: any, k: number) => p.upgrades.push(k === 2 ? { spec: SPEC[p.type], buyBeforeWave: 1, order: n++ } : { ...ups[k], buyBeforeWave: 1, order: n++ });
  if (order === 'tall') {
    // Open with up to 3 towers (damage first), then finish one tower before starting the next.
    const first = [...plan].sort((a, b) => Number(DMG.includes(b.type)) - Number(DMG.includes(a.type))).slice(0, Number((globalThis as any).OPEN || process.env.OPEN || 3));
    first.forEach((p) => (p.order = n++)); first.forEach((p) => { if (!noUp) [0, 1, 2].forEach((k) => add(p, k)); });
    plan.filter((p) => !first.includes(p)).forEach((p) => { p.order = n++; if (!noUp) [0, 1, 2].forEach((k) => add(p, k)); });
  }
  else { plan.forEach((p) => (p.order = n++)); if (!noUp) [0, 1, 2].forEach((k) => plan.forEach((p) => add(p, k))); }
  return plan;
}

function run(levelId: string, diff: string, plan: any[], seed: number, acc: number) {
  return simulateBattle({ levelId, difficulty: diff, towerPlan: plan, readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25,
    strictBuildOrder: !(process.env.LOOSE || (globalThis as any).LOOSE_NOW), validatePlacement: true, useHeroPowers: !(globalThis as any).NOPOW, buyDuringWaves: true, spendLeftoverCrystals: !!(process.env.LOOSE || (globalThis as any).LOOSE_NOW), preservePlanOrder: true, saveHeroPowersForFinal: false } as any);
}
function stats(L: any, rs: any[]) {
  const n = rs.length;
  return { wins: rs.filter((r) => r.win).length, n, anchor: rs.reduce((a, r) => a + r.finalAnchor, 0) / n / L.anchor,
    final: rs.filter((r) => r.win || r.waves[r.waves.length - 1]?.isFinalWave).length, unspent: Math.round(rs.reduce((a, r) => a + r.finalCrystals, 0) / n) };
}
function best(levelId: string, diff: string, wants: Want[], acc: number, noUp = false) {
  const L: any = (LEVELS as any)[levelId];
  const vs: any[] = [];
  for (const order of noUp ? ['wide'] : ['tall', 'wide']) for (const vary of [false, true]) {
    const plan = build(levelId, wants, order as any, vary, noUp);
    const s = stats(L, SEL.map((x) => run(levelId, diff, plan, x, acc)));
    vs.push({ plan, name: `${order}/${vary ? 'varied' : 'set'}`, score: s.wins * 10 + s.anchor });
  }
  vs.sort((a, b) => b.score - a.score);
  return { ...stats(L, ROLLS.map((x) => run(levelId, diff, vs[0].plan, x, acc))), variant: vs[0].name, towers: vs[0].plan.length, plan: vs[0].plan };
}

const cyc = (types: string[], n: number, at: Want['at']): Want[] => (types.length ? Array.from({ length: n }, (_, i) => ({ type: types[i % types.length], at })) : []);

function weighted(levelId: string, diff: string, pickFor: (c: string) => string[], n: number): Want[] {
  const L: any = (LEVELS as any)[levelId];
  const score: any = {};
  for (const w of getLevelWaves(L, diff as any) as any[]) for (const g of w.groups || w.entries || w.creatures || []) {
    const c = g.type || g.creature; const cnt = g.count || 1; if (!(CREATURES as any)[c]) continue;
    const ts = pickFor(c).filter((t) => L.defenders.includes(t));
    for (const t of ts) score[t] = (score[t] || 0) + ((CREATURES as any)[c].hp * cnt) / ts.length;
  }
  if (!Object.keys(score).length) return [];
  score.archer = score.archer || 1;
  const have: any = {}, out: Want[] = [];
  for (let i = 0; i < n; i++) {
    const t = Object.keys(score).filter((k) => ((DEFENDER_FIELD_LIMITS as any)[k] ?? 99) > (have[k] || 0)).sort((a, b) => score[b] / ((have[b] || 0) + 1) - score[a] / ((have[a] || 0) + 1))[0];
    have[t] = (have[t] || 0) + 1; out.push({ type: t, at: 'line' });
  }
  return out;
}
// Counter rule from the game's own numbers: most damage per crystal after resist and armor.
function counterFor(L: any, c: string): string[] {
  const cr: any = (CREATURES as any)[c];
  const val = (t: string) => {
    if (cr.flying && !AIR.includes(t)) return 0;
    const res = t === 'ember' ? cr.fireResist || 0 : t === 'tesla' ? cr.electricResist || 0 : t === 'archer' ? cr.arrowResist || 0 : 0;
    const arm = t === 'rail' || t === 'acid' ? 0 : cr.armor || 0;
    return (1 - res) * (1 - arm);
  };
  const ts = L.defenders.filter((t: string) => DMG.includes(t));
  const top = Math.max(...ts.map(val));
  return ts.filter((t: string) => val(t) >= top * 0.9);
}

export function plansFor(levelId: string, diff: string) {
  const L: any = (LEVELS as any)[levelId];
  const D: string[] = L.defenders, has = (...t: string[]) => t.every((x) => D.includes(x));
  const dmg = DMG.filter((t) => D.includes(t));
  const price = D.filter((t) => (DEFENDER_FIELD_LIMITS as any)[t] === undefined).sort((a, b) => (DEFENDERS as any)[b].cost - (DEFENDERS as any)[a].cost);
  const P: [number, string, Want[] | null, string, boolean?][] = [];
  const aoe = ['tesla', 'ember'].filter((t) => D.includes(t));
  P.push([1, 'Kill box', has('golem') && aoe.length ? [{ type: 'golem', at: 'choke' }, ...cyc(aoe, 13, 'choke')] : null, 'W W W -']);
  P.push([2, 'Golem trap', has('golem', 'gravity', 'spike') ? [...cyc(['golem', 'golem', 'gravity', 'spike', 'spike'], 5, 'choke'), ...cyc(dmg, 9, 'choke')] : null, 'W W W C']);
  P.push([3, 'Frost ambush', has('frost') ? [{ type: 'frost', at: 'rift' }, ...cyc(dmg, 13, 'rift')] : null, 'W W W C']);
  P.push([4, 'Gravity cluster', has('gravity') ? [{ type: 'gravity', at: 'mid' }, ...cyc(dmg, 13, 'mid')] : null, 'W W C -']);
  P.push([5, 'Rail sniper', has('rail') ? [...Array(3).fill({ type: 'rail', at: 'line', target: 'last' }), ...cyc(dmg.filter((t) => t !== 'rail'), 11, 'spread')] : null, 'W W - N']);
  P.push([6, 'Two lines', [...cyc(dmg, 7, 'rift'), ...cyc(dmg, 7, 'anchor')].sort(() => 0), '- - B B']);
  P.push([7, 'Last stand', cyc(dmg, 14, 'anchor'), '- - - L']);
  P.push([8, 'Air heavy', cyc(D.filter((t) => AIR.includes(t)), 14, 'line'), '- - L L']);
  const flies = (getLevelWaves(L, diff as any) as any[]).some((w) => w.groups.some((g: any) => (CREATURES as any)[g.type]?.flying));
  P.push([9, 'Ground heavy', !flies ? null : cyc(D.filter((t) => !AIR.includes(t)), 14, 'line'), '- - L L']);
  P.push([10, 'Counter plan', weighted(levelId, diff, (c) => counterFor(L, c), 14), 'W W W C']);
  P.push([11, 'Intel cards', weighted(levelId, diff, (c) => INTEL[c] || [], 14), 'W W C -']);
  P.push([12, 'One of each', D.map((t) => ({ type: t, at: 'spread' as const })), 'W - L L']);
  P.push([13, 'Build only', cyc(dmg, 24, 'line'), L.worldId === 'w1' ? '- - - -' : 'L L L L', true]);
  P.push([15, 'Strong and weak pairs', cyc([price[0], price[price.length - 1]], 14, 'line'), 'W W C -']);
  P.push([16, 'Rift max stack', cyc(dmg, 20, 'rift'), 'W W - L']);
  return P;
}

export function verdict(want: string, s: any) {
  if (want === '-') return 'info';
  const r = s.wins / s.n;
  if (want === 'W') return r >= 0.75 ? 'PASS' : 'FAIL';
  if (want === 'L' || want === 'N') return r <= 0.25 ? 'PASS' : 'FAIL';
  if (want === 'C') return (r <= 0.75 || s.anchor <= 0.5) && (s.wins >= 1 || s.final >= s.n / 2) ? 'PASS' : r > 0.75 ? 'FAIL (easy)' : 'FAIL (hopeless)';
  return 'info';
}

// Tower checks 17 to 20 and alarms
function checks(id: string, diffs: string[]) {
  const L: any = (LEVELS as any)[id]; const D: string[] = L.defenders;
  const order = Object.keys(LEVELS as any).filter((k) => /^w\d/.test(k));
  const prev = order[order.indexOf(id) - 1];
  const newest = prev ? D.filter((t) => !(LEVELS as any)[prev].defenders.includes(t)) : [];
  const old = order.filter((k) => (LEVELS as any)[k].worldId < L.worldId).flatMap((k) => (LEVELS as any)[k].defenders);
  const oldSet = D.filter((t) => old.includes(t));
  const t0 = Date.now();
  for (const d of diffs) {
    const acc = (TARGET_ACCURACY_BY_DIFF as any)[d];
    const passing: { name: string; wants: Want[] }[] = [];
    for (const [num, name, wants, , noUp] of plansFor(id, d)) if (wants && wants.length && !noUp) { const s = best(id, d, wants, acc); if (s.wins >= 6) passing.push({ name: '#' + num, wants }); }
    const solo: string[] = [];
    for (const t of D) { const s = best(id, d, cyc([t], 14, 'line'), acc); solo.push(`${t} ${s.wins}/8`); }
    console.log(`${id} ${d} #17 all one tower: ${solo.join(', ')}`);
    if (newest.length) { const s = best(id, d, cyc(newest, 14, 'line'), acc); console.log(`${id} ${d} #19 newest only (${newest}): ${s.wins}/8`); }
    if (oldSet.length) { const s = best(id, d, cyc(oldSet, 14, 'line'), acc); console.log(`${id} ${d} #20 old favorites: ${s.wins}/8`); }
    const loo: string[] = [];
    for (const t of D) {
      const sub = DMG.filter((x) => x !== t && D.includes(x));
      let w = 0, tried = 0;
      for (const p of passing) { let k = 0; const wants = p.wants.flatMap((x) => (x.type !== t ? [x] : sub.length ? [{ ...x, type: sub[k++ % sub.length] }] : [])); const s = best(id, d, wants, acc); tried++; w = Math.max(w, s.wins); if (w >= 6) break; }
      loo.push(`${t} ${passing.length ? w + '/8' : 'no winner to test'}`);
    }
    const bi = DIFFICULTY_ORDER.indexOf(d as any);
    const rep: any = runBalanceBot({ levelId: id as any, difficulty: d as any, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K, refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed: getLabCellSeed(101, id as any, bi, LAB_ACCURACIES.indexOf(acc)), robotMode: 'mr_scott' } as any);
    const robot = (plan: any[]) => ROLLS.map((x) => simulateBattle({ levelId: id, difficulty: d, towerPlan: plan, readingAccuracy: acc, dt: 0.05, seed: x, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: Boolean(rep.optimal.saveHeroPowers) } as any));
    const rb = stats(L, robot(rep.optimal.plan)).wins;
    for (const t of D) {
      if (!rep.optimal.plan.some((p: any) => p.type === t)) continue;
      const kind = (DEFENDERS as any)[t].kind; const sub = DMG.filter((x) => x !== t && D.includes(x) && x !== 'rail');
      let k = 0; const plan = rep.optimal.plan.flatMap((p: any) => p.type !== t ? [p] : kind === 'trail' || !sub.length ? [] : [{ ...p, type: sub[k++ % sub.length] }]);
      console.log(`${id} ${d} #18 robot best without ${t}: ${stats(L, robot(plan)).wins}/8 (with ${rb}/8)`);
    }
    console.log(`${id} ${d} #18 leave one out (${passing.map((p) => p.name)}): ${loo.join(', ')}`);
  }
  console.log(`${id} checks time ${Math.round((Date.now() - t0) / 1000)}s`);
}

if (process.argv[2] && process.env.CHECKS) { for (const id of process.argv[2].split(',')) checks(id, (process.argv[3] || DIFFICULTY_ORDER.join(',')).split(',')); }
else if (process.argv[2]) {
  const levels = process.argv[2].split(',');
  const diffs = (process.argv[3] || DIFFICULTY_ORDER.join(',')).split(',');
  for (const id of levels) {
    const t0 = Date.now(); const got: any = {};
    for (const d of diffs) {
      const di = DIFFICULTY_ORDER.indexOf(d as any);
      const acc = (TARGET_ACCURACY_BY_DIFF as any)[d];
      for (const [num, name, wants, want, noUp] of plansFor(id, d)) {
        if (!wants || !wants.length) { if (d === diffs[0]) console.log(`${id} #${num} ${name}: not available`); continue; }
        const s = best(id, d, wants, acc, noUp);
        got[`${d}${num}`] = s;
        let w = want.split(' ')[di], v = verdict(w, s);
        if (w === 'B') { const k = (x: any) => (x ? x.wins * 10 + x.anchor : 0); v = k(s) > Math.max(k(got[`${d}3`]), k(got[`${d}7`])) ? 'PASS' : 'FAIL'; }
        console.log(`${id} ${d} #${num} ${name}: ${s.wins}/${s.n} wins ${Math.round(s.anchor * 100)}A, ${s.towers} towers, unspent ${s.unspent}, ${s.variant} [${w}] ${v}`);
      }
      for (const [num, name, wants] of plansFor(id, d)) if ((num === 10 || num === 11) && wants && wants.length && (d === 'easy' || d === 'normal')) { const s = best(id, d, wants, 0.6); console.log(`${id} ${d} #${num} ${name}, 60% reader: ${s.wins}/8 wins ${verdict('W', s)}`); }
      const top: any = Object.keys(got).filter((k) => k.startsWith(d)).map((k) => got[k]).sort((a: any, b: any) => b.wins * 10 + b.anchor - a.wins * 10 - a.anchor)[0];
      if (top) { (globalThis as any).NOPOW = true; const o = stats((LEVELS as any)[id], ROLLS.map((x) => run(id, d, top.plan, x, acc))); (globalThis as any).NOPOW = false; console.log(`${id} ${d} strongest test plan, powers off: ${o.wins}/8 wins ${Math.round(o.anchor * 100)}A (with powers ${top.wins}/8 ${Math.round(top.anchor * 100)}A)`); }
      // Plan 14: truly random towers and spots
      let seed = 99 + di; const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
      let wins = 0;
      for (let i = 0; i < 40; i++) {
        const L: any = (LEVELS as any)[id];
        const spots: any[] = samplePlacementSpots(id as any, 50); const used = new Set<string>(); const c: any = {}; const plan: any[] = []; let n = 0;
        for (let k = 0; k < 40 && plan.length < 14; k++) {
          const t = L.defenders[Math.floor(rnd() * L.defenders.length)];
          const pool = spots.filter((s) => s.kind === (DEFENDERS as any)[t].kind && !used.has(s.id));
          if (!pool.length || (c[t] || 0) >= ((DEFENDER_FIELD_LIMITS as any)[t] ?? 99)) continue;
          const s = pool[Math.floor(rnd() * pool.length)]; used.add(s.id); c[t] = (c[t] || 0) + 1;
          const p: any = { type: t, position: !L.freePlacement && s.padId ? s.padId : { u: s.u, v: s.v }, buyBeforeWave: 1, order: n++, upgrades: [] };
          if (rnd() < 0.5) p.upgrades.push({ level: 2, buyBeforeWave: 1, order: n++ }, { level: 3, buyBeforeWave: 1, order: n++ });
          plan.push(p);
        }
        (globalThis as any).LOOSE_NOW = true; const rr: any = run(id, d, plan, 31000 + i * 101, acc); (globalThis as any).LOOSE_NOW = false; if (rr.win) wins++; if (process.env.DBG && i < 3) console.log(plan.map((p) => p.type).join(), rr.win, rr.finalCrystals, rr.totalWavesRun, rr.placementWarnings?.slice(0, 3), JSON.stringify(rr.waves.map((x: any) => [x.wave, x.defendersBuilt, x.upgradesBought, x.anchorLost])));
      }
      console.log(`${id} ${d} #14 Random: ${wins}/40 wins ${d === 'easy' ? (wins >= 1 ? 'PASS' : 'FAIL') : wins <= 4 ? 'PASS' : 'FAIL'}`);
    }
    console.log(`${id} time ${Math.round((Date.now() - t0) / 1000)}s`);
  }
}
