// S-313 test (Claude's): Cloud Deck words. Run from a Studio copy root:
//   BASE=<Studio before S-313 (S-312 in)> WORDS_TS=<studio-code/S-313/w6l3-words.ts> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-314 and S-315) also needs a clip for every word, choice, rune, syl: part and rule line.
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
const lv = L.LEVELS['w6-l3'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));

ok('Cloud Deck follows Hangar Nine in World 6', () => {
  assert.equal(lv.worldId, 'w6'); assert.equal(lv.num, 3); assert.equal(lv.name, 'Cloud Deck');
  assert.deepEqual(lv.vowels, ['cle', 'vcccv']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w6-l2'].nextLevelId, 'w6-l3'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-3), ['w6-l1', 'w6-l2', 'w6-l3']); assert.deepEqual(L.WORLDS.w6.levelIds, ['w6-l1', 'w6-l2', 'w6-l3']);
  const c: Record<string, number> = {};
  for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1;
  assert.deepEqual(c, { cle: 36, vcccv: 28 }); assert.equal(lv.runes.length, 12);
  assert.ok(BG.BUILD_GROUND['w6-l3']?.length, 'tower ground');
  for (const k of ['cle', 'vcccv']) assert.ok(L.getPatternRule(k)?.ruleAudioId, k);
});
ok('every word: tiles spell it, split before tile 1, two different choices not in the pool; runes tap only', () => {
  const pool = new Set(all().map((e: any) => e.w));
  for (const e of all()) {
    assert.equal(e.tiles.length, 2, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.targetTileIdx, 1, e.w);
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) { assert.notEqual(o, e.w); assert.ok(!pool.has(o), `${e.w}: ${o}`); }
    if (e.kind === 'rune') { assert.equal(e.noSpeak, true, e.w); assert.equal(e.azureRef, e.w); }
    else { assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); assert.equal(e.noSpeak, undefined, e.w); }
  }
  assert.ok(!get('rumble') && get('humble'), 'humble in place of rumble');
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 76);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('tile sounds: syl: parts for every word and rune (can | dle, ta | ble, a | ble, hun | dred, emp | ty)', () => {
  assert.deepEqual(keys(get('candle')), ['syl:can', 'syl:dle']);
  assert.deepEqual(keys(get('table')), ['syl:ta', 'syl:ble']);
  assert.deepEqual(keys(get('able')), ['syl:a', 'syl:ble']);
  assert.deepEqual(keys(get('eagle')), ['syl:ea', 'syl:gle']);
  assert.deepEqual(keys(get('hundred')), ['syl:hun', 'syl:dred']);
  assert.deepEqual(keys(get('empty')), ['syl:emp', 'syl:ty']);
  assert.deepEqual(keys(get('fladle')), ['syl:fla', 'syl:dle']);
  assert.deepEqual(keys(get('temfrop')), ['syl:tem', 'syl:frop']);
});
ok('swap sets kept; each pattern\'s choices follow the plan', () => {
  assert.deepEqual(get('children').options, ['shildren', 'chaldren']); assert.deepEqual(get('sandwich').options, ['sandwish', 'sindwich']);
  assert.deepEqual(get('battle').options, ['vattle', 'buttle']); assert.deepEqual(get('bottle').options, ['vottle', 'bettle']);
  assert.deepEqual(get('little').options, ['litle', 'lipple']); assert.deepEqual(get('table').options, ['tabble', 'tagle']);
  assert.deepEqual(get('candle').options, ['caindle', 'canble']); assert.deepEqual(get('hundred').options, ['hondred', 'hunbred']);
});
ok('older levels unchanged (Hangar Nine only gains its next level)', () => {
  if (!LB) return;
  const strip = (x: any) => { const c = { ...x }; delete c.nextLevelId; return JSON.stringify(c, (k, v) => (typeof v === 'function' ? String(v) : v)); };
  for (const id of LB.LEVEL_ORDER) assert.equal(strip(L.LEVELS[id]), strip(LB.LEVELS[id]), id);
  for (const id of LB.LEVEL_ORDER) if (id !== 'w6-l2') assert.equal(L.LEVELS[id].nextLevelId, LB.LEVELS[id].nextLevelId, id);
});
ok('Spanish: 64 meanings, three caption lines; no card or caption says "deck"', () => {
  for (const id of ['w6-l03-open-v1-1', 'w6-l03-vic-v1-1', 'w6-l03-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
  assert.equal(lv.realWords.filter((e: any) => E.WORD_GLOSSES[e.w]).length, 64);
  for (const k of ['opening', 'victory', 'defeat']) for (const b of lv.cutscenes[k].beats) for (const c of b.captions) assert.ok(!/deck/i.test(c), c);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, part and the two rule lines are recorded', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en;
  const missing: string[] = [];
  for (const e of all()) {
    for (const w of [e.w, ...e.options]) if (!man[w]) missing.push(w);
    for (const k of keys(e)) if (!man[k]) missing.push(k);
  }
  for (const id of ['rule.cle.v1', 'rule.vcccv.v1']) if (!ui[id]) missing.push(id);
  assert.deepEqual([...new Set(missing)], []);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
