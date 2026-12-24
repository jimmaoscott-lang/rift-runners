// S-411 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-406 and S-411 in:
//   BASE=<the same Studio copy with S-406 only> OFFICE=<rift-runners root> node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import * as crypto from 'node:crypto';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const O = process.env.OFFICE!, V = path.join(O, 'tools/robot-voice-test');
const B = (await import(path.join(process.env.BASE!, 'src/lib/speech.ts'))) as any;
const N = (await import(path.join(process.cwd(), 'src/lib/speech.ts'))) as any;
const read = (f: string) => {
  const seen = new Map<string, any>();
  for (const r of fs.readFileSync(path.join(V, f), 'utf8').trim().split('\n').map((l) => JSON.parse(l))) if (r.json?.word || !seen.has(r.file)) seen.set(r.file, r);
  return [...seen.values()].filter((r) => r.json?.word).map((r) => ({ ...r, src: f }));
};
const NEW = ['2026-12-24-w1-w5/replies-w1-w5.jsonl', '2026-12-24-w1-w5/replies-j-ch-sh-y.jsonl'];
const OLD = ['2026-12-23/replies-all-worlds.jsonl', '2026-12-23-world6/replies-world6-more.jsonl', '2026-12-24/replies-world6-rest.jsonl', '2026-12-23/replies-rune-hall.jsonl'];
const rows = [...NEW, ...OLD].flatMap(read);
const o0 = { grace: false, profile: null, spanishL1: false };
const run = (S: any, r: any, o: any = {}) => S.scoreAzureWord(r.json, r.target, r.kind === 'rune', { pattern: r.pattern, vowelSound: r.vowelSound || undefined, ...o0, ...o });
// The held-back half: words picked by a hash of the word before any limit was set. Never used for tuning.
const isHold = (r: any) => crypto.createHash('md5').update(r.target).digest()[0] % 2 === 0;
const one = rows.filter((r) => ['w1', 'w2', 'w3', 'w4', 'w5'].includes(r.world));
const tally = (set: any[]) => {
  const by: Record<string, [number, number]> = {};
  for (const r of set.filter((x) => !x.ok)) { const k = r.src + r.target + '>' + r.said, s = run(N, r); by[k] = by[k] || [0, 0]; if (s.outcome === 'match') { by[k][0]++; if (!s.diagnostic.doubt) by[k][1]++; } }
  const right = set.filter((r) => r.ok).map((r) => run(N, r)).filter((s) => s.outcome === 'match');
  return { wrong: Object.keys(by).length, before: Object.values(by).filter((x) => x[0] >= 2).length, after: Object.values(by).filter((x) => x[1] >= 2).length, right: right.length, checked: right.filter((s) => s.diagnostic.doubt).length };
};
let n = 0, pass = 0;
const ok = (name: string, fn: () => void) => { n++; try { fn(); pass++; console.log('  ok   ' + name); } catch (e: any) { console.log('  FAIL ' + name + '\n       ' + String(e.message).split('\n')[0]); } };
ok('pass and miss are the same as before for every saved reply, Spanish voice fit on and off, grace on and off', () => {
  for (const r of rows) for (const o of [{}, { spanishL1: true }, { grace: true }]) assert.equal(run(N, r, o).outcome, run(B, r, o).outcome, r.target + '>' + r.said);
});
ok('World 6: the doubt mark is the same as with S-406 alone. World 7 ending words: the base word can now raise it (at most 1 right reading in 20)', () => {
  for (const r of rows.filter((x) => x.world === 'w6')) assert.deepEqual(run(N, r).diagnostic.doubt, run(B, r).diagnostic.doubt, r.target);
  const w7 = rows.filter((x) => x.world === 'w7').map((r) => ({ r, s: run(N, r) })).filter((x) => x.s.outcome === 'match');
  const right = w7.filter((x) => x.r.ok), wrong = w7.filter((x) => !x.r.ok);
  console.log('     World 7 passing clips: right ' + right.filter((x) => x.s.diagnostic.doubt).length + ' of ' + right.length + ' checked, wrong ' + wrong.filter((x) => x.s.diagnostic.doubt).length + ' of ' + wrong.length + ' checked');
  assert.ok(right.filter((x) => x.s.diagnostic.doubt).length <= right.length / 20);
});
ok('tuning words: wrong readings that plainly pass fall by more than 40%; under 5% of right readings get a Sound check', () => {
  const t = tally(one.filter((r) => !isHold(r))); console.log('     ' + JSON.stringify(t));
  assert.ok(t.after <= t.before * 0.6 && t.checked <= t.right * 0.05);
});
ok('held-back words: the same, with under 7% of right readings checked', () => {
  const t = tally(one.filter(isHold)); console.log('     ' + JSON.stringify(t));
  assert.ok(t.after <= t.before * 0.6 && t.checked <= t.right * 0.07);
});
ok('or words read with a plain long o ("cone" for core, "mow" for more) get the Sound check in at least half of the passing clips', () => {
  for (const [t, s] of [['core', 'cone'], ['more', 'mow'], ['tore', 'tone']]) { const c = one.filter((r) => r.target === t && r.said === s).map((r) => run(N, r)).filter((x) => x.outcome === 'match'); assert.ok(c.length && c.filter((x) => x.diagnostic.doubt).length * 2 >= c.length, t); }
});
ok("Mr. Scott's real voice: at most 5 Sound checks in his passing tries, and both passing \"job\" for jab tries are caught", () => {
  const tries: any[] = JSON.parse(fs.readFileSync(path.join(V, '2026-12-24/real-voice-mr-scott.json'), 'utf8')).tries.slice();
  const dir = path.join(O, 'tools/studio-tests/mic-fixtures');
  for (const f of fs.readdirSync(dir)) tries.push(...JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).tries);
  const seen = new Set<string>(); let p = 0; const chk: string[] = [];
  for (const t of tries) { if (!t.azure?.body?.word) continue; const k = JSON.stringify(t.azure.body) + t.word; if (seen.has(k)) continue; seen.add(k);
    const q = { pattern: t.pattern, vowelSound: t.vowelSound, ...o0 }; const a = B.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q), b = N.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q);
    assert.equal(a.outcome, b.outcome); if (b.outcome === 'match') { p++; if (b.diagnostic.doubt && !a.diagnostic.doubt) chk.push(t.word + (t.mark === 'wrong' ? ' (he read it wrong)' : '')); } }
  console.log('     ' + p + ' passing tries; new Sound check on: ' + chk.join(', '));
  assert.ok(chk.length <= 5 && chk.filter((x) => x.startsWith('jab (he')).length === 2);
});
ok('Spanish voice fit on: short a and o, and short i and e, are left alone', () => {
  const r = one.find((x) => x.target === 'chap' && x.said === 'chop' && run(N, x).diagnostic.doubt)!;
  assert.ok(r); assert.equal(run(N, r, { spanishL1: true }).diagnostic.doubt, undefined);
});
ok('missing guesses never crash and never raise a doubt', () => {
  for (const x of one.slice(0, 200)) { const j = JSON.parse(JSON.stringify(x)); for (const q of j.json.word.phonemes) delete q.best; assert.equal(run(N, j).diagnostic.doubt, undefined); }
});
console.log(`${pass} of ${n} passed`);
