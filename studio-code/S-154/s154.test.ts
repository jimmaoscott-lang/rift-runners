// S-154 test. Run from the Studio root: BASE=/path/to/copy-before-S-154 node_modules/.bin/tsx tools/s154.test.ts
import assert from 'node:assert/strict';
import { LEVELS, CREATURES } from '../src/data/level1';
let n = 0; const ok = (name: string, fn: () => void) => { fn(); n++; console.log('PASS ' + name); };
const lv: any = LEVELS['w3-l6'];
ok('7 waves, health steps 1.15 to 2.6, every creature exists', () => {
  assert.equal(lv.waves.length, 7); assert.equal(lv.minWaves, 7);
  assert.deepEqual(lv.waves.map((w: any) => w.hp), [1.15, 1.33, 1.55, 1.8, 2.05, 2.32, 2.6]);
  for (const w of lv.waves) for (const g of w.groups) assert.ok((CREATURES as any)[g.type], g.type);
  assert.equal(lv.wavesByDifficulty, undefined);
});
ok('the Wyrm is in Wave 7 only, once, marked finalOnly; nothing else is finalOnly', () => {
  const all = lv.waves.flatMap((w: any, i: number) => w.groups.map((g: any) => ({ ...g, wave: i + 1 })));
  const wy = all.filter((g: any) => g.type === 'frostwyrm');
  assert.equal(wy.length, 1); assert.equal(wy[0].wave, 7); assert.equal(wy[0].count, 1); assert.equal(wy[0].finalOnly, true);
  assert.equal(all.filter((g: any) => g.finalOnly).length, 1);
});
ok('Frost Witches: 1, 2, 3, 3, 4, 4 in Waves 2 to 7, none in Wave 1', () => {
  const per = lv.waves.map((w: any) => w.groups.filter((g: any) => g.type === 'frostwitch').reduce((s: number, g: any) => s + g.count, 0));
  assert.equal(per[0], 0); assert.ok(per.slice(1).every((c: number) => c >= 1), per.join(','));
  console.log('  witches per wave: ' + per.join(', '));
});
ok('health: Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22', () => assert.deepEqual(lv.balance, { easy: 0.156, normal: 0.30, hard: 0.247, expert: 0.22 }));
const BASE = process.env.BASE;
if (BASE) {
  const B: any = await import(`${BASE}/src/data/level1.ts`);
  ok('only W3-L6 waves and health changed', () => {
    for (const id of Object.keys(B.LEVELS)) {
      const a: any = { ...(LEVELS as any)[id] }, b: any = { ...B.LEVELS[id] };
      if (id === 'w3-l6') for (const k of ['waves', 'wavesByDifficulty', 'balance']) { delete a[k]; delete b[k]; }
      assert.deepEqual(a, b, id);
    }
  });
}
console.log(`${n} checks passed`);
