// S-390 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-381 and S-390 in:
//   BASE=<the same Studio copy without S-390> OFFICE=<rift-runners root> node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const O = process.env.OFFICE!, V = path.join(O, 'tools/robot-voice-test');
const B = (await import(path.join(process.env.BASE!, 'src/lib/speech.ts'))) as any;
const N = (await import(path.join(process.cwd(), 'src/lib/speech.ts'))) as any;
const read = (f: string) => fs.readFileSync(path.join(V, f), 'utf8').trim().split('\n').map((l) => JSON.parse(l)).filter((r) => r.json?.word);
const rows = [...read('2026-12-23/replies-all-worlds.jsonl'), ...read('2026-12-23-world6/replies-world6-more.jsonl')];
const o0 = { grace: false, profile: null, spanishL1: false };
const run = (S: any, r: any, o: any = {}) => S.scoreAzureWord(r.json, r.target, r.kind === 'rune', { pattern: r.pattern, vowelSound: r.vowelSound || undefined, ...o0, ...o });
let n = 0, pass = 0;
const ok = (name: string, fn: () => void) => { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 400)); } };
const w6 = rows.filter((r) => r.world === 'w6' && r.kind === 'real' && r.pattern !== 'y_i');
const tally = (S: any, o: any = {}) => {
  const right = w6.filter((r) => r.ok && run(S, r, o).outcome === 'match').length;
  const by: Record<string, number> = {};
  for (const r of w6.filter((x) => !x.ok)) by[r.target + '>' + r.said] = (by[r.target + '>' + r.said] || 0) + (run(S, r, o).outcome === 'match' ? 1 : 0);
  return { right, of: w6.filter((r) => r.ok).length, wrong: Object.values(by).filter((x) => x >= 2).length, words: Object.keys(by).length, by };
};
ok('World 6 real words, saved replies: wrong readings that pass fall from 39 of 40 to 11; right readings 169 to 163 of 171', () => {
  const a = tally(B), b = tally(N);
  assert.deepEqual([a.right, a.of, a.wrong, a.words], [169, 171, 39, 40]); assert.deepEqual([b.right, b.wrong], [163, 11]);
});
ok('Test 168 slips: no voice or one voice passes', () => {
  const b = tally(N).by;
  for (const k of ['zero>zemo', 'zero>zerro', 'explore>oxplore', 'sparkle>sparple', 'sparkle>sporkle', 'army>arny', 'poem>poom', 'starlight>starmight', 'fortress>furtress', 'fortress>forpress']) assert.ok(b[k] <= 1, k + ' ' + b[k]);
});
ok('easier mic, voice fit and Spanish voice fit: also better, and as kind to right readings', () => {
  for (const [o, max] of [[{ grace: true }, 18], [{ profile: { pattern: 'zz', targetFloor: 40, allowedHeard: [] } }, 18], [{ spanishL1: true }, 11]] as any) { const t = tally(N, o); assert.ok(t.wrong <= max && t.right >= 163, JSON.stringify(o) + t.wrong + ' ' + t.right); }
});
ok('a reply that missed before still misses; the only changes are a match, or an ending Sound check over a wrong base, to a miss', () => {
  for (const r of rows) { const a = run(B, r), b = run(N, r); if (JSON.stringify(a) !== JSON.stringify(b)) assert.ok((a.outcome === 'match' || a.diagnostic.kind === 'ending') && b.outcome === 'miss', r.target + ' ' + r.said); }
});
ok('Worlds 1 to 5 and one-part World 6 words (fly): every answer unchanged', () => {
  for (const r of rows.filter((x) => !['w6', 'w7'].includes(x.world) || x.pattern === 'y_i')) for (const o of [{}, { grace: true }, { spanishL1: true }]) assert.equal(JSON.stringify(run(N, r, o)), JSON.stringify(run(B, r, o)), r.target);
});
ok('Mr. Scott\'s saved mic tries: 0 answers changed', () => {
  let c = 0;
  const dir = path.join(O, 'tools/studio-tests/mic-fixtures');
  for (const f of fs.readdirSync(dir)) for (const t of JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).tries) if (t.azure?.body) for (const o of [{}, { grace: true }, { spanishL1: true }]) {
    c++; const q = { pattern: t.pattern, ...o0, ...o }; assert.equal(JSON.stringify(N.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q)), JSON.stringify(B.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q)), t.word);
  }
  console.log('     ' + c + ' lines');
});
ok('a swapped consonant is named, so it never counts toward Voice Check; missing guesses never crash', () => {
  const r = w6.find((x) => x.said === 'starmight' && x.voice === 'libri12');
  const d = run(N, r).diagnostic; assert.deepEqual([d.kind, d.expected, d.heard], ['consonant', 'l', 'm']);
  for (const x of w6.slice(0, 60)) { const j = JSON.parse(JSON.stringify(x)); for (const q of j.json.word.phonemes) delete q.best; assert.equal(run(N, j).outcome, run(B, j).outcome); }
});
console.log(`${pass} of ${n} passed`);
