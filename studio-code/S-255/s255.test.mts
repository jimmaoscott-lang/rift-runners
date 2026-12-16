// S-255 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s255.test.mts
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L: any = await import('../src/data/level1');
const S: any = await import('../src/balance/sim');
const I: any = await import('../src/data/intel');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const D = L.DEFENDERS.prism, K = L.CREATURES.obsidianknight, P = L.CREATURES.smokephantom;

ok('Prism Tower, Obsidian Knight and Smoke Shade have the planned numbers', () => {
  assert.deepEqual([D.cost, ...D.up], [165, 110, 165]);
  assert.deepEqual(D.levels.map((l: any) => [l.dmg, l.range, l.rate, l.chain, l.chainRange]), [[13.5, 9.5, 1.3, 3, 4.2], [19.5, 9.5, 1.3, 3, 4.2], [27, 9.5, 1.3, 3, 4.2]]);
  assert.equal(D.damageType, 'laser'); assert.equal(D.spec.b.stats.beamRamp, 0.4); assert.equal(L.SPEC_OPENS_IN.prism, 'World 6');
  assert.deepEqual([K.hp, K.speed, K.armor, K.anchor, K.shards, K.hit, K.size], [420, 0.95, 0.3, 4, 10, 18, 1.2]);
  assert.ok(K.shielded && L.arrowCannotHurt(K));
  assert.deepEqual([P.name, P.hp, P.speed, P.fireResist, P.camo, P.camoEasyVisible], ['Smoke Shade', 170, 1.6, 0.5, true, true]);
});
ok('no earlier creature is shielded or arrow proof', () => {
  for (const c of Object.values<any>(L.CREATURES)) if (c.id !== 'obsidianknight') { assert.ok(!c.shielded, c.id); assert.ok(!L.arrowCannotHurt(c), c.id); }
});
ok('the Lab rules for the knight read the same as the game rules', () => {
  const sim = fs.readFileSync('src/balance/sim.ts', 'utf8');
  const game = fs.readFileSync('src/game/CanvasBattleEngine.ts', 'utf8');
  assert.ok(sim.includes("if (ownerCfg?.id !== 'harpoon') return;"));
  assert.ok(game.includes("dType === 'arrow' && hitBy !== 'harpoon' && arrowCannotHurt(cfg)"));
  for (const s of [sim, game]) assert.ok(s.includes("dType !== 'laser'"));
  assert.ok(game.includes("def.type === 'prism'"));
});
ok('intel cards, pictures and test-plan counters', () => {
  assert.ok(I.getCreatureIntel('obsidianknight').does.startsWith('A knight in armor of black glass.'));
  assert.ok(I.getCreatureIntel('smokephantom').esBeats);
  const sp = fs.readFileSync('src/game/sprites.ts', 'utf8');
  for (const m of sp.matchAll(/(prism|obsidianknight|smokephantom): '([^']+)'/g)) assert.ok(fs.existsSync('.' + m[2]), m[2]);
  assert.equal([...sp.matchAll(/(prism|obsidianknight|smokephantom): '\//g)].length, 3);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
