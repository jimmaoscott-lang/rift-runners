// S-406 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-406 in:
//   BASE=<the same Studio copy without S-406> OFFICE=<rift-runners root> node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import * as crypto from 'node:crypto';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const O = process.env.OFFICE!, V = path.join(O, 'tools/robot-voice-test');
const B = (await import(path.join(process.env.BASE!, 'src/lib/speech.ts'))) as any;
const N = (await import(path.join(process.cwd(), 'src/lib/speech.ts'))) as any;
const T = (await import(path.join(process.cwd(), 'src/lib/tapCheck.ts'))) as any;
const read = (f: string) => {
  const seen = new Map<string, any>();
  for (const r of fs.readFileSync(path.join(V, f), 'utf8').trim().split('\n').map((l) => JSON.parse(l))) if (r.json?.word || !seen.has(r.file)) seen.set(r.file, r);
  return [...seen.values()].filter((r) => r.json?.word).map((r) => ({ ...r, set: f }));
};
const rows = [...read('2026-12-23/replies-all-worlds.jsonl'), ...read('2026-12-23-world6/replies-world6-more.jsonl'), ...read('2026-12-24/replies-world6-rest.jsonl'), ...read('2026-12-23/replies-rune-hall.jsonl')];
const o0 = { grace: false, profile: null, spanishL1: false };
const run = (S: any, r: any, o: any = {}) => S.scoreAzureWord(r.json, r.target, r.kind === 'rune', { pattern: r.pattern, vowelSound: r.vowelSound || undefined, ...o0, ...o });
// What the Forge does with a reply: a pass with a doubt becomes a Sound check.
const forge = (r: any, o: any = {}) => { const s = run(N, r, o); return s.outcome === 'match' && s.diagnostic.doubt ? 'check' : s.outcome; };
// The held-back half: words of the Dec 24 set picked by a hash of the word, before any limit was set. Never used for tuning.
const isHold = (r: any) => r.set.includes('rest') && parseInt(crypto.createHash('md5').update(r.target).digest('hex').slice(0, 2), 16) % 2 === 0;
const w6 = rows.filter((r) => r.world === 'w6' && r.kind === 'real' && r.pattern !== 'y_i');
const tally = (set: any[], o: any = {}) => {
  const right = set.filter((r) => r.ok), by: Record<string, number> = {}, chk: Record<string, number> = {};
  let wrongPass = 0, wrongCheck = 0;
  for (const r of set.filter((x) => !x.ok)) { const k = r.target + '>' + r.said, f = forge(r, o); by[k] = (by[k] || 0) + (f === 'match' ? 1 : 0); if (f === 'match') wrongPass++; if (f === 'check') wrongCheck++; }
  for (const r of right) if (forge(r, o) === 'check') chk[r.target] = (chk[r.target] || 0) + 1;
  return { pass: right.filter((r) => forge(r, o) === 'match').length, check: right.filter((r) => forge(r, o) === 'check').length, of: right.length,
    wrong: Object.values(by).filter((x) => x >= 2).length, words: Object.keys(by).length, wrongPass, wrongCheck, check3: Object.values(chk).filter((x) => x >= 3).length, by };
};
let n = 0, pass = 0;
const ok = (name: string, fn: () => void) => { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 500)); } };

