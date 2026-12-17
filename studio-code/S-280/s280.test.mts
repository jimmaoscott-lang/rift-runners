// S-279 and S-280 test (Claude's, not copied into the Studio). Run from the Studio root:
//   DIR=<rift-runners>/tools/power-plan/step9w5l5 ORDERS_DOC=<rift-runners>/docs/W5-L5-ORDERS-AND-SEAL.md \
//   node_modules/.bin/tsx tools/s280.test.mts
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const R: any = await import('../src/data/scoutReports');
const C: any = await import('../src/lib/scoutReport');
const G: any = await import('../src/data/buildGround');
const I: any = await import('../src/data/intel');
const E: any = await import('../src/data/ellSpanish');
const T: any = await import('../src/balance/testPlans');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l5'];
const DIR = process.env.DIR!;
const doc = fs.readFileSync(process.env.ORDERS_DOC!, 'utf8');
const map = JSON.parse(fs.readFileSync(DIR + '/map_traced.json', 'utf8'));
const w = JSON.parse(fs.readFileSync(DIR + '/waves_traced.json', 'utf8'));
const strip = (ws: any[]) => ws.map((x) => ({ hp: x.hp, groups: x.groups.map((g: any) => ({ type: g.type, count: g.count, gap: g.gap, delay: g.delay || 0, finalOnly: Boolean(g.finalOnly) })) }));

ok('the level fights on the traced map with the tested waves, health, towers and start crystals', () => {
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'bridgePolys', 'waterPolys']) assert.deepEqual(lv[k], map[k], k);
  assert.deepEqual(lv.noBuildPolys, map.noBuildPolys);
  assert.ok(fs.existsSync('.' + lv.backdropImage), 'painting');
  assert.deepEqual(strip(lv.waves), strip(w.waves)); assert.equal(lv.wavesByDifficulty, undefined);
  assert.deepEqual(lv.balance, w.balance); assert.equal(lv.startCrystals, w.start); assert.equal(lv.minWaves, 7);
  assert.deepEqual(lv.defenders, [...L.LEVELS['w5-l4'].defenders, 'plasma']); assert.equal(lv.separateRoads, false);
  assert.deepEqual(lv.lockedSpecs, { cryo: 'a', rocket: 'a', prism: 'a', plasma: 'a' });
  assert.equal(L.specOpensLabel(lv, 'plasma', 'a'), 'Opens in World 6');
  const rows = fs.readFileSync(DIR + '/../../placement/w5l5/buildGround_w5l5.ts', 'utf8'); assert.deepEqual(G.BUILD_GROUND['w5-l5'], eval('[' + rows.slice(rows.indexOf('[') + 1, rows.lastIndexOf(']')) + ']')); assert.notEqual(G.BUILD_GROUND['w5-l5'], G.BUILD_GROUND['w5-l4']);
});
ok('the Plasma Cannon, the Fire Elemental and the Titan carry the planned numbers', () => {
  const p = L.DEFENDERS.plasma;
  assert.equal(p.cost, 190); assert.deepEqual(p.up, [130, 190]); assert.equal(p.damageType, 'physical'); assert.equal(p.behavior, 'ember');
  assert.deepEqual(p.levels.map((x: any) => x.dmg), [54.8, 78.8, 109.5]); assert.equal(p.spec.b.stats.dmg, 209.7); assert.equal(p.spec.a.stats.splash, 3.9);
  const t = L.CREATURES.ashtitan; assert.equal(t.hp, 4600); assert.equal(t.anchor, 16); assert.equal(t.noHold, true); assert.equal(t.isBoss, true);
  const f = L.CREATURES.fireelemental; assert.equal(f.hp, 260); assert.equal(f.fireResist, 1); assert.equal(f.frostWeak, 2);
  assert.ok(L.ALL_DEFENDER_ORDER.includes('plasma'));
});
ok('Intel and Spanish for the tower and both creatures; the English is the checked text', () => {
  for (const id of ['fireelemental', 'ashtitan']) {
    const c = I.CREATURE_INTEL ? I.CREATURE_INTEL[id] : (Object.values(I).find((v: any) => v && v[id]) as any)[id];
    for (const s of (c.does + ' ' + c.beats).match(/[^.]+\./g)!) assert.ok(doc.includes(s.trim()), s);
    assert.ok(c.esDoes && c.esBeats);
  }
  const es = (Object.values(E).find((v: any) => v && v.plasma) as any).plasma; assert.ok(es.nameEs && es.spec.a.descEs && es.spec.b.descEs);
  for (const s of [L.DEFENDERS.plasma.desc, L.DEFENDERS.plasma.spec.a.desc, L.DEFENDERS.plasma.spec.b.desc]) assert.ok(doc.includes(s), s);
  assert.deepEqual(T.missingIntel('w5-l5'), []);
});
ok('every scout report matches its wave and the checked text; Wave 7 changes with the locks', () => {
  const reps = R.SCOUT_REPORTS['w5-l5']; assert.equal(reps.length, 7);
  for (const r of reps) {
    assert.ok(doc.includes(r.text), r.id);
    assert.equal(R.SCOUT_CREATURE[r.answer], r.named[0], r.id);
    for (const o of r.others) assert.ok(r.named.indexOf(R.SCOUT_CREATURE[o]) > 0, r.id + ' ' + o);
    const g = lv.waves[r.wave - 1].groups.filter((x: any) => r.final || !x.finalOnly).map((x: any) => x.type);
    assert.deepEqual(r.named, g, r.id);
  }
  assert.equal(C.scoutReportFor(lv, 'normal', 7, false, true).answer, 'lord');
  assert.equal(C.scoutReportFor(lv, 'normal', 7, false, false).answer, 'blaze');
  assert.equal(C.scoutReportFor(lv, 'normal', 3, false, true).answer, 'beast');
  assert.equal(C.scoutReportFor(lv, 'normal', 4, false, false), null);
});
console.log(pass + '/' + n + ' passed');
if (pass !== n) process.exit(1);
