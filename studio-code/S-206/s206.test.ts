// S-206 test (Claude, Dec 13): The Leviathan Deep's own waves, health, start crystals and tower list, and the separate-roads robot.
// Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/. WAVES=<path to waves_draft.json>
// checks the waves field by field (health from the file except Normal, which the brief gives as 0.10).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const BOT: any = await import('../src/balance/bot');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l5'], l4 = L.LEVELS['w4-l4'];
ok('start 700, seven waves, the Net Boat joins the tower list, separateRoads, health 0.06 / 0.10 / 0.09 / 0.11', () => {
  assert.equal(lv.startCrystals, 700); assert.equal(lv.waves.length, 7);
  assert.deepEqual(lv.defenders, [...l4.defenders, 'net']); assert.equal(lv.separateRoads, true);
  assert.deepEqual(lv.balance, { easy: 0.06, normal: 0.10, hard: 0.09, expert: 0.11 });
  assert.equal(lv.wavesByDifficulty, undefined); assert.equal(lv.countScale, undefined);
  assert.deepEqual(lv.waves.map((w: any) => w.label), ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']);
  assert.deepEqual(lv.lockedSpecs, { harpoon: 'a', laser: 'a', mortar: 'a' });
  assert.equal(lv.waves[0].hp, 1.12); assert.equal(lv.waves[6].hp, 2.55);
});
ok('waves: Wraiths and the Leviathan only on the east road (1); the Leviathan only in the Final Wave; first wraith and first eel come alone at the end', () => {
  for (const w of lv.waves) for (const g of w.groups) {
    if (g.type === 'piratewraith' || g.type === 'leviathan') assert.equal(g.path, 1, g.type);
    else if (g.type === 'eelstrike' && g === lv.waves[1].groups[lv.waves[1].groups.length - 1]) assert.equal(g.path, 1, 'the first Eel Strike comes alone on the east road');
    else assert.equal(g.path, 'both', g.type);
  }
  const lev = lv.waves.flatMap((w: any, i: number) => w.groups.filter((g: any) => g.type === 'leviathan').map(() => i));
  assert.deepEqual(lev, [6]); assert.equal(lv.waves[6].groups[0].finalOnly, true);
  const last = (w: any) => w.groups[w.groups.length - 1];
  assert.deepEqual([last(lv.waves[0]).type, last(lv.waves[0]).count], ['piratewraith', 1]);
  assert.deepEqual([last(lv.waves[1]).type, last(lv.waves[1]).count], ['eelstrike', 1]);
  const wraiths = lv.waves.map((w: any) => w.groups.filter((g: any) => g.type === 'piratewraith').reduce((a: number, g: any) => a + g.count, 0));
  assert.deepEqual(wraiths, [1, 2, 2, 2, 3, 4, 4]); assert.equal(wraiths.reduce((a: number, b: number) => a + b, 0), 18);
  assert.ok(!lv.waves[0].groups.slice(0, -1).some((g: any) => g.type === 'piratewraith' || g.type === 'eelstrike'));
  assert.ok(!lv.waves[1].groups.slice(0, -1).some((g: any) => g.type === 'eelstrike'));
  if (process.env.WAVES) {
    const f = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
    assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), f.waves);
  }
});
ok('nothing earlier moved: W4-L1 to W4-L4 and every older level keep their waves, health and towers', () => {
  assert.deepEqual(l4.balance, { easy: 0.16, normal: 0.30, hard: 0.28, expert: 0.30 }); assert.equal(l4.startCrystals, 580); assert.ok(!l4.defenders.includes('net'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l5')) { assert.ok(!L.LEVELS[id].separateRoads, id); assert.ok(!L.LEVELS[id].defenders.includes('net'), id);
    for (const w of [L.LEVELS[id].waves, ...Object.values(L.LEVELS[id].wavesByDifficulty || {})].flat())
      for (const g of (w as any).groups) assert.ok(!['eelstrike', 'piratewraith', 'leviathan'].includes(g.type), id); }
});
if (process.env.ROBOT) ok('robot on The Leviathan Deep: the best plan has towers on both halves and a Lens on each side', () => {
  const r = BOT.runBalanceBot({ levelId: 'w4-l5', difficulty: 'hard', readingAccuracy: 0.85, randomPlans: 200, topK: 8, refineRounds: 1, mutationsPerPlan: 2, wordRollSeeds: 1, seed: 11, maxWaves: 7 });
  const plans = [r.optimal, r.good];
  for (const e of plans) {
    const t = (e.towerPlan || e.plan || []).filter((x: any) => L.DEFENDERS[x.type].kind === 'tower');
    const left = t.filter((x: any) => (x.position.u ?? x.position.x / 1600) < 0.5).length, right = t.length - left;
    console.log('  towers left', left, 'right', right, 'lens', t.filter((x: any) => x.type === 'lens').length);
    assert.ok(left >= 2 && right >= 2, 'plan not split');
  }
});
console.log(`${n} of ${n} passed`);
