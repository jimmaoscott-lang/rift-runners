// S-431 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-431:
//   BASE=<the Studio before S-431> IPA=<w7l4_list.py --mic OUT.json> REPLIES="a.jsonl b.jsonl" node_modules/.bin/tsx <this file>
// The vowel with r of a Shifting Sands word: expert for export is refused; right readings do not change.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const S = await imp(here, 'src/lib/speech.ts'), P = await imp(here, 'src/data/partWords.ts'), SB = await imp(BASE, 'src/lib/speech.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 900)); } }
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const pat = (w: string) => { const i = P.PART_WORDS[w]; return i.root ? 'roots' : i.end === 'cher' ? 'ture' : i.end === 'able' ? 'able' : 'tion_sion'; };
type Ph = [string, number, string?];
const snd = ([p, score, top]: Ph) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] });
const reply = (heard: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(snd) } });
const sc = (M: any, w: string, r: any, o: any = {}) => M.scoreAzureWord(r, w, false, { pattern: pat(w), grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];
const ROWS = (process.env.REPLIES || '').split(' ').filter(Boolean).flatMap((f) => fs.readFileSync(f, 'utf8').trim().split('\n').map((l) => JSON.parse(l))).filter((r) => r.json?.word);
const kind = (s: any) => (s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : 'miss');
const with_ = (w: string, at: number, score: number, top: string, acc = 80) => reply(w, acc, IPA[w].map((p, i) => (i === at ? [p, score, top] : [p, 95]) as Ph));
ok('the table: ten words, every place holds a vowel with r and the length is the word\'s own', () => {
  assert.equal(Object.keys(P.PART_R_VOWEL).length, 10);
  for (const [w, spots] of Object.entries(P.PART_R_VOWEL) as [string, [number, number][]][]) for (const [at, len] of spots) { assert.equal(IPA[w].length, len, w); assert.ok(['ɔɹ', 'ɑɹ', 'ɝ', 'ɚ'].includes(IPA[w][at]), w); }
  const all = Object.keys(IPA).filter((w) => IPA[w].some((p) => ['ɔɹ', 'ɑɹ', 'ɝ'].includes(p)));
  assert.deepEqual(all.sort(), Object.keys(P.PART_R_VOWEL).sort());
});
ok('expert for export: a miss in every mode, and the root card (no tile); infirm for inform too', () => {
  for (const m of MODES) { const r = sc(S, 'export', with_('export', 4, 12, 'ɚ'), m); assert.equal(r.outcome, 'miss'); assert.equal(r.diagnostic.kind, 'vowel_swap'); assert.equal(r.diagnostic.firstPart, undefined); assert.match(r.note, /loud vowel ɔɹ heard as ɚ/);
    assert.equal(sc(S, 'inform', with_('inform', 3, 20, 'ɝ'), m).outcome, 'miss'); assert.equal(sc(SB, 'export', with_('export', 4, 12, 'ɚ'), m).outcome, 'match'); }
});
ok('before an ending the Forge gets the tile: affirdable lights ford, pertable lights port, deperture lights par', () => {
  assert.deepEqual(sc(S, 'affordable', with_('affordable', 2, 5, 'ɝ')).diagnostic.firstPart, { tile: 1 });
  assert.deepEqual(sc(S, 'portable', with_('portable', 1, 10, 'ɝ')).diagnostic.firstPart, { tile: 0 });
  assert.deepEqual(sc(S, 'departure', with_('departure', 3, 12, 'ɝ')).diagnostic.firstPart, { tile: 1 });
});
ok('a middling score (30 to 84) passes with one Sound check; 85 or more, or a first guess under 95, is left alone', () => {
  const at = (score: number) => S.rVowelSlip('report', IPA.report.map((p, i) => snd(i === 3 ? [p, score, 'ɑɹ'] : [p, 95])));
  assert.equal(at(29).lost, true); assert.equal(at(30).lost, false); assert.equal(at(84).lost, false); assert.equal(at(85), null);
  const d = sc(S, 'remarkable', with_('remarkable', 3, 75, 'ɝ', 92)); assert.equal(d.outcome, 'match'); assert.ok(d.diagnostic.doubt); // a Sound check
  const q = { ...snd(['ɔɹ', 20]), best: [{ p: 'ɚ', score: 90 }] }; assert.equal(S.rVowelSlip('report', IPA.report.map((p, i) => (i === 3 ? q : snd([p, 95])))), null);
});
ok('the same family is never a slip: er for the er of version, uh or r for the er of perform; the checker splitting the word another way', () => {
  assert.equal(S.rVowelSlip('version', IPA.version.map((p, i) => snd(i === 1 ? [p, 10, 'ɚ'] : [p, 95]))), null);
  assert.equal(S.rVowelSlip('perform', IPA.perform.map((p, i) => snd(i === 1 ? [p, 10, 'ə'] : [p, 95]))), null);
  assert.equal(S.rVowelSlip('perform', IPA.perform.map((p, i) => snd(i === 1 ? [p, 10, 'ɹ'] : [p, 95]))), null);
  assert.equal(S.rVowelSlip('export', IPA.export.slice(1).map((p) => snd([p, 5, 'ɚ']))), null);
});
ok('preform for perform: the er of per- with a long e as the first guess is a miss', () => {
  const r = sc(S, 'perform', with_('perform', 1, 11, 'i')); assert.equal(r.outcome, 'miss'); assert.deepEqual(r.diagnostic.firstPart, { tile: 0 });
});
ok('saved checker answers: every right reading is the same as before in four modes; older words the same line for line', () => {
  let right = 0, older = 0, b0 = 0, b1 = 0; const bad: string[] = [], now: Record<string, number> = {};
  for (const r of ROWS) for (const m of MODES) { const o = { pattern: r.pattern, ...m, profile: null };
    const a = SB.scoreAzureWord(r.json, r.target, r.kind === 'rune', o), b = S.scoreAzureWord(r.json, r.target, r.kind === 'rune', o);
    if (!P.isPartPattern(r.pattern)) { older++; if (a.outcome !== b.outcome || a.note !== b.note) bad.push('older ' + r.target); continue; }
    if (r.ok === 1) { right++; if (JSON.stringify([a.outcome, a.note, a.diagnostic]) !== JSON.stringify([b.outcome, b.note, b.diagnostic])) bad.push(`right ${r.target} ${r.voice}`); }
    if (r.ok === 0 && !Object.keys(m).length) { if (kind(a) === 'pass') b0++; if (kind(b) === 'pass') b1++; if (kind(a) !== kind(b)) now[`${r.target}/${r.said} ${kind(a)}>${kind(b)}`] = (now[`${r.target}/${r.said} ${kind(a)}>${kind(b)}`] || 0) + 1; if (kind(a) !== 'pass' && kind(b) === 'pass') bad.push('now passes ' + r.said); } }
  console.log(`     right readings ${right}, older lines ${older}; wrong readings that pass ${b0} > ${b1}`); console.log('     ' + JSON.stringify(now));
  assert.deepEqual(bad.slice(0, 5), []); assert.ok(right > 1000 && older > 20000);
});
console.log(`${pass} of ${n}`); process.exit(pass === n ? 0 : 1);
