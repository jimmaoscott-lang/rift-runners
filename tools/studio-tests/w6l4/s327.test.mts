// S-327 test (Claude's): Storm Gantry words. Run from a Studio copy root:
//   BASE=<Studio before S-327 (S-326 in)> WORDS_TS=<studio-code/S-327/w6l4-words.ts> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-328 and S-329) also needs a clip for every word, choice, rune, syl: part and rule line.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const A: any = await import(path.join(here, 'src/lib/audio.ts'));
const E: any = await import(path.join(here, 'src/data/ellSpanish.ts'));
const BG: any = await import(path.join(here, 'src/data/buildGround.ts'));
const BASE = process.env.BASE;
const LB: any = BASE ? await import(path.join(BASE, 'src/data/level1.ts')) : null;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w6-l4'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));

ok('Storm Gantry follows Cloud Deck in World 6', () => {
  assert.equal(lv.worldId, 'w6'); assert.equal(lv.num, 4); assert.equal(lv.name, 'Storm Gantry');
  assert.deepEqual(lv.vowels, ['multi3', 'v_v']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w6-l3'].nextLevelId, 'w6-l4'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-4), ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4']); assert.deepEqual(L.WORLDS.w6.levelIds, ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4']);
  const c: Record<string, number> = {};
  for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1;
  assert.deepEqual(c, { multi3: 50, v_v: 14 }); assert.equal(lv.runes.length, 12);
  assert.ok(BG.BUILD_GROUND['w6-l4']?.length, 'tower ground');
  for (const k of ['multi3', 'v_v']) assert.ok(L.getPatternRule(k)?.ruleAudioId, k);
});
ok('every word: tiles spell it (2 to 4 parts), first split before tile 1, two different choices not in the pool; runes tap only', () => {
  const pool = new Set(all().map((e: any) => e.w));
  for (const e of all()) {
    assert.ok(e.tiles.length >= 2 && e.tiles.length <= 4, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.targetTileIdx, 1, e.w);
    if (e.pattern === 'v_v') assert.equal(e.tiles.length, 2, e.w); else assert.ok(e.tiles.length >= 3, e.w);
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) { assert.notEqual(o, e.w); assert.ok(!pool.has(o), `${e.w}: ${o}`); }
    if (e.kind === 'rune') { assert.equal(e.noSpeak, true, e.w); assert.equal(e.azureRef, e.w); }
    else { assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); assert.equal(e.noSpeak, undefined, e.w); }
  }
  assert.equal(get('helicopter').tiles.length, 4);
  assert.ok(!get('asteroid') && get('telescope') && !get('disaster') && get('thunderstorm') && !get('bruen') && get('druen'), 'stage 2 swaps');
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 76);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('tile sounds: syl: parts, soft and "ee" parts where the word says them so', () => {
  assert.deepEqual(keys(get('fantastic')), ['syl:fan', 'syl:tas', 'syl:tic']);
  assert.deepEqual(keys(get('helicopter')), ['syl:hel', 'syl:i_soft', 'syl:cop', 'syl:ter']);
  assert.deepEqual(keys(get('animal')), ['syl:an', 'syl:i_soft', 'syl:mal']);
  assert.deepEqual(keys(get('telescope')), ['syl:tel', 'syl:e_soft', 'syl:scope']);
  assert.deepEqual(keys(get('document')), ['syl:doc', 'syl:u_soft', 'syl:ment']);
  assert.deepEqual(keys(get('radio')), ['syl:ra', 'syl:di_ee', 'syl:o']);
  assert.deepEqual(keys(get('idea')), ['syl:i', 'syl:de', 'syl:a_soft']);
  assert.deepEqual(keys(get('lion')), ['syl:li', 'syl:on']);
  assert.deepEqual(keys(get('diet')), ['syl:di', 'syl:et']);
  assert.deepEqual(keys(get('blinfatep')), ['syl:blin', 'syl:fa', 'syl:tep']);
  assert.deepEqual(keys(get('voem')), ['syl:vo', 'syl:em']);
});
ok('swap sets kept; each pattern\'s choices follow the plan', () => {
  assert.deepEqual(get('establish').options, ['establich', 'ostablish']); assert.deepEqual(get('benefit').options, ['venefit', 'bonefit']);
  assert.deepEqual(get('video').options, ['bideo', 'vadeo']); assert.deepEqual(get('violin').options, ['biolin', 'vaolin']);
  assert.deepEqual(get('fantastic').options, ['fantostic', 'fanpastic']); assert.deepEqual(get('quiet').options, ['quite', 'quiek']);
  assert.deepEqual(get('lion').options, ['lin', 'fion']);
});
ok('older levels unchanged (Cloud Deck only gains its next level)', () => {
  if (!LB) return;
  const strip = (x: any) => { const c = { ...x }; delete c.nextLevelId; return JSON.stringify(c, (k, v) => (typeof v === 'function' ? String(v) : v)); };
  for (const id of LB.LEVEL_ORDER) assert.equal(strip(L.LEVELS[id]), strip(LB.LEVELS[id]), id);
  for (const id of LB.LEVEL_ORDER) if (id !== 'w6-l3') assert.equal(L.LEVELS[id].nextLevelId, LB.LEVELS[id].nextLevelId, id);
});
ok('Spanish: 64 meanings, three caption lines', () => {
  for (const id of ['w6-l04-open-v1-1', 'w6-l04-vic-v1-1', 'w6-l04-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
  assert.equal(lv.realWords.filter((e: any) => E.WORD_GLOSSES[e.w]).length, 64);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, part and the two rule lines are recorded', () => {
  const man = { ...JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en, ...(fs.existsSync('public/assets/audio/words2/manifest.json') ? JSON.parse(fs.readFileSync('public/assets/audio/words2/manifest.json', 'utf8')).en : {}) }; // S-337: words and words2
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en;
  const missing: string[] = [];
  for (const e of all()) {
    for (const w of [e.w, ...e.options]) if (!man[w]) missing.push(w);
    for (const k of keys(e)) if (!man[k]) missing.push(k);
  }
  for (const id of ['rule.multi3.v1', 'rule.v_v.v1']) if (!ui[id]) missing.push(id);
  assert.deepEqual([...new Set(missing)], []);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
