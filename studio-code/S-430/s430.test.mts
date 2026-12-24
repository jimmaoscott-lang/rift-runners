// S-430 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-430:
//   BASE=<the Studio before S-430> IPA=<w7l4_list.py --mic OUT.json> REPLIES="a.jsonl b.jsonl" node_modules/.bin/tsx <this file>
// The mic says which tile a Shifting Sands miss sits in; pass and miss never change.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), P = await imp(here, 'src/data/partWords.ts');
const SB = await imp(BASE, 'src/lib/speech.ts'), PB = await imp(BASE, 'src/data/partWords.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 900)); } }
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const REAL = Object.keys(IPA);
const TILES: Record<string, string[]> = {};
for (const e of L.LEVELS['w7-l4'].realWords) TILES[e.w] = e.tiles;
const pat = (w: string) => { const i = P.PART_WORDS[w]; return i.root ? 'roots' : i.end === 'cher' ? 'ture' : i.end === 'able' ? 'able' : 'tion_sion'; };
const LEN: any = { shun: 3, zhun: 3, cher: 1, able: 4 };
const ends = (w: string) => { const e = P.PART_WORDS[w].end; return !e ? 0 : e === 'cher' ? (IPA[w].at(-1) === 'ɹ' ? 3 : 2) : LEN[e]; };
type Ph = [string, number, string?];
const reply = (heard: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (M: any, w: string, r: any, o: any = {}) => M.scoreAzureWord(r, w, false, { pattern: pat(w), grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];

ok('the table: every listed word is a Shifting Sands word, one number per tile before the ending, and the numbers add up to its sounds', () => {
  assert.equal(Object.keys(P.PART_TILE_SOUNDS).length, 34);
  for (const [w, c] of Object.entries(P.PART_TILE_SOUNDS) as [string, number[]][]) {
    assert.ok(TILES[w] && IPA[w], w); const hasEnd = Boolean(P.PART_WORDS[w].end);
    assert.equal(c.length, TILES[w].length - (hasEnd ? 1 : 0), w); assert.ok(c.length >= 2, w);
    assert.equal(c.reduce((a, x) => a + x, 0), IPA[w].length - ends(w), w);
  }
  // every word with two or more tiles before the ending is listed, but for the three whose first vowel and r are one sound
  const missing = REAL.filter((w) => TILES[w].length - (P.PART_WORDS[w].end ? 1 : 0) >= 2 && !P.PART_TILE_SOUNDS[w]);
  assert.deepEqual(missing.sort(), ['direction', 'erupt', 'eruption']);
  assert.equal(JSON.stringify(P.PART_WORDS), JSON.stringify(PB.PART_WORDS));
});
ok('espansion for expansion: a miss, the ending was heard, tile 1 (ex); every mode', () => {
  for (const m of MODES) {
    const r = sc(S, 'expansion', reply('expansion', 70, IPA.expansion.map((p, i) => (i === 1 ? [p, 0, 's'] : [p, 95]) as Ph)), m);
    assert.equal(r.outcome, 'miss'); assert.deepEqual(r.diagnostic.firstPart, { tile: 0 }); assert.match(r.note, /miss before the ending, tile 1/);
  }
});
ok('a slip in any tile before the ending names that tile; a word with one tile there names tile 1', () => {
  const bad: string[] = [];
  for (const w of REAL) { const e = ends(w); if (!e) continue; const c: number[] = P.PART_TILE_SOUNDS[w] || (TILES[w].length === 2 ? [IPA[w].length - e] : null); if (!c) continue;
    let at = 0; c.forEach((k, t) => { // two sounds of the tile are gone (the first consonant alone is never enough)
      const hit = [at, at + 1].filter((i) => i < at + k && !['ə', 'ɚ'].includes(IPA[w][i])); const hits = hit.length ? hit : [at];
      if (hits.length === 1 && hits[0] === 0 && !/[æɛɪɑɔʌəeiaouɚɝʊ]/.test(IPA[w][0][0])) { at += k; return; }
      if (hits.some((i) => ['ə', 'ɚ'].includes(IPA[w][i]))) { at += k; return; }
      const r = sc(S, w, reply(w, 60, IPA[w].map((p, i) => (hits.includes(i) ? [p, 3, 'h'] : [p, 92]) as Ph)));
      if (!(r.outcome === 'miss' && r.diagnostic.firstPart?.tile === t)) bad.push(`${w} tile ${t} ${JSON.stringify(r.diagnostic.firstPart)} ${r.note}`); at += k; }); }
  assert.deepEqual(bad, []);
});
ok('no tile, and the old card: the ending not heard, another ending, a clear read, a slip in the root itself', () => {
  const bad: string[] = [];
  for (const w of REAL) { const e = ends(w), len = IPA[w].length;
    const clear = sc(S, w, reply(w, 90, IPA[w].map((p) => [p, 90] as Ph))); if (clear.outcome !== 'match' || clear.diagnostic.firstPart) bad.push(w + ' clear');
    if (e) { const noEnd = sc(S, w, reply('x', 60, IPA[w].map((p, i) => (i >= len - e ? [p, 2, 'd'] : [p, 90]) as Ph))); if (noEnd.diagnostic.firstPart) bad.push(w + ' no ending ' + noEnd.note);
      const all = sc(S, w, reply('x', 20, IPA[w].map((p) => [p, 2, 'h'] as Ph))); if (all.diagnostic.firstPart) bad.push(w + ' nothing right ' + all.note); }
    else { const c: number[] | undefined = P.PART_TILE_SOUNDS[w]; const from = c ? c.slice(0, -1).reduce((a, x) => a + x, 0) : 0;
      const root = sc(S, w, reply('x', 50, IPA[w].map((p, i) => (i >= from ? [p, 2, 'h'] : [p, 92]) as Ph))); if (root.outcome !== 'miss' || root.diagnostic.firstPart) bad.push(w + ' root slip ' + root.note); } }
  assert.deepEqual(bad, []);
});
ok('a weak vowel read as a full vowel, or the first consonant alone, names no tile; the checker splitting the word another way names no tile', () => {
  const a = S.missedPartTile('affordable', P.PART_WORDS.affordable, [['ə', 20, 'æ'], ['f', 90], ['ɔɹ', 90], ['d', 90]].map(([p, score, top]: any) => ({ p, score, best: [{ p: top || p, score: 100 }] })));
  assert.equal(a, undefined);
  const b = S.missedPartTile('dependable', P.PART_WORDS.dependable, [['d', 0, 'ð'], ['ɪ', 90], ['p', 90], ['ɛ', 90], ['n', 90], ['d', 90]].map(([p, score, top]: any) => ({ p, score, best: [{ p: top || p, score: 100 }] })));
  assert.equal(b, undefined);
  const c = S.missedPartTile('expansion', P.PART_WORDS.expansion, [['ɪ', 90], ['k', 0, 's'], ['s', 90], ['p', 90], ['æ', 90]].map(([p, score, top]: any) => ({ p, score, best: [{ p: top || p, score: 100 }] })));
  assert.equal(c, undefined);
  const two = S.missedPartTile('expansion', P.PART_WORDS.expansion, [['ɪ', 90], ['k', 0, 's'], ['s', 90], ['p', 90], ['æ', 0, 'ʌ'], ['n', 90]].map(([p, score, top]: any) => ({ p, score, best: [{ p: top || p, score: 100 }] })));
  assert.equal(two, undefined);
});
ok('saved checker answers: pass, miss, the kind and the Sound check are the same as before on every line; older words keep their note too', () => {
  let lines = 0, first = 0, tile = 0; const bad: string[] = [];
  for (const f of (process.env.REPLIES || '').split(' ').filter(Boolean)) for (const l of fs.readFileSync(f, 'utf8').trim().split('\n')) { const r = JSON.parse(l); if (!r.json?.word) continue;
    for (const m of MODES) { lines++; const o = { pattern: r.pattern, ...m, profile: null };
      const a = SB.scoreAzureWord(r.json, r.target, r.kind === 'rune', o), b = S.scoreAzureWord(r.json, r.target, r.kind === 'rune', o);
      const strip = (x: any) => { const d = { ...x.diagnostic }; delete d.firstPart; return JSON.stringify([x.outcome, d]); };
      if (strip(a) !== strip(b)) bad.push(`${r.target} ${r.said}`);
      if (b.diagnostic.firstPart) { first++; if (b.diagnostic.firstPart.tile !== undefined) tile++; if (b.outcome !== 'miss' || !P.isPartPattern(r.pattern)) bad.push('firstPart on ' + r.target); if (!b.note.startsWith(a.note)) bad.push('note ' + r.target); }
      else if (a.note !== b.note) bad.push('note changed ' + r.target); } }
  console.log(`     ${lines} lines, ${first} with a miss before the ending or root, ${tile} of them with a tile`);
  assert.deepEqual(bad.slice(0, 5), []); assert.ok(lines > 1000);
});
ok('the Forge line', () => {
  const src = fs.readFileSync('src/components/RuneForgePanel.tsx', 'utf8');
  assert.ok(src.includes("return `You got the ${got}. Check ${tileKnown ? 'this part' : 'the first part'}, then read the word again.`;"));
  assert.ok(src.includes("const firstPart = isPartPattern(pat) && cur.kind !== 'rune' ? res.diagnostic?.firstPart : undefined;"));
  assert.equal((src.match(/openRuleForCurrent\(false\)/g) || []).length, (fs.readFileSync(path.join(BASE, 'src/components/RuneForgePanel.tsx'), 'utf8').match(/openRuleForCurrent\(false\)/g) || []).length);
});
console.log(`${pass} of ${n}`); process.exit(pass === n ? 0 : 1);
