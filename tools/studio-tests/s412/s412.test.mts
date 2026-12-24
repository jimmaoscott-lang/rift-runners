// S-412 test (Claude's, not copied into the Studio). Run from the Studio root:  node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const SR: any = await import(path.join(here, 'src/data/scoutReports.ts'));
const SL: any = await import(path.join(here, 'src/lib/scoutReport.ts'));
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const C = { ...SR.SCOUT_CREATURE };
const W6 = ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4', 'w6-l5'];
const id = (lv: string, w: string) => (w === 'brute' && lv.startsWith('w6') ? 'stormmech' : C[w]);
const all = () => Object.entries(SR.SCOUT_REPORTS as Record<string, any[]>).flatMap(([lv, rs]) => rs.map((r) => [lv, r] as [string, any]));
function order(wave: any): string[] { const out: string[] = []; let c = 0;
  const t = wave.groups.map((g: any) => { const s = g.delay !== undefined ? g.delay : c; c = s + g.count * g.gap; return [s, g.type]; });
  t.sort((a: any, b: any) => a[0] - b[0]); for (const [, ty] of t) if (!out.includes(ty)) out.push(ty); return out; }
const ref = '(?:storm |rock |blaze )?(\\w+)(?: beast)?';
/** kind of a World 6 question, and the creature id that answers it */
function solve(lv: string, r: any): [string, string | null] {
  const at = (w: string) => { const i = r.named.indexOf(id(lv, w === 'rock' ? 'rock' : w)); assert.ok(i >= 0, r.id + ' ' + w); return i; };
  const q = r.question.replace('the rock beast', 'the rock').replace('the blaze beast', 'the blaze'); let m;
  if (q === 'What will come last?') return ['last', r.named[r.named.length - 1]];
  if (q === 'What will not come in this wave?') return ['not', null];
  if ((m = new RegExp(`^What will follow the ${ref}\\?$`).exec(q))) return ['after', r.named[at(m[1]) + 1]];
  if ((m = new RegExp(`^What will the ${ref} follow\\?$`).exec(q))) return ['before', r.named[at(m[1]) - 1]];
  throw new Error('unknown question ' + r.question);
}
ok('no report says "close it out"', () => { for (const [, r] of all()) assert.ok(!/close it/.test(r.text), r.id); });
ok('every named list follows its wave on all four difficulties (a no-boss text leaves out the boss)', () => {
  for (const [lv, r] of all()) for (const d of ['easy', 'normal', 'hard', 'expert']) {
    let o = order(L.getLevelWaves(L.LEVELS[lv], d)[r.wave - 1]);
    if (r.wave === 7 && !r.final) o = o.filter((x) => x !== 'ashtitan' && x !== 'overlord');
    assert.deepEqual(r.named, o, r.id + ' ' + d); } });
ok('World 6: each answer is the only right one; wrong choices are in the wave', () => {
  for (const lv of W6) for (const r of SR.SCOUT_REPORTS[lv]) { const [k, a] = solve(lv, r);
    if (k === 'not') assert.ok(!r.named.includes(id(lv, r.answer)), r.id); else assert.equal(id(lv, r.answer), a, r.id);
    for (const o of r.others) { assert.ok(r.named.includes(id(lv, o)), r.id + ' ' + o); assert.notEqual(o, r.answer); }
    assert.equal(new Set([r.answer, ...r.others]).size, 3, r.id); } });
ok('World 6: the text names the creatures it should, never says first or last, never opens with the answer', () => {
  for (const lv of W6) for (const r of SR.SCOUT_REPORTS[lv]) { assert.ok(!/\b(first|last)\b/i.test(r.text), r.id);
    const w = r.text.toLowerCase().match(/[a-z]+/g); assert.notEqual(w[1], r.answer, r.id); assert.notEqual(w[2], r.answer, r.id);
    if (solve(lv, r)[0] === 'not') assert.ok(!w.includes(r.answer), r.id); } });
ok('World 6: no kind twice in a row; the three cards shown are three kinds; every level has its own order', () => {
  const seenOrders: string[] = [];
  for (const lv of W6) { const rs = SR.SCOUT_REPORTS[lv].filter((r: any) => !r.final); const ks = rs.map((r: any) => solve(lv, r)[0]);
    for (let i = 1; i < ks.length; i++) assert.notEqual(ks[i], ks[i - 1], rs[i].id);
    const shown: string[] = []; for (let w = 2; w <= 7; w++) { const r = SL.scoutReportFor(L.LEVELS[lv], 'normal', w); if (r) shown.push(solve(lv, r)[0]); }
    assert.equal(new Set(shown).size, 3, lv); console.log('     ' + lv + ' ' + shown.join(', ')); seenOrders.push(shown.join()); }
  assert.equal(new Set(seenOrders).size, 5); });
ok('Vault Gate Wave 6: true on Easy (no word about hiding), and the clock does slow the swarm', () => {
  const r = SR.SCOUT_REPORTS['w7-l1'].find((x: any) => x.id === 'w7a06'); assert.ok(!/hide|light/.test(r.text)); assert.equal(r.answer, 'slow');
  assert.ok(/clock slows each beast in its ring/.test(r.text)); assert.ok(!L.CREATURES.tombswarm.frostproof && !L.CREATURES.tombswarm.slowResist);
  for (const c of r.named) assert.ok(!L.CREATURES[c].frostproof && (L.CREATURES[c].slowResist || 0) < 1, c); });
ok('every word of every report, question and choice has a recorded clip', () => {
  const have = fs.readdirSync('public/assets/audio', { recursive: true } as any).map(String).filter((f) => /manifest.*\.json$/.test(f)).map((f) => fs.readFileSync('public/assets/audio/' + f, 'utf8')).join('\n');
  const miss = new Set<string>();
  for (const [, r] of all()) for (const w of `${r.text} ${r.question} ${r.answer} ${r.others.join(' ')}`.toLowerCase().match(/[a-z]+/g)!) if (!have.includes(`"${w}"`) && !have.includes(`:${w}"`)) miss.add(w);
  assert.equal([...miss].join(' '), ''); });
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
