// S-432 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-432:
//   BASE=<the Studio with S-431> IPA=<w7l4_list.py --mic OUT.json> REPLIES="a.jsonl b.jsonl" node_modules/.bin/tsx <this file>
// The missed tile: one tile before the ending always lights; a softer second look; pass and miss never change.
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
const L = await imp(here, 'src/data/level1.ts');
const TILES: Record<string, string[]> = {}; for (const e of L.LEVELS['w7-l4'].realWords) TILES[e.w] = e.tiles;
ok('one tile before the ending: every miss there names tile 1 (auction, frocture), whatever the scores', () => {
  const a = sc(S, 'action', reply('action', 60, IPA.action.map((p, i) => (i === 0 ? [p, 45, 'ɔ'] : [p, 90]) as Ph)));
  assert.equal(a.outcome, 'miss'); assert.deepEqual(a.diagnostic.firstPart, { tile: 0 });
  for (const w of Object.keys(IPA)) { const i = P.PART_WORDS[w]; if (!i.end || TILES[w].length !== 2) continue; assert.equal(S.missedPartTile(w, i, IPA[w].slice(0, 2).map((p) => snd([p, 90]))), 0, w); }
});
ok('the softer look: one sound under 60 with a clear other first guess names its tile; two tiles, a weak vowel or the first consonant do not', () => {
  const f = (w: string, hits: Record<number, Ph>) => S.missedPartTile(w, P.PART_WORDS[w], IPA[w].slice(0, P.PART_TILE_SOUNDS[w].reduce((a: number, x: number) => a + x, 0)).map((p, i) => snd(hits[i] || [p, 92])));
  assert.equal(f('expansion', { 4: ['æ', 55, 'ʌ'] }), 1); assert.equal(f('expansion', { 1: ['k', 50, 's'], 4: ['æ', 55, 'ʌ'] }), undefined);
  assert.equal(f('protection', { 2: ['ə', 20, 'i'] }), undefined); assert.equal(f('dependable', { 0: ['d', 50, 'ð'] }), undefined);
  assert.equal(f('expansion', { 4: ['æ', 65, 'ʌ'] }), undefined); assert.equal(f('export', { 4: ['ɔɹ', 50, 'ɚ'] }), undefined); assert.equal(f('export', { 1: ['k', 50, 's'] }), 0);
  assert.equal(f('expansion', { 1: ['k', 5, 's'], 4: ['æ', 55, 'ʌ'] }), 0); // a plain miss wins over a soft one
});
ok('saved checker answers: pass, miss, the kind, the note and the Sound check are the same as before; only the tile changes, and it is never taken away', () => {
  let lines = 0, more = 0; const bad: string[] = [];
  for (const r of ROWS) for (const m of MODES) { lines++; const o = { pattern: r.pattern, ...m, profile: null };
    const a = SB.scoreAzureWord(r.json, r.target, r.kind === 'rune', o), b = S.scoreAzureWord(r.json, r.target, r.kind === 'rune', o);
    const strip = (x: any) => { const d = { ...x.diagnostic }; delete d.firstPart; return JSON.stringify([x.outcome, d, x.note.replace(/, miss before the (ending|root)(, tile \d)?/, '')]); };
    if (strip(a) !== strip(b)) bad.push(`${r.target} ${r.said}`);
    const ta = a.diagnostic.firstPart?.tile, tb = b.diagnostic.firstPart?.tile; if (Boolean(a.diagnostic.firstPart) !== Boolean(b.diagnostic.firstPart) && P.PART_WORDS[r.target]?.end) bad.push('mark ' + r.target);
    if (ta !== undefined && tb !== ta) bad.push(`tile moved ${r.target} ${r.said}`); if (ta === undefined && tb !== undefined) more++; }
  console.log(`     ${lines} lines, ${more} misses gained a tile`); assert.deepEqual(bad.slice(0, 5), []); assert.ok(more > 100);
});
ok('the Forge: the lit tile goes off when the mic opens; a miss placed before the ending does not count toward the mic check', () => {
  const src = fs.readFileSync('src/components/RuneForgePanel.tsx', 'utf8');
  assert.ok(src.includes('    sound.duck(2);\n    setCheckTileIdx(null); // S-432'));
  assert.ok(src.includes("if (cur.kind !== 'rune' && res.diagnostic?.kind !== 'consonant' && !(isPartPattern(pat) && res.diagnostic?.firstPart)) {"));
});
console.log(`${pass} of ${n}`); process.exit(pass === n ? 0 : 1);
