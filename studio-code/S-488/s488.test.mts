// S-488 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-488 in:
//   BASE=<the same Studio copy without S-488> OFFICE=<rift-runners root> node_modules/.bin/tsx <this file>
// Every reading here is a saved checker reply: robot voices (tools/robot-voice-test) and Mr. Scott's own marked tries
// (tools/studio-tests/mic-fixtures, tools/robot-voice-test/2026-12-24/real-voice-mr-scott.json).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const O = process.env.OFFICE!, V = path.join(O, 'tools/robot-voice-test'), FX = path.join(O, 'tools/studio-tests/mic-fixtures');
const B = (await import(path.join(process.env.BASE!, 'src/lib/speech.ts'))) as any;
const N = (await import(path.join(process.cwd(), 'src/lib/speech.ts'))) as any;
type Row = { src: 'robot' | 'scott'; file: string; target: string; said: string; right: boolean; rune: boolean; pattern?: string; vs?: string; json: any };
const rows: Row[] = [];
const ROBOT = ['2026-12-23/replies-all-worlds.jsonl', '2026-12-23-world6/replies-world6-more.jsonl', '2026-12-24/replies-world6-rest.jsonl', '2026-12-24-w1-w5/replies-w1-w5.jsonl',
  '2026-12-24-w1-w5/replies-j-ch-sh-y.jsonl', '2026-12-25-long-e/replies-nasal-e-i.jsonl', '2026-12-25-long-vowels/replies-long-vowels.jsonl', '2026-12-25-long-words/replies-long-words.jsonl',
  'w7l3/replies-w7l3.jsonl', 'w7l4/replies-w7l4.jsonl', 'w7l4-first-part/replies-first-part.jsonl', 'w7l4-r-vowel/replies-r-vowel.jsonl', 'w8l1/replies-w8l1.jsonl', 'w8l2/replies-w8l2.jsonl'];
for (const f of ROBOT) for (const l of fs.readFileSync(path.join(V, f), 'utf8').trim().split('\n')) {
  const r = JSON.parse(l);
  if (r.json?.status === 'Success' && r.json.word) rows.push({ src: 'robot', file: f, target: r.target, said: r.said, right: r.ok === 1, rune: r.kind === 'rune', pattern: r.pattern, vs: r.vowelSound || undefined, json: r.json });
}
const seen = new Set<string>();
for (const f of [...fs.readdirSync(FX).filter((x) => x.endsWith('.json')).sort().map((x) => path.join(FX, x)), path.join(V, '2026-12-24/real-voice-mr-scott.json')]) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const t of d.tries || d) {
    const b = t.azure?.body, k = t.time + '|' + t.word;
    if (!b || b.status !== 'Success' || !b.word || !t.mark || seen.has(k) || (t.outcome !== 'match' && t.outcome !== 'miss')) continue;
    seen.add(k);
    // mark says whether the game's answer was right, so the reading was right when a match was marked right or a miss was marked wrong.
    rows.push({ src: 'scott', file: path.basename(f), target: t.word, said: t.said || '', right: (t.outcome === 'match') === (t.mark === 'right'), rune: t.kind === 'rune', pattern: t.pattern, vs: t.vowelSound, json: b });
  }
}
const BLEND = /^(bl|cl|fl|gl|pl|sl|br|cr|dr|fr|gr|pr|tr)/;
const run = (S: any, r: Row, o: any = {}) => S.scoreAzureWord(r.json, r.target, r.rune, { pattern: r.pattern, vowelSound: r.vs, grace: false, profile: null, spanishL1: false, ...o });
const kind = (s: any) => (s.outcome !== 'match' ? 'miss' : s.diagnostic.doubt ? 'check' : 'pass');
const OPTS = [{}, { spanishL1: true }, { grace: true }];
let n = 0, pass = 0;
const ok = (name: string, fn: () => void) => { n++; try { fn(); pass++; console.log('  ok   ' + name); } catch (e: any) { console.log('  FAIL ' + name + '\n       ' + String(e.message).split('\n')[0]); } };
const blend = rows.filter((r) => BLEND.test(r.target)), rest = rows.filter((r) => !BLEND.test(r.target));
console.log(`saved replies: ${rows.length} (robot ${rows.filter((r) => r.src === 'robot').length}, Mr. Scott ${rows.filter((r) => r.src === 'scott').length}); l and r blend words: ${blend.length}`);

