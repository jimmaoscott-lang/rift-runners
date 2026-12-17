// S-270 and S-271 test (Claude's, not copied into the Studio). Run from the Studio root:
//   ORDERS_DOC=<rift-runners>/docs/W5-L4-ORDERS.md DIR=<rift-runners>/tools/power-plan/step9w5l4 \
//   node_modules/.bin/tsx tools/s271.test.mts
// CLIPS=1 also requires a clip for every order and report word and the three rule clips.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const B: any = await import('../src/data/battleOrders');
const R: any = await import('../src/data/scoutReports');
const C: any = await import('../src/lib/scoutReport');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l4'];
const orders = B.BATTLE_ORDER_BANKS['w5-l4'];
const reports = R.SCOUT_REPORTS['w5-l4'];
const DIR = process.env.DIR!;
const doc = fs.readFileSync(process.env.ORDERS_DOC!, 'utf8');
const map = JSON.parse(fs.readFileSync(DIR + '/map_traced.json', 'utf8'));
const w = JSON.parse(fs.readFileSync(DIR + '/waves_traced.json', 'utf8'));
const strip = (ws: any[]) => ws.map((x) => ({ hp: x.hp, groups: x.groups.map((g: any) => ({ type: g.type, count: g.count, gap: g.gap, delay: g.delay || 0, path: g.path })) }));

ok('the level fights on the traced map with the tested waves, health, towers and start crystals', () => {
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'bridgePolys', 'waterPolys']) assert.deepEqual(lv[k], map[k], k);
  assert.equal(lv.noBuildPolys.length, map.noBuildPolys.length);
  assert.ok(fs.existsSync('.' + lv.backdropImage), 'painting');
  assert.deepEqual(strip(lv.waves), strip(w.waves));
  assert.deepEqual(strip(lv.wavesByDifficulty.easy), strip(w.wavesEasy));
  assert.deepEqual(lv.balance, w.balance); assert.equal(lv.startCrystals, w.start); assert.equal(lv.minWaves, 7);
  assert.ok(lv.defenders.includes('shocktrap')); assert.equal(lv.separateRoads, true);
  assert.deepEqual(lv.lockedSpecs, { cryo: 'a', rocket: 'a', prism: 'a' });
});
ok('48 orders, each with its hidden word in the text and two other words', () => {
  assert.equal(orders.length, 48);
  assert.equal(new Set(orders.map((o: any) => o.id)).size, 48);
  for (const o of orders) {
    assert.ok(new RegExp(`\\b${o.key}\\b`, 'i').test(o.text), o.id);
    assert.ok(!o.others.includes(o.key) && new Set(o.others).size === 2, o.id);
    assert.ok(doc.includes(o.text), o.id);
  }
});
const NAME: Record<string, string> = { rockcharger: 'rock beast', emberhound: 'hound pack', lavadrake: 'drake', cinderswarm: 'mite herd', obsidianknight: 'knight', smokephantom: 'shade' };
ok('six scout reports for Waves 2 to 7, the same text as the orders page; the card shows before Waves 3, 5 and 7', () => {
  assert.deepEqual(reports.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]);
  for (const r of reports) {
    const words = [r.answer, ...r.others];
    assert.equal(new Set(words).size, 3, r.id);
    for (const x of words) assert.ok(R.SCOUT_CREATURE[x], r.id + ' ' + x);
    assert.equal(R.SCOUT_CREATURE[r.answer], r.named[0], r.id);
    assert.ok(doc.includes(r.text), r.id);
    let at = -1;
    for (const id of r.named) { const i = r.text.toLowerCase().indexOf(NAME[id], at + 1); assert.ok(i > at, `${r.id}: ${id}`); at = i; }
  }
  for (const d of ['easy', 'normal', 'hard', 'expert']) assert.deepEqual([2, 3, 4, 5, 6, 7].filter((k) => C.scoutReportFor(lv, d, k)), [3, 5, 7], d);
});
ok('each report matches its wave: the kinds in the order they first come', () => {
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    for (const r of reports) {
      const first: string[] = [];
      for (const g of [...list[r.wave - 1].groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!first.includes(g.type)) first.push(g.type);
      // Wave 2 ends with the new hound, which the report does not name.
      assert.deepEqual(r.named, r.wave === 2 ? first.filter((t) => t !== 'emberhound') : first, `${r.id}: ${first.join(', ')}`);
    }
  }
});
ok('clips for every order and report word and the three rule lines', () => {
  if (!process.env.CLIPS) return;
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const ui = fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8');
  const texts = [...orders.map((o: any) => o.text), ...reports.map((r: any) => r.text), R.SCOUT_QUESTION,
    ...orders.flatMap((o: any) => [o.key, ...o.others]), ...reports.flatMap((r: any) => [r.answer, ...r.others])];
  const need = new Set<string>();
  for (const t of texts) for (const word of t.toLowerCase().match(/[a-z']+/g) || []) if (!man[word]) need.add(word);
  assert.deepEqual([...need], []);
  for (const k of ['air', 'are', 'ear', 'eer']) assert.ok(ui.includes(`rule.${k}.v1`), k);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
