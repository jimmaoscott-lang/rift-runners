// S-382 test (Claude's): Rune Hall words and orders. Run from a Studio copy root:
//   BASE=<Studio 0c465c4> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-383 to S-385) also needs a clip for every word, choice, rune, base, ending, order word and rule line.
// WORLD=1 (after the World batch) lets the map, towers, waves and health differ from the stand-in.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const here = process.cwd(), BASE = process.env.BASE!;
const L = await imp(here, 'src/data/level1.ts'), A = await imp(here, 'src/lib/audio.ts'), E = await imp(here, 'src/data/ellSpanish.ts');
const BG = await imp(here, 'src/data/buildGround.ts'), B = await imp(here, 'src/data/battleOrders.ts'), W = await imp(here, 'src/data/endingWords.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w7-l2'], all = [...lv.realWords, ...lv.runes], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
ok('Rune Hall follows Vault Gate, four locks, 64 words and 12 made-up words', () => {
  assert.equal(lv.worldId, 'w7'); assert.equal(lv.num, 2); assert.deepEqual(lv.vowels, ['er_est', 'ly', 'ful_less', 'ness_ment']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w7-l1'].nextLevelId, 'w7-l2'); assert.equal(lv.nextLevelId, undefined); assert.equal(lv.lockGroups, undefined);
  assert.deepEqual(L.WORLDS.w7.levelIds, ['w7-l1', 'w7-l2']); assert.equal(L.LEVEL_ORDER.at(-1), 'w7-l2');
  assert.ok(BG.BUILD_GROUND['w7-l2']?.length); const c: any = {}; for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1;
  assert.deepEqual(c, { er_est: 16, ly: 16, ful_less: 16, ness_ment: 16 }); assert.equal(lv.runes.length, 12);
});
ok('every word: base and ending tiles spell it, the ending row matches, two different choices, a Spanish and an English meaning', () => {
  for (const e of all) {
    const i = W.ENDING_WORDS[e.w]; assert.ok(i, e.w); assert.equal(e.tiles.length, 2, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.targetTileIdx, 1);
    assert.deepEqual(keys(e), [`base:${i.base}`, W.endingSoundKey(i.end)], e.w);
    assert.equal(i.rule, e.tiles[0] === i.base ? undefined : /y$/.test(i.base) ? 'y_to_i' : e.tiles[0].length > i.base.length ? 'dbl_er' : 'drop_e_er', e.w);
    assert.ok(e.options.includes(i.base), e.w);
    assert.equal(new Set([e.w, ...e.options]).size, 3, e.w);
    if (e.kind === 'rune') assert.ok(e.noSpeak && e.azureRef === e.w, e.w);
    else { assert.ok(i.basePattern, e.w); assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); }
  }
  assert.equal(all.length + 76, Object.keys(W.ENDING_WORDS).length);
  for (const id of ['w7-l02-open-v1-1', 'w7-l02-vic-v1-1', 'w7-l02-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
});
ok('48 battle orders: the key is in the order, the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w7-l2']; assert.equal(o.length, 48); assert.equal(new Set(o.map((x: any) => x.id)).size, 48);
  for (const x of o) { const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); }
  // Arc Spear (four beasts in a line) is locked until World 8, so no order may promise it.
  assert.ok(!o.some((x: any) => /through|four beasts/.test(x.text)));
});
ok('older levels and their orders unchanged (Vault Gate only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) {
    const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l1') { delete a.nextLevelId; delete b.nextLevelId; }
    assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id);
  }
});
if (!process.env.WORLD) ok('stand-in: Vault Gate map, towers, waves and health', () => {
  for (const k of ['pathUv', 'waves', 'balance', 'defenders', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w7-l1'][k]), k);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, base, ending, order word and rule line is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en));
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>();
  const need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) { [e.w, ...e.options, W.ENDING_WORDS[e.w].base].forEach(need); const k = keys(e)[1]; need(k.includes(':') ? k : 'snd:' + k); }
  for (const o of B.BATTLE_ORDER_BANKS['w7-l2']) [...o.text.toLowerCase().match(/[a-z']+/g), o.key, ...o.others].forEach(need);
  for (const r of ['er_est', 'ly', 'ful_less', 'ness_ment', 'dbl_er', 'drop_e_er', 'y_to_i']) if (!ui[`rule.${r}.v1`]) miss.add(`rule.${r}.v1`);
  assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
