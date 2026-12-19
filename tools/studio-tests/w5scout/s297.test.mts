// S-297 test (Claude's, not copied into the Studio). Run from the Studio root:  node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const SR: any = await import(path.join(here, 'src/data/scoutReports.ts'));
const SL: any = await import(path.join(here, 'src/lib/scoutReport.ts'));
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
function order(wave: any): string[] { const out: string[] = []; let c = 0;
  const t = wave.groups.map((g: any) => { const s = g.delay !== undefined ? g.delay : c; c = s + g.count * g.gap; return [s, g.type]; });
  t.sort((a: any, b: any) => a[0] - b[0]); for (const [, ty] of t) if (!out.includes(ty)) out.push(ty); return out; }
const LV = ['w5-l2', 'w5-l3', 'w5-l4', 'w5-l5'];
const C = SR.SCOUT_CREATURE;
function kind(q: string): string {
  if (q === 'What will come first?') return 'first';
  if (q === 'What will come last?') return 'last';
  if (q === 'What will not come in this wave?') return 'not';
  const m = /^What will (\w+(?: \w+)?)\?$/.exec(q); assert.ok(m, 'unknown question ' + q); return 'act:' + m![1];
}
const ES: Record<string, string> = { first: '¿Qué va a venir primero?', last: '¿Qué va a venir al final?', not: '¿Qué no va a venir en esta ola?' };
ok('every World 5 report has its own question and a Spanish line; 25 reports', () => {
  let c = 0;
  for (const id of LV) for (const r of SR.SCOUT_REPORTS[id]) { c++; assert.ok(r.question, r.id); assert.ok(r.questionEs, r.id);
    const k = kind(r.question); if (ES[k]) assert.equal(r.questionEs, ES[k], r.id); }
  assert.equal(c, 25);
});
ok('named lists follow the waves on the main and Easy lists (the no-boss report leaves out the forge lord)', () => {
  for (const id of LV) { const lv = L.LEVELS[id];
    for (const r of SR.SCOUT_REPORTS[id]) for (const list of [lv.waves, lv.wavesByDifficulty?.easy].filter(Boolean)) {
      let o = order(list[r.wave - 1]); if (r.id === 'w5v07') o = o.filter((x) => x !== 'ashtitan');
      assert.deepEqual(r.named, o, r.id); } }
});
ok('each answer is right for its own question; wrong choices are in the wave and differ from the answer', () => {
  for (const id of LV) for (const r of SR.SCOUT_REPORTS[id]) {
    for (const w of [r.answer, ...r.others]) assert.ok(C[w], r.id + ' ' + w);
    assert.equal(new Set([r.answer, ...r.others]).size, 3, r.id);
    const idx = (w: string) => r.named.indexOf(C[w]);
    for (const o of r.others) assert.ok(idx(o) >= 0, r.id + ' wrong choice not in wave ' + o);
    const k = kind(r.question), t = r.text.toLowerCase();
    if (k === 'first') assert.equal(idx(r.answer), 0, r.id);
    else if (k === 'last') assert.equal(idx(r.answer), r.named.length - 1, r.id);
    else if (k === 'not') assert.equal(idx(r.answer), -1, r.id);
    else { const verb = k.slice(4);
      assert.equal(t.split('will ' + verb).length - 1, 1, r.id + ' action said once');
      const who = new RegExp(`the (?:\\w+ )?${r.answer}(?: herd| pack| flock)? will ${verb}\\b`);
      assert.ok(who.test(t), r.id + ' the answer does the action');
      assert.ok(idx(r.answer) >= 0, r.id); }
  }
});
ok('the text never says first or last and never opens with the answer', () => {
  for (const id of LV) for (const r of SR.SCOUT_REPORTS[id]) {
    assert.ok(!/\b(first|last)\b/i.test(r.text), r.id);
    const w = r.text.toLowerCase().match(/[a-z]+/g); assert.notEqual(w[1], r.answer, r.id); assert.notEqual(w[2], r.answer, r.id);
  }
});
ok('no two reports in a row ask the same thing, and the cards a student sees (Waves 3, 5, 7) all ask different things', () => {
  for (const id of LV) { const rs = SR.SCOUT_REPORTS[id]; const lv = L.LEVELS[id];
    const kinds = rs.map((r: any) => kind(r.question).replace(/^act:.*/, 'act'));
    for (let i = 1; i < rs.length; i++) if (!rs[i].final) assert.notEqual(kinds[i], kinds[i - 1], rs[i].id);
    for (const locks of [false, true]) {
      const seen: string[] = [];
      for (let w = 2; w <= 8; w++) { const r = SL.scoutReportFor(lv, 'normal', w, false, locks); if (r) seen.push(kind(r.question).replace(/^act:.*/, 'act')); }
      assert.equal(seen.length, 3, id); assert.equal(new Set(seen).size, 3, id + ' ' + seen.join(','));
    }
  }
});
ok('World 6 reports unchanged (six, Skyport Docks)', () => {
  const rs = SR.SCOUT_REPORTS['w6-l1']; assert.equal(rs.length, 6); assert.equal(rs[0].question, 'What will come last?');
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
