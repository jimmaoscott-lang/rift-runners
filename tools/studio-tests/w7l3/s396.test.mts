// S-396 test (Claude's): Gilded Crypt words and orders. Run from a Studio copy root:
//   BASE=<Studio ea4c66b> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-397 and S-398) also needs a clip for every word, choice, rune, base, ending, order word and rule line.
// WORLD=1 (after the World batch) lets the map, towers, waves and health differ from the stand-in.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const here = process.cwd(), BASE = process.env.BASE!;
const L = await imp(here, 'src/data/level1.ts'), A = await imp(here, 'src/lib/audio.ts'), E = await imp(here, 'src/data/ellSpanish.ts');
const BG = await imp(here, 'src/data/buildGround.ts'), B = await imp(here, 'src/data/battleOrders.ts'), W = await imp(here, 'src/data/prefixWords.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w7-l3'], all = [...lv.realWords, ...lv.runes], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
ok('Gilded Crypt follows Rune Hall, four locks, 64 words and 12 made-up words', () => {
  assert.equal(lv.worldId, 'w7'); assert.equal(lv.num, 3); assert.equal(lv.name, 'Gilded Crypt'); assert.deepEqual(lv.vowels, ['un', 're', 'pre', 'dis_mis']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w7-l2'].nextLevelId, 'w7-l3'); assert.equal(lv.nextLevelId, undefined); assert.equal(lv.lockGroups, undefined);
  assert.deepEqual(L.WORLDS.w7.levelIds, ['w7-l1', 'w7-l2', 'w7-l3']); assert.equal(L.LEVEL_ORDER.at(-1), 'w7-l3');
  assert.ok(BG.BUILD_GROUND['w7-l3']?.length); const c: any = {}; for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1;
  assert.deepEqual(c, { un: 16, re: 16, pre: 16, dis_mis: 16 }); assert.equal(lv.runes.length, 12);
});
ok('every word: the tiles spell it and match the prefix row, different choices, a Spanish and an English meaning', () => {
  for (const e of all) {
    const i = W.PREFIX_WORDS[e.w]; assert.ok(i, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.targetTileIdx, 1); assert.equal(e.tiles[0], i.prefix);
    assert.equal(e.pattern, ['dis', 'mis'].includes(i.prefix) ? 'dis_mis' : i.prefix, e.w);
    assert.deepEqual(keys(e), i.parts || [`syl:${i.prefix}`, `base:${i.base}`], e.w); assert.equal(e.tiles.length, i.parts?.length ?? 2, e.w);
    assert.equal(new Set([e.w, ...e.options]).size, 3, e.w); assert.ok(e.options[1].startsWith(i.prefix), e.w);
    if (e.kind === 'rune') assert.ok(e.noSpeak && e.azureRef === e.w, e.w);
    else assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w);
  }
  assert.equal(all.length, Object.keys(W.PREFIX_WORDS).length);
  for (const id of ['w7-l03-open-v1-1', 'w7-l03-vic-v1-1', 'w7-l03-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
});
ok('48 battle orders: the key is in the order, the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w7-l3']; assert.equal(o.length, 48); assert.equal(new Set(o.map((x: any) => x.id)).size, 48);
  for (const x of o) { const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); }
  // Gamma Burst (a glow on each beast near the hit) is locked until World 8, so no order may promise it.
  assert.ok(!o.some((x: any) => /burst|near the hit/.test(x.text)));
});
ok('older levels and their orders unchanged (Rune Hall only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) {
    const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l2') { delete a.nextLevelId; delete b.nextLevelId; }
    assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id);
  }
});
if (!process.env.WORLD) ok('stand-in: Rune Hall map, towers, waves and health', () => {
  for (const k of ['pathUv', 'waves', 'balance', 'defenders', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w7-l2'][k]), k);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, base, ending, order word and rule line is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en));
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>();
  const need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) { [e.w, ...e.options, W.PREFIX_WORDS[e.w].base].forEach(need); for (const k of keys(e)) need(k.startsWith('base:') ? k.slice(5) : k.includes(':') ? k : 'snd:' + k); }
  for (const o of B.BATTLE_ORDER_BANKS['w7-l3']) [...o.text.toLowerCase().match(/[a-z']+/g), o.key, ...o.others].forEach(need);
  for (const r of ['prefix', 'un', 're', 'pre', 'dis_mis']) if (!ui[`rule.${r}.v1`]) miss.add(`rule.${r}.v1`);
  assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
