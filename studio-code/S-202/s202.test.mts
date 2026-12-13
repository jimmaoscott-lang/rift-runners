// S-202 check (Claude, Dec 13). Run from a Studio folder with S-201 and S-202 applied:  node_modules/.bin/tsx <this file>
// Add CLIPS=1 after the clips are recorded: every word of every new order and of the Seal must have a clip.
import * as fs from 'node:fs';
const ST = process.cwd();
const B: any = await import(ST + '/src/data/battleOrders.ts');
const S: any = await import(ST + '/src/data/riftSeal.ts');
const L: any = await import(ST + '/src/data/level1.ts');
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const words = (t: string) => (t.toLowerCase().match(/[a-z]+/g) || []) as string[];
const lv = L.LEVELS['w4-l5'];
const bank = B.BATTLE_ORDER_BANKS['w4-l5'];
// 1 the bank
ok(Array.isArray(bank) && bank.length === 48, 'bank has 48 orders');
ok(new Set(bank.map((o: any) => o.id)).size === 48, 'ids are unique');
ok(bank.slice(0, 12).every((o: any, i: number) => o.id === 'w4e' + String(i + 1).padStart(2, '0')), 'first 12 are the own cards w4e01 to w4e12');
ok(B.BOSS_OWN_ORDER_COUNT['w4-l5'] === 12, 'BOSS_OWN_ORDER_COUNT is 12');
for (const o of bank) {
  const w = words(o.text);
  ok(w.includes(o.key) && !o.others.some((x: string) => w.includes(x)) && new Set([o.key, ...o.others]).size === 3, `${o.id} key is in the text; the two other choices are not`);
}
ok(['w4a', 'w4b', 'w4c', 'w4d'].every((p) => bank.filter((o: any) => o.id.startsWith(p)).length === 9), 'nine reused orders from each earlier World 4 bank');
ok(bank.slice(12).every((o: any) => ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4'].some((id) => B.BATTLE_ORDER_BANKS[id].includes(o))), 'reused orders are the earlier orders themselves');
ok(!bank.slice(12).some((o: any) => /mist/.test(o.text.toLowerCase())), 'no reused order mentions the mist beast');
ok(!bank.some((o: any) => /crab|lurk|siren|runner|jelly|drift|stalk|barnacle|poison|wraith|leviathan|\bgun/.test(o.text.toLowerCase())), 'no order uses a creature name that does not decode, and none says gun');
// 2 picking
const rngOf = (seed: number) => { let s = seed >>> 0 || 1; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
{
  let firstOwn = 0, anyOwn = 0, repeats = 0, n = 2000;
  for (let t = 0; t < n; t++) {
    const rng = rngOf(t + 1); const shown: string[] = [];
    for (let k = 0; k < 4; k++) { const o = B.pickBattleOrder(lv, shown, rng); if (shown.includes(o.id)) repeats++; if (k === 0 && /^w4e/.test(o.id)) firstOwn++; shown.push(o.id); }
    if (shown.some((id) => /^w4e/.test(id))) anyOwn++;
  }
  ok(firstOwn === n, `first order is always an own card (${firstOwn} of ${n})`);
  ok(repeats === 0, 'no repeats in a battle of four orders');
  ok(anyOwn === n, 'every battle shows at least one boss card');
  let own = 0; const rng = rngOf(77); for (let t = 0; t < 4000; t++) { const shown = ['w4e01']; const o = B.pickBattleOrder(lv, shown, rng); if (/^w4e/.test(o.id)) own++; }
  ok(own / 4000 > 0.15 && own / 4000 < 0.35, `later orders draw from the whole bank (own share ${(own / 4000).toFixed(2)})`);
  // other levels pick as before
  const w4 = L.LEVELS['w4-l4']; const r1 = rngOf(5), r2 = rngOf(5);
  ok(B.pickBattleOrder(w4, [], r1).id === B.W4_L4_BATTLE_ORDERS[Math.min(47, Math.floor(r2() * 48))].id, 'Barnacle Wreck picks as before');
}
// 3 timing and other banks
{
  const due = (d: string) => [2, 3, 4, 5, 6, 7].filter((w) => B.battleOrderDue(lv, d, w));
  ok(JSON.stringify(due('normal')) === JSON.stringify([3, 4, 6, 7]), 'orders before Waves 3, 4, 6 and 7 (' + due('normal') + ')');
  const bl = { 'w3-l5': 48, 'w3-l6': 47, 'w4-l1': 48, 'w4-l2': 48, 'w4-l3': 48, 'w4-l4': 48 } as Record<string, number>;
  for (const [id, n] of Object.entries(bl)) ok(B.BATTLE_ORDER_BANKS[id].length === n, `${id} bank still ${n}`);
}
// 4 the Seal
{
  const seal = S.getRiftSeal(lv);
  ok(!!seal && seal.title === 'The Deep Went Still' && seal.id === 'w4-seal-deep-still', 'the boss level has its Seal');
  ok(S.getRiftSeal(L.LEVELS['w3-l6']).title === 'The Rift Froze', 'Stormspire Keep keeps its Seal');
  ok(S.getRiftSeal(L.LEVELS['w4-l4']) === null, 'Barnacle Wreck has no Seal');
  const n = (k: string) => S.sealWordCount(seal, k);
  ok(n('short') === 26 && n('normal') === 61 && n('long') === 89, `Seal words short ${n('short')}, normal ${n('normal')}, long ${n('long')}`);
  ok(seal.sentences.short.length === 4 && seal.sentences.normal.length === 7 && seal.sentences.long.length === 10, 'Seal sentence counts 4, 7, 10');
  for (const k of ['short', 'normal', 'long']) {
    ok(seal.checks[k].length >= 3, `${k}: tap checks`);
    for (const c of seal.checks[k]) {
      const s = seal.sentences[k][c.sentence]; const w = words(s);
      ok(!!s && w.includes(c.key) && !c.others.some((x: string) => w.includes(x)) && new Set([c.key, ...c.others]).size === 3, `${k} sentence ${c.sentence + 1}: key in the sentence, wrong choices not`);
      const toks = S.sealTokens(s, c.key); ok(toks.filter((t: any) => t.hidden).length === 1, `${k} sentence ${c.sentence + 1}: one hidden word`);
      ok(S.sealCheckChoices(c, rngOf(3)).length === 3, `${k} sentence ${c.sentence + 1}: three choices`);
    }
    ok(S.sealSentences(seal, k).length === seal.sentences[k].length, `${k}: sealSentences`);
  }
  const pay = (ra: boolean, r: string) => S.sealPay(lv, ra, r);
  ok(pay(true, 'full') === Math.round(6 * L.FORGE_CONFIG.speak * Math.pow(1.15, 1)) && pay(false, 'full') === Math.round(6 * L.FORGE_CONFIG.real * 1.15), `Seal pays 6 word reads (World 4): ${pay(true, 'full')} read aloud, ${pay(false, 'full')} on the tap path, ${pay(false, 'help')} help`);
  const st = (wave: number, locksReady = true) => ({ phase: 'build', wave, locksReady, bonusActive: false });
  ok(S.riftSealDue(lv, st(5), false) === false && S.riftSealDue(lv, st(6), false) === true, 'Seal due when the next wave is the last (wave 6 of 7)');
  ok(S.riftSealDue(lv, st(6, false), false) === false && S.riftSealDue(lv, st(6), true) === false, 'not due with an open lock, or once done');
  ok(S.riftSealDue(L.LEVELS['w4-l4'], st(6), false) === false, 'not due on Barnacle Wreck');
}
// 5 clips (after the clips are recorded)
if (process.env.CLIPS) {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const need = new Set<string>();
  for (const o of bank.slice(0, 12)) { words(o.text).forEach((w) => need.add(w)); need.add(o.key); o.others.forEach((w: string) => need.add(w)); }
  const seal = S.getRiftSeal(lv);
  for (const k of ['short', 'normal', 'long']) { for (const s of seal.sentences[k]) words(s).forEach((w) => need.add(w)); for (const c of seal.checks[k]) { need.add(c.key); c.others.forEach((w: string) => need.add(w)); } }
  for (const o of lv.realWords.concat(lv.runes)) { need.add(o.w); (o.options || []).forEach((w: string) => need.add(w)); }
  const miss = [...need].filter((w) => !man[w]);
  ok(miss.length === 0, 'every word has a clip; missing: ' + miss.join(' '));
}
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
