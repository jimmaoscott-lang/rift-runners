// S-247 test (Claude's, not copied into the Studio). Run from the Studio root:
//   ORDERS_DOC=<rift-runners>/docs/W5-L2-ORDERS.md WAVES=<rift-runners>/tools/power-plan/step9w5l2/waves_traced.json \
//   node_modules/.bin/tsx tools/s247.test.mts
// CLIPS=1 also requires a clip for every order and report word and the three rule clips.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const B: any = await import('../src/data/battleOrders');
const R: any = await import('../src/data/scoutReports');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const orders = B.BATTLE_ORDER_BANKS['w5-l2'];
const reports = R.SCOUT_REPORTS['w5-l2'];
const doc = process.env.ORDERS_DOC ? fs.readFileSync(process.env.ORDERS_DOC, 'utf8') : '';
const NAME: Record<string, string> = { tiderunner: 'the quick beast', jellydrifter: 'the float beast', magmaslug: 'the slug',
  ashimp: 'the imp', barnaclebrute: 'the brute', lavadrake: 'the drake', cinderswarm: 'the mite herd' };

ok('48 orders, each with its hidden word in the text and two other words', () => {
  assert.equal(orders.length, 48);
  assert.equal(new Set(orders.map((o: any) => o.id)).size, 48);
  for (const o of orders) {
    assert.ok(new RegExp(`\\b${o.key}\\b`, 'i').test(o.text), o.id);
    assert.ok(!o.others.includes(o.key) && new Set(o.others).size === 2, o.id);
    if (doc) assert.ok(doc.includes(o.text), o.id);
  }
});
ok('six scout reports for Waves 2 to 7, the same text as the orders page', () => {
  assert.deepEqual(reports.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]);
  assert.equal(R.SCOUT_QUESTION, 'What will come first?');
  for (const r of reports) {
    const words = [r.answer, ...r.others];
    assert.equal(new Set(words).size, 3, r.id);
    for (const w of words) assert.ok(R.SCOUT_CREATURE[w], r.id + ' ' + w);
    assert.equal(R.SCOUT_CREATURE[r.answer], r.named[0], r.id);
    if (doc) assert.ok(doc.includes(r.text), r.id);
    // each name appears in the text, in the order listed
    let at = -1;
    for (const id of r.named) {
      const key = NAME[id].replace('the ', '');
      const i = r.text.toLowerCase().indexOf(key, at + 1);
      assert.ok(i > at, `${r.id}: ${id} out of order`);
      at = i;
    }
  }
});
ok('each report matches its wave: the kinds in the order they first come; the choices are in that wave', () => {
  if (!process.env.WAVES) return;
  const w = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
  for (const list of [w.waves, w.wavesEasy]) {
    for (const r of reports) {
      const groups = list[r.wave - 1].groups;
      const first: string[] = [];
      for (const g of [...groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!first.includes(g.type)) first.push(g.type);
      // Wave 2 ends with the new beast, which the report does not name ("A new beast is at the back").
      const want = r.wave === 2 ? first.filter((t) => t !== 'cinderswarm') : first;
      assert.deepEqual(r.named, want, `${r.id}: wave ${r.wave} is ${first.join(', ')}`);
      for (const word of r.others) assert.ok(first.includes(R.SCOUT_CREATURE[word]), r.id + ' ' + word);
    }
  }
});
ok('clips for every order and report word', () => {
  if (!process.env.CLIPS) return;
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const ui = fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8');
  const texts = [...orders.map((o: any) => o.text), ...reports.map((r: any) => r.text), R.SCOUT_QUESTION,
    ...orders.flatMap((o: any) => [o.key, ...o.others]), ...reports.flatMap((r: any) => [r.answer, ...r.others])];
  const need = new Set<string>();
  for (const t of texts) for (const word of t.toLowerCase().match(/[a-z']+/g) || []) if (!man[word]) need.add(word);
  assert.deepEqual([...need], []);
  for (const k of ['er', 'ir', 'ur']) assert.ok(ui.includes(`rule.${k}.v1`), k);
  for (const k of ['er', 'squ', 'nt']) assert.ok(man['snd:' + k], 'snd:' + k);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
