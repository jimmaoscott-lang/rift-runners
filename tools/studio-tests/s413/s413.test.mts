// S-413 test (Claude's, not copied into the Studio). Run from the Studio root:  node_modules/.bin/tsx <this file>
// Set BASE to a Studio folder without S-413 (dfa11ff) to also check that only the listed cards changed.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const at = (root: string, f: string) => import(path.join(path.resolve(root), f));
const B: any = await at('.', 'src/data/battleOrders.ts');
const F: any = (await at('.', 'src/data/battleOrderCheckFixes.ts')).BATTLE_ORDER_CHECK_FIXES;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const banks = B.BATTLE_ORDER_BANKS as Record<string, any[]>;
const all = Object.values(banks).flat();
const ws = (t: string) => t.toLowerCase().match(/[a-z]+/g)!;
ok('173 fixes, each lands on a real order in every bank that uses it', () => {
  assert.equal(Object.keys(F).length, 173);
  for (const id of Object.keys(F)) { const hit = all.filter((o) => o.id === id); assert.ok(hit.length, id);
    for (const o of hit) { assert.equal(o.key, F[id].key, id); assert.deepEqual(o.others, F[id].others, id); } } });
ok('every order: the answer is in it, no wrong choice is, three different choices, one blank', () => {
  for (const o of all) { const w = ws(o.text); assert.ok(w.includes(o.key), o.id); for (const x of o.others) assert.ok(!w.includes(x), o.id + ' ' + x);
    assert.equal(new Set([o.key, ...o.others]).size, 3, o.id); assert.equal(B.battleOrderTokens(o).filter((t: any) => t.hidden).length, 1, o.id); } });
ok('every order: the answer shows only once on the card', () => { for (const o of all) assert.equal(ws(o.text).filter((w) => w === o.key).length, 1, o.id); });
ok('"a" or "an" never rules out a choice', () => { const v = (w: string) => /^[aeiou]/.test(w) && !/^(uni|use)/.test(w);
  for (const o of all) { const w = ws(o.text), p = w[w.indexOf(o.key) - 1]; if (p === 'a' || p === 'an') for (const x of [o.key, ...o.others]) assert.equal(v(x), p === 'an', o.id + ' ' + x); } });
ok('stock lines do not hide the same word every time', () => {
  for (const re of [/^Short on cash\? Read a rune/, /is safe\. Good job/, /Do not let them win/]) { const c: Record<string, number> = {};
    const seen = new Set<string>(); for (const o of all) if (re.test(o.text) || (re.source.startsWith('is') && re.test(o.text))) { if (!seen.has(o.id)) c[o.key] = (c[o.key] || 0) + 1; seen.add(o.id); }
    assert.ok(Object.keys(c).length >= 3 && Math.max(...Object.values(c)) <= 2, re.source + JSON.stringify(c)); } });
ok('every choice has a recorded clip', () => { const have = new Set(['words', 'words2'].flatMap((f) => Object.keys(JSON.parse(fs.readFileSync(`public/assets/audio/${f}/manifest.json`, 'utf8')).en)));
  assert.deepEqual([...new Set(all.flatMap((o) => [o.key, ...o.others]))].filter((w) => !have.has(w)), []); });
if (process.env.BASE) { const O = (await at(process.env.BASE, 'src/data/battleOrders.ts')).BATTLE_ORDER_BANKS;
  ok('against the Studio before S-413: same levels, same orders in the same places, same words; only listed cards differ', () => {
    assert.deepEqual(Object.keys(banks), Object.keys(O));
    for (const lv of Object.keys(O)) O[lv].forEach((o: any, i: number) => { const m = banks[lv][i]; assert.equal(m.id, o.id); assert.equal(m.text, o.text);
      const same = m.key === o.key && String(m.others) === String(o.others); assert.equal(same, !F[o.id], o.id); }); assert.equal(all.length, Object.values(O).flat().length); }); }
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