ok('words that do not start with an l or r blend: outcome, note and Sound check mark are the same as before (Spanish voice fit and grace on and off)', () => {
  for (const r of rest) for (const o of OPTS) { const a = run(B, r, o), b = run(N, r, o); assert.equal(b.outcome + '|' + b.note + '|' + JSON.stringify(b.diagnostic.doubt || null), a.outcome + '|' + a.note + '|' + JSON.stringify(a.diagnostic.doubt || null), r.target + '>' + r.said); }
});
ok('blend words: the only change is a miss that becomes a pass with a Sound check. No pass is lost and no miss becomes a plain pass', () => {
  for (const r of blend) for (const o of OPTS) { const a = kind(run(B, r, o)), b = kind(run(N, r, o)); assert.ok(a === b || (a === 'miss' && b === 'check'), `${r.target}>${r.said} ${a} to ${b}`); }
});
const tally = (set: Row[]) => { const t = { n: set.length, missBefore: 0, missAfter: 0, checkBefore: 0, checkAfter: 0, plainBefore: 0, plainAfter: 0 }; for (const r of set) { const a = kind(run(B, r)), b = kind(run(N, r)); if (a === 'miss') t.missBefore++; if (b === 'miss') t.missAfter++; if (a === 'check') t.checkBefore++; if (b === 'check') t.checkAfter++; if (a === 'pass') t.plainBefore++; if (b === 'pass') t.plainAfter++; } return t; };
ok("Mr. Scott's right readings of blend words: refusals fall by half or more", () => {
  const t = tally(blend.filter((r) => r.src === 'scott' && r.right)); console.log('     ' + JSON.stringify(t));
  assert.ok(t.missAfter * 2 <= t.missBefore && t.missBefore >= 6);
});
ok("Mr. Scott's Dec 27 tries: of the 5 refused right readings of blast and blend, 4 now pass with a Sound check; his 8 accepted ones do not change", () => {
  const d = blend.filter((r) => r.file === '2026-12-27b.json' && r.right && ['blast', 'blend'].includes(r.target));
  const was = d.filter((r) => kind(run(B, r)) === 'miss'), now = was.filter((r) => kind(run(N, r)) === 'check');
  assert.equal(d.length, 13); assert.equal(was.length, 5); assert.equal(now.length, 4);
  for (const r of d.filter((x) => kind(run(B, x)) !== 'miss')) assert.equal(kind(run(N, r)), kind(run(B, r)));
});
ok('robot voices, right readings of blend words: at least 1 refusal in 6 is rescued', () => {
  const t = tally(blend.filter((r) => r.src === 'robot' && r.right)); console.log('     ' + JSON.stringify(t));
  assert.ok((t.missBefore - t.missAfter) * 6 >= t.missBefore);
});
ok('robot voices, wrong readings of blend words: none more passes plainly; under 3 in 100 move from a miss to a Sound check', () => {
  const t = tally(blend.filter((r) => r.src === 'robot' && !r.right)); console.log('     ' + JSON.stringify(t));
  assert.equal(t.plainAfter, t.plainBefore); assert.ok((t.missBefore - t.missAfter) <= t.n * 0.03);
});
ok('a dropped first sound ("lap" for clap) is still refused at least 8 times in 10', () => {
  const d = blend.filter((r) => !r.right && r.said === r.target.slice(1)); const t = tally(d); console.log('     ' + JSON.stringify(t));
  assert.ok(d.length >= 10 && t.missAfter >= d.length * 0.8);
});
console.log(`${pass} of ${n} pass`);
process.exit(pass === n ? 0 : 1);
