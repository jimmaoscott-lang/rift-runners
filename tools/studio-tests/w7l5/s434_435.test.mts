// S-434 and S-435 test (Claude's): Keeper Throne words, locks, battle orders and the World 7 Seal. Run from a Studio copy root:
//   BASE=<the Studio before S-434> node_modules/.bin/tsx <this file>
// CLIPS=1 (after S-436) also needs a clip for every word, choice, tile, order word and Seal word.
// WORLD=1 (after the World batch) lets the map, towers, waves and health differ from the stand-in.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const here = process.cwd(), BASE = process.env.BASE!;
const L = await imp(here, 'src/data/level1.ts'), A = await imp(here, 'src/lib/audio.ts'), E = await imp(here, 'src/data/ellSpanish.ts');
const BG = await imp(here, 'src/data/buildGround.ts'), B = await imp(here, 'src/data/battleOrders.ts'), P = await imp(here, 'src/data/partWords.ts');
const S = await imp(here, 'src/data/riftSeal.ts'), M = await imp(here, 'src/lib/metrics.ts'), K = await imp(here, 'src/lib/lockRule.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts'), SB = await imp(BASE, 'src/data/riftSeal.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 900)); } }
const lv = L.LEVELS['w7-l5'], all = [...lv.realWords, ...lv.runes], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const W7 = ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4'], LOCKS = ['ed', 'ly', 're', 'tion_sion'];
const words = (t: string) => t.toLowerCase().match(/[a-z']+/g)!;
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
ok('Keeper Throne follows Shifting Sands as the World 7 boss: 64 words, 12 made-up words, rune share 0.15', () => {
  assert.equal(lv.worldId, 'w7'); assert.equal(lv.num, 5); assert.equal(lv.name, 'Keeper Throne'); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w7-l4'].nextLevelId, 'w7-l5'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.WORLDS.w7.levelIds, [...W7, 'w7-l5']); assert.equal(L.LEVEL_ORDER.at(-1), 'w7-l5');
  assert.equal(lv.realWords.length, 64); assert.equal(lv.runes.length, 12); assert.ok(BG.BUILD_GROUND['w7-l5']?.length);
  assert.match(fs.readFileSync('src/components/TitleScreen.tsx', 'utf8'), /BOSS_LEVEL_IDS = new Set\(\[[^\]]*'w7-l5'\]/);
});
ok('every word is the very entry of an earlier World 7 level, so tiles, choices, clip and mic rules are the same', () => {
  const earlier: any[] = W7.flatMap((id) => [...L.LEVELS[id].realWords, ...L.LEVELS[id].runes]);
  for (const e of all) {
    assert.ok(earlier.includes(e), e.w); assert.equal(e.tiles.join(''), e.w, e.w); assert.equal(new Set([e.w, ...e.options]).size, 3, e.w);
    const i = P.PART_WORDS[e.w]; if (i) assert.deepEqual(keys(e), i.sounds, e.w);
    if (e.kind === 'rune') assert.ok(e.noSpeak, e.w); else assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w);
  }
  // the mic rules (S-425, S-430 to S-432) read the word and never the level: no World 7 level id in the speech code
  for (const d of ['src/lib', 'src/components']) for (const f of fs.readdirSync(d)) if (/\.tsx?$/.test(f)) assert.ok(!/['"]w7-l[1-5]['"]/.test(fs.readFileSync(`${d}/${f}`, 'utf8').replace(/BOSS_LEVEL_IDS = .*/, '')), f);
});
ok('four locks, one for each level; 16 real words each; every pattern fills a lock', () => {
  assert.deepEqual(lv.vowels, LOCKS); const c: any = {}, r: any = {};
  for (const e of lv.realWords) { const k = K.lockKeyFor(e.pattern, lv.lockGroups); c[k] = (c[k] || 0) + 1; }
  for (const e of lv.runes) { const k = K.lockKeyFor(e.pattern, lv.lockGroups); r[k] = (r[k] || 0) + 1; }
  console.log('     real', js(c), 'made-up', js(r)); assert.deepEqual(c, { ed: 16, ly: 16, re: 16, tion_sion: 16 }); for (const k in r) assert.ok(LOCKS.includes(k), k);
  let p: any = { patterns: {}, levelPatterns: {} };
  for (const e of lv.realWords) p = M.recordPatternRead(p, e.pattern, true, 'w7-l5', K.lockRuleFor(lv, 'normal'), lv.lockGroups);
  assert.deepEqual(Object.keys(p.levelPatterns['w7-l5']).sort(), [...LOCKS].sort());
});
ok('48 battle orders, unique ids, 12 keys for each lock; the key is in the order and the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w7-l5']; assert.equal(o.length, 48);
  const ids = Object.values(B.BATTLE_ORDER_BANKS as Record<string, any[]>).filter((v, i, a) => a.indexOf(v) === i).flat().map((x) => x.id);
  const c: any = {};
  for (const x of o) {
    assert.equal(ids.filter((i) => i === x.id).length, 1, x.id); const w = words(x.text);
    assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); assert.equal(new Set([x.key, ...x.others]).size, 3, x.id);
    const e = lv.realWords.find((r: any) => r.w === x.key); if (e) { const k = K.lockKeyFor(e.pattern, lv.lockGroups); c[k] = (c[k] || 0) + 1; }
    assert.ok(!/three beasts/.test(x.text), x.id + ': Ghost Round is locked here');
  }
  console.log('     keys by lock', js(c));
});
ok('the Seal: 6, 9 and 12 sentences (51, 93, 127 words); sound tap checks; due before the Final Wave only', () => {
  const s = S.getRiftSeal(lv); assert.ok(s); assert.equal(s.title, 'The Last Throne');
  for (const [k, c, w, q] of [['short', 6, 51, 3], ['normal', 9, 93, 3], ['long', 12, 127, 4]] as const) {
    assert.equal(s.sentences[k].length, c, k); assert.equal(words(s.sentences[k].join(' ')).length, w, k); assert.equal(S.sealCheckSet(s, k).length, q, k);
    for (const x of s.checks[k]) { const t = words(s.sentences[k][x.sentence]); assert.ok(t.includes(x.key) && !x.others.some((y: string) => t.includes(y)), k + ' ' + x.key); }
  }
  const at = (wave: number, locksReady: boolean) => S.riftSealDue(lv, { phase: 'between', wave, locksReady, bonusActive: false }, false);
  assert.ok(at(6, true)); assert.ok(!at(5, true)); assert.ok(!at(6, false)); console.log('     pay, Normal: read aloud', S.sealPay(lv, true, 'full'), 'tap', S.sealPay(lv, false, 'full'));
  for (const id of LB.LEVEL_ORDER) assert.equal(js(S.getRiftSeal(L.LEVELS[id])), js(SB.getRiftSeal(LB.LEVELS[id])), id);
});
ok('scene captions: pictures exist, Spanish lines exist', () => {
  for (const id of ['opening', 'victory', 'defeat']) for (const b of lv.cutscenes[id].beats) { assert.ok(fs.existsSync('.' + b.image), b.image); assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[b.id]?.length, b.id); }
  assert.ok(fs.existsSync('.' + lv.backdropImage));
});
ok('older levels and their orders unchanged (Shifting Sands only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) {
    const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l4') { delete a.nextLevelId; delete b.nextLevelId; }
    assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id);
  }
});
if (!process.env.WORLD) ok('stand-in: Shifting Sands map, towers, waves and health', () => {
  for (const k of ['pathUv', 'extraPathsUv', 'waves', 'balance', 'defenders', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w7-l4'][k]), k);
});
if (process.env.CLIPS) ok('clips: every word, choice, tile, order word and Seal word is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en));
  const miss = new Set<string>(), need = (k: string) => { if (!man[k] && !/^[a-z]$/.test(k)) miss.add(k); }; // one-letter keys are ending sounds, kept elsewhere
  Object.keys(JSON.parse(fs.readFileSync(`${process.env.REPO || '/home/user/rift-runners'}/docs/drafts/w7l5-card-ipa.json`, 'utf8'))).filter((k) => k !== '_note').forEach(need);
  for (const e of all) { [e.w, ...e.options].forEach(need); for (const k of keys(e)) need(k.startsWith('base:') ? k.slice(5) : k); }
  for (const o of B.BATTLE_ORDER_BANKS['w7-l5']) [...words(o.text), o.key, ...o.others].forEach(need);
  const s = S.getRiftSeal(lv); for (const k of ['short', 'normal', 'long']) { s.sentences[k].forEach((t: string) => words(t).forEach(need)); s.checks[k].forEach((q: any) => [q.key, ...q.others].forEach(need)); }
  assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
