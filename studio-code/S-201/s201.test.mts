// S-201 check (Claude, Dec 13). Run from a Studio folder with S-201 applied:  node_modules/.bin/tsx <this file>
// Env WORDS_JSON = the list tool's output (tools/studio-tests/w4l5_list.py writes /home/claude/tests/studio_words_w4l5.json).
// 1 Level data.  2 Words equal the list.  3 lockKeyFor.  4 Forge focus counts head words toward ea.
// 5 Progress record: head reads fill the ea lock.  6 Lab: head words close the ea lock.  7 Earlier levels unchanged.
import * as fs from 'node:fs';
const ST = process.cwd();
const L: any = await import(ST + '/src/data/level1.ts');
const R: any = await import(ST + '/src/lib/lockRule.ts');
const SP: any = await import(ST + '/src/game/sprites.ts');
const BG: any = await import(ST + '/src/data/buildGround.ts');
const ES: any = await import(ST + '/src/data/ellSpanish.ts');
const SIM: any = await import(ST + '/src/balance/sim.ts');
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const same = (a: any, b: any) => JSON.stringify(a) === JSON.stringify(b);
const lv = L.LEVELS['w4-l5'];
// 1
ok(!!lv && lv.id === 'w4-l5' && lv.num === 5 && lv.name === 'The Leviathan Deep', 'level exists');
ok(same(lv.vowels, ['ea', 'ow', 'oo']), 'locks ea ow oo');
ok(lv.realWords.length === 69 && lv.runes.length === 23 && lv.runeRate === 0.3, '69 words, 23 runes, rune rate 0.30');
ok(lv.realWords.length >= 49 && lv.runes.length >= 21, 'enough for 49 reads at 0.30');
ok(L.LEVELS['w4-l4'].nextLevelId === 'w4-l5' && lv.nextLevelId === undefined, 'Barnacle Wreck leads to the boss level');
ok(L.LEVEL_ORDER[L.LEVEL_ORDER.length - 1] === 'w4-l5' && L.LEVEL_ORDER.length === 21, 'level order ends with w4-l5 (21 levels)');
ok(same(L.WORLDS.w4.levelIds, ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4', 'w4-l5']), 'World 4 lists five levels');
ok(SP.MAP_URLS['w4-l5'] === SP.MAP_URLS['w4-l4'] && !!SP.MAP_URLS['w4-l5'], 'stand-in map picture');
ok(BG.BUILD_GROUND['w4-l5'] === BG.BUILD_GROUND['w4-l4'], 'stand-in tower ground');
const b4 = L.LEVELS['w4-l4'];
ok(same(lv.waves, b4.waves) && same(lv.balance, b4.balance) && lv.startCrystals === b4.startCrystals && same(lv.pathUv, b4.pathUv) && lv.minWaves === b4.minWaves,
  'stand-in battle equals Barnacle Wreck (map, waves, health, start crystals)');
// 2
const wj = process.env.WORDS_JSON || '/home/claude/tests/studio_words_w4l5.json';
if (fs.existsSync(wj)) {
  const d = JSON.parse(fs.readFileSync(wj, 'utf8')).levels['w4-l5'];
  const key = (e: any) => { const o: any = {}; for (const k of Object.keys(e).sort()) o[k] = e[k]; return JSON.stringify(o); };
  const strip = (e: any) => { const { review, ...rest } = e; return rest; };
  ok(same(lv.realWords.map(key), d.realWords.map(strip).map(key)), 'real words equal the list tool word for word');
  ok(same(lv.runes.map(key), d.runes.map(strip).map(key)), 'runes equal the list tool word for word');
} else console.log('(skipped: no WORDS_JSON)');
const hw = lv.realWords.filter((w: any) => w.pattern === 'ea_short').map((w: any) => w.w);
ok(same(hw, ['head', 'breath', 'dread', 'threat', 'spread', 'wealth']), 'six head words ' + hw);
const cnt = (p: string, f?: (w: any) => boolean) => lv.realWords.filter((w: any) => w.pattern === p && (!f || f(w))).length;
ok(cnt('ea') + cnt('ea_short') === 13 && cnt('ea') === 7, 'ea lock words 13 (7 long, 6 short)');
ok(cnt('ow') === 12 && cnt('ow', (w) => w.vowelSound === 'ow_cow') === 6 && cnt('ow', (w) => w.vowelSound === 'o_e') === 6, 'ow lock words 12 (6 snow, 6 cow)');
ok(cnt('oo') === 15 && cnt('oo', (w) => w.vowelSound === 'oo_book') === 7 && cnt('oo', (w) => w.vowelSound === 'u_e_oo') === 8, 'oo lock words 15 (8 moon, 7 book)');
ok(same(lv.runes.map((r: any) => r.pattern).sort(), ['ai','ai','ai','aw','ee','ee','ee','ee','igh','igh','oa','oa','oa','oa','oi','oi','oi','oo','oo','oo','oo','oo','ou'].sort()), 'rune patterns: oo 5, ee 4, ai 3, oa 4, oi 3, igh 2, ou 1, aw 1');
ok(lv.runes.every((r: any) => r.pattern !== 'ea' && r.pattern !== 'ow' && r.pattern !== 'ea_short'), 'no ea or ow runes');
ok(lv.runes.filter((r: any) => r.pattern === 'oo').every((r: any) => r.vowelSound === 'u_e_oo'), 'oo runes use the moon sound');
ok(lv.realWords.every((w: any) => ES.WORD_GLOSSES[w.w]), 'every real word has a Spanish gloss');
ok(['open', 'vic', 'def'].every((k) => !!ES.SPANISH_CUTSCENE_CAPTIONS[`w4-l05-${k}-v1-1`]), 'Spanish captions for the three cutscene lines');
// 3
ok(R.lockKeyFor('ea_short') === 'ea', 'ea_short counts toward ea');
for (const p of Object.keys(L.PATTERN_RULES).filter((k) => k !== 'ea_short')) ok(R.lockKeyFor(p) === p, `${p} counts toward itself`);
// 4
const f = (w: any) => w.pattern || (w.w.match(/[aeiou]/)?.[0] ?? 'ea');
const pool = [...lv.realWords, ...lv.runes];
{
  const c = R.focusCandidates(pool, ['ea'], {}, 3, 'normal', f, () => 0);
  ok(c.length === 13 && hw.every((w: string) => c.some((x: any) => x.w === w)) && c.every((x: any) => R.lockKeyFor(f(x)) === 'ea'), 'focus on the ea lock returns 13 words including the six head words');
  const c2 = R.focusCandidates(pool, ['ow'], {}, 3, 'normal', f, () => 0);
  ok(c2.length === 12 && c2.every((x: any) => x.pattern === 'ow'), 'focus on ow returns the 12 ow words');
  const c3 = R.focusCandidates(pool, ['ea', 'ow', 'oo'], {}, 3, 'hard', f, () => 0);
  ok(c3.length === pool.length, 'Hard with no lock closed yet picks from every word, as before');
}
// 5: progress record (a stub for localStorage)
{
  const store: Record<string, string> = {};
  (globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = v; }, removeItem: (k: string) => { delete store[k]; } };
  const M: any = await import(ST + '/src/lib/metrics.ts');
  let p = M.loadProgress();
  const rule = lv.mastery;
  for (let i = 0; i < rule.window; i++) p = M.recordPatternRead(p, 'ea_short', true, 'w4-l5', rule);
  const locks = M.getPatternLocks(p, lv.vowels, rule.window, rule.need, 'w4-l5');
  ok(locks.find((l: any) => l.vowel === 'ea').done && !locks.find((l: any) => l.vowel === 'ow').done, `${rule.window} clean head reads close the ea lock only`);
  ok(!p.patterns.ea_short && p.patterns.ea?.reads.length === rule.window, 'the record keeps them under ea');
  let q = M.loadProgress(); q = M.recordPatternRead(q, 'ow', true, 'w4-l5', rule);
  ok(q.patterns.ow.reads.length === 1, 'other patterns record as before');
}
// 6: the Lab closes the ea lock from head words alone
{
  const keep = { rw: lv.realWords, rn: lv.runes };
  lv.realWords = keep.rw.filter((w: any) => w.pattern === 'ea_short');
  lv.runes = [];
  const run = (seed: number) => SIM.simulateBattle({ levelId: 'w4-l5', difficulty: 'normal', towerPlan: [], readingAccuracy: 1, dt: 0.05, seed, readMode: 'speak',
    playBonusSurge: false, maxWaves: 2, strictBuildOrder: false, validatePlacement: false, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true });
  let closed = 0;
  try { for (const s of [1, 2, 3]) { const r = run(s); if (r.locksSealed.includes('ea')) closed++; } } finally { lv.realWords = keep.rw; lv.runes = keep.rn; }
  ok(closed === 3, `Lab: head words alone close the ea lock (${closed} of 3 runs)`);
}
// 7: earlier levels' word data unchanged
{
  const exp: Record<string, [number, number]> = { 'w4-l1': [60, 20], 'w4-l2': [59, 22], 'w4-l3': [59, 23], 'w4-l4': [60, 24] };
  for (const [id, [a, b]] of Object.entries(exp)) ok(L.LEVELS[id].realWords.length === a && L.LEVELS[id].runes.length === b, `${id} word counts unchanged`);
}
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