ok('pass or miss never changes: every saved reply scores the same but for the doubt mark and its note', () => {
  for (const r of rows) for (const o of [{}, { grace: true }, { spanishL1: true }]) {
    const a = run(B, r, o), b = run(N, r, o); const { doubt, ...d } = b.diagnostic || {};
    assert.equal(JSON.stringify({ ...b, diagnostic: d, note: b.note.replace(/, doubt \S+ \d+/, '') }), JSON.stringify(a), r.target + ' ' + r.said);
  }
});
ok('tuning words: wrong readings that plainly pass fall from 29 of 64 to 14; 11 of 328 passing right readings get a Sound check', () => {
  const t = tally(w6.filter((r) => !isHold(r)));
  assert.deepEqual([t.wrong, t.words, t.check, t.pass + t.check, t.wrongCheck, t.wrongPass, t.check3], [14, 64, 11, 328, 58, 61, 0]);
});
ok('held-back words (the fair check): 11 of 28 fall to 6; 8 of 201 right readings get a Sound check; no word is checked in 3 voices', () => {
  const t = tally(w6.filter(isHold));
  assert.deepEqual([t.wrong, t.words, t.check, t.pass + t.check, t.wrongCheck, t.wrongPass, t.check3], [6, 28, 8, 201, 19, 26, 0]);
});
ok('named slips now open a Sound check in most voices', () => {
  const b = tally(w6).by;
  for (const k of ['finish>fanish', 'angry>ongry', 'simple>simkle', 'understand>underspand', 'cabin>camin', 'dirty>dirtigh']) assert.ok(b[k] <= 1, k + ' ' + b[k]);
  for (const k of ['planet>plamet', 'travel>traivel', 'downtown>downcown']) assert.ok(b[k] <= 3, k + ' ' + b[k]);
});
ok('Spanish voice fit, easier mic and voice fit: at most 1 passing right reading in 20 gets a Sound check', () => {
  for (const o of [{}, { spanishL1: true }, { grace: true }, { profile: { pattern: 'zz', targetFloor: 40, allowedHeard: [] } }]) { const t = tally(w6, o); console.log('     ' + JSON.stringify(o).slice(0, 30) + ' ' + t.check + ' of ' + (t.pass + t.check) + '; wrong readings plainly passing ' + t.wrong + ' of ' + t.words); assert.ok(t.check <= (t.pass + t.check) / 20); }
});
ok('World 6 made-up words and World 7 ending words: under 1 passing right reading in 6 gets a Sound check', () => {
  for (const [name, set] of [['World 6 made-up', rows.filter((r) => r.world === 'w6' && r.kind === 'rune')], ['World 7', rows.filter((r) => r.world === 'w7' || r.set.includes('rune-hall'))]] as any) {
    const right = set.filter((r: any) => r.ok && run(N, r).outcome === 'match'), c = right.filter((r: any) => forge(r) === 'check').length;
    const wrong = set.filter((r: any) => !r.ok && run(N, r).outcome === 'match'), wc = wrong.filter((r: any) => forge(r) === 'check').length;
    console.log('     ' + name + ': right ' + c + ' of ' + right.length + ' checked; wrong that passed ' + wc + ' of ' + wrong.length + ' checked'); assert.ok(c <= right.length / 6);
  }
});
ok('Worlds 1 to 5, one-part World 6 words and prefix words never get the doubt mark', () => {
  for (const r of rows.filter((x) => !['w6', 'w7'].includes(x.world) || x.pattern === 'y_i')) assert.equal(run(N, r).diagnostic?.doubt, undefined, r.target);
  const ph = [{ p: 'ɹ', score: 100 }, { p: 'i', score: 100 }, { p: 'p', score: 70, best: [{ p: 'k', score: 100 }] }, { p: 'l', score: 100 }, { p: 'eɪ', score: 100 }];
  assert.equal(N.scoreMultiPartWord({ accuracy: 95 }, ph, 60, 50, false, false, false, false, true).diagnostic.doubt, undefined);
  assert.ok(N.scoreMultiPartWord({ accuracy: 95 }, ph, 60, 50, false, false, false, false, false).diagnostic.doubt);
});
ok("Mr. Scott's real voice: his World 6 and World 7 words (Dec 24) and his 1,551 older lines", () => {
  const rv = JSON.parse(fs.readFileSync(path.join(V, '2026-12-24/real-voice-mr-scott.json'), 'utf8')).tries.filter((t: any) => t.azure?.body?.word);
  let c = 0; const chk: string[] = [];
  for (const t of rv) { const q = { pattern: t.pattern, vowelSound: t.vowelSound, ...o0 }; const a = B.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q), b = N.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q); assert.equal(a.outcome, b.outcome); if (b.diagnostic?.doubt) chk.push(t.word); c++; }
  console.log('     ' + c + ' real-voice tries; Sound check on: ' + (chk.join(', ') || 'none'));
  assert.ok(chk.length <= 2);
  const dir = path.join(O, 'tools/studio-tests/mic-fixtures'); let m = 0;
  for (const f of fs.readdirSync(dir)) for (const t of JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).tries) if (t.azure?.body) for (const o of [{}, { grace: true }, { spanishL1: true }]) {
    m++; const q = { pattern: t.pattern, ...o0, ...o }; assert.equal(JSON.stringify(N.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q)), JSON.stringify(B.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', q)), t.word);
  }
  console.log('     ' + m + ' older lines unchanged');
});
ok('the Sound check shows the word and its own two choices; missing guesses never crash', () => {
  assert.deepEqual(T.tapCheckChoices({ target: 'planet', partner: '', reason: 'unsure', expected: 'n', heard: 'm' }, ['planned', 'plant'], () => true), ['planet', 'planned', 'plant']);
  for (const x of w6.slice(0, 80)) { const j = JSON.parse(JSON.stringify(x)); for (const q of j.json.word.phonemes) delete q.best; assert.equal(run(N, j).diagnostic.doubt, undefined); }
});
console.log(`${pass} of ${n} passed`);
