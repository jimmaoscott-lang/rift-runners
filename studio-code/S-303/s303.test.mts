// S-303 test (Claude's): Hangar Nine words. Run from a Studio copy root:
//   BASE=<Studio before S-303 (S-302 in)> WORDS_TS=<studio-code/S-303/w6l2-words.ts> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-304 and S-305) also needs a clip for every word, choice, rune, syl: part, rule line and the dare.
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
const lv = L.LEVELS['w6-l2'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));

ok('Hangar Nine follows Skyport Docks in World 6', () => {
  assert.equal(lv.worldId, 'w6'); assert.equal(lv.num, 2); assert.equal(lv.name, 'Hangar Nine');
  assert.deepEqual(lv.vowels, ['open', 'flex', 'y_i', 'y_e']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w6-l1'].nextLevelId, 'w6-l2'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w6-l1', 'w6-l2']); assert.deepEqual(L.WORLDS.w6.levelIds, ['w6-l1', 'w6-l2']);
  const c: Record<string, number> = {};
  for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1;
  assert.deepEqual(c, { open: 28, flex: 16, y_i: 8, y_e: 12 }); assert.equal(lv.runes.length, 12);
  assert.ok(BG.BUILD_GROUND['w6-l2']?.length, 'tower ground');
});
ok('every word: tiles spell it, split or target before tile 1, two different choices not in the pool; runes tap only', () => {
  const pool = new Set(all().map((e: any) => e.w));
  for (const e of all()) {
    assert.equal(e.tiles.length, 2, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.targetTileIdx, 1, e.w);
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) { assert.notEqual(o, e.w); assert.ok(!pool.has(o), `${e.w}: ${o}`); }
    if (e.kind === 'rune') { assert.equal(e.noSpeak, true, e.w); assert.equal(e.azureRef, e.w); }
    else { assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); assert.equal(e.noSpeak, undefined, e.w); }
  }
  assert.equal(get('heavy').vowelSound, 'ea_short');
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 76);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('tile sounds: syl: parts for two-part words and open runes, long i for the y in fly and gly', () => {
  assert.deepEqual(keys(get('robot')), ['syl:ro', 'syl:bot']);
  assert.deepEqual(keys(get('open')), ['syl:o', 'syl:pen']);
  assert.deepEqual(keys(get('cabin')), ['syl:cab', 'syl:in']);
  assert.deepEqual(keys(get('happy')), ['syl:hap', 'syl:py']);
  assert.deepEqual(keys(get('tiny')), ['syl:ti', 'syl:ny']);
  assert.deepEqual(keys(get('fly')), ['fl', 'i_e']);
  assert.deepEqual(keys(get('why')), ['wh', 'i_e']);
  assert.deepEqual(keys(get('prufeg')), ['syl:pru', 'syl:feg']);
  assert.deepEqual(keys(get('gly')), ['gl', 'i_e']);
});
ok('swap sets kept; each pattern\'s choices follow the plan (short first part, long first part, y swapped)', () => {
  assert.deepEqual(get('basic').options, ['vasic', 'bisic']); assert.deepEqual(get('broken').options, ['vroken', 'briken']);
  assert.deepEqual(get('visit').options, ['bisit', 'vasit']); assert.deepEqual(get('finish').options, ['finich', 'fanish']);
  assert.deepEqual(get('robot').options, ['robbot', 'romot']); assert.deepEqual(get('cabin').options, ['caibin', 'camin']);
  assert.deepEqual(get('fly').options, ['flee', 'fry']); assert.deepEqual(get('happy').options, ['happigh', 'haffy']);
});
ok('older levels unchanged (Skyport Docks only gains its next level)', () => {
  if (!LB) return;
  const strip = (x: any) => { const c = { ...x }; delete c.nextLevelId; return JSON.stringify(c, (k, v) => (typeof v === 'function' ? String(v) : v)); };
  for (const id of LB.LEVEL_ORDER) assert.equal(strip(L.LEVELS[id]), strip(LB.LEVELS[id]), id);
  for (const id of LB.LEVEL_ORDER) if (id !== 'w6-l1') assert.equal(L.LEVELS[id].nextLevelId, LB.LEVELS[id].nextLevelId, id);
});
ok('Spanish: 64 meanings, three caption lines', () => {
  for (const id of ['w6-l02-open-v1-1', 'w6-l02-vic-v1-1', 'w6-l02-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
  assert.equal(lv.realWords.filter((e: any) => E.WORD_GLOSSES[e.w]).length, 64);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, part, the four rule lines and the dare are recorded', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en;
  const missing: string[] = [];
  for (const e of all()) {
    for (const w of [e.w, ...e.options]) if (!man[w]) missing.push(w);
    for (const k of keys(e)) if (k.startsWith('syl:') ? !man[k] : !man['snd:' + k]) missing.push(k);
  }
  for (const id of ['rule.open.v1', 'rule.flex.v1', 'rule.y_i.v1', 'rule.y_e.v1', 'scout.dare.v1']) if (!ui[id]) missing.push(id);
  assert.deepEqual([...new Set(missing)], []);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
