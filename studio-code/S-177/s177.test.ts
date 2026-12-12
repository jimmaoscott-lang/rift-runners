// Claude's test for S-177 (not copied into the Studio). Run from the Studio folder: npx tsx s177.test.ts
// Checks: the five Siren Reef words are split like paint and count; every tile of every word in every level plays a
// recorded sound clip (no computer voice), and the S-175 tile rules still hold.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const A: any = await import('../src/lib/audio');
let pass = 0, n = 0;
const ok = (name: string, f: () => void) => { n++; try { f(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } };
const lv = L.LEVELS['w4-l3'];
const all = [...lv.realWords, ...lv.runes];
const get = (w: string) => all.find((e: any) => e.w === w);
ok('point, joint, haunt, taunt end in n | t; launch ends in n | ch; target tile unchanged', () => {
  assert.deepEqual(get('point').tiles, ['p', 'oi', 'n', 't']);
  assert.deepEqual(get('joint').tiles, ['j', 'oi', 'n', 't']);
  assert.deepEqual(get('haunt').tiles, ['h', 'au', 'n', 't']);
  assert.deepEqual(get('taunt').tiles, ['t', 'au', 'n', 't']);
  assert.deepEqual(get('launch').tiles, ['l', 'au', 'n', 'ch']);
  for (const w of ['point', 'joint', 'haunt', 'taunt', 'launch']) assert.equal(get(w).targetTileIdx, 1, w);
  for (const e of all) assert.equal(e.tiles.join(''), e.w, e.w);
});
ok('every tile of every word in every level has a recorded sound clip', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const miss: string[] = [];
  for (const id of L.LEVEL_ORDER) {
    const v = L.LEVELS[id]; if (!v) continue;
    for (const e of [...(v.realWords || []), ...(v.runes || [])]) (e.tiles || []).forEach((_t: string, i: number) => {
      if (A.isSilentETile(e.tiles, i, String(e.pattern))) return;
      const k = A.tileSoundKey(e.tiles, i, { pattern: String(e.pattern), vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
      const kk = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
      if (!man['snd:' + kk]) miss.push(`${id}:${e.w}:${k}`);
    });
  }
  assert.deepEqual(miss, []);
});
ok('the n, t and ch tiles of these words play n, t and ch; the team tile still plays oi or aw', () => {
  const key = (w: string, i: number) => { const e = get(w); return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }); };
  assert.deepEqual([0, 1, 2, 3].map((i) => key('point', i)), ['p', 'oi', 'n', 't']);
  assert.deepEqual([0, 1, 2, 3].map((i) => key('launch', i)), ['l', 'aw', 'n', 'ch']);
  assert.deepEqual([0, 1, 2, 3].map((i) => key('haunt', i)), ['h', 'aw', 'n', 't']);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
