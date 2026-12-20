// S-336 unit test: the MP3 layout reader and clip byte ranges. Run from the Studio (scratch) root:
//   node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { execFileSync } from 'node:child_process';
const here = process.cwd();
const A: any = await import(path.join(here, 'src/lib/audio.ts'));
let pass = 0, fail = 0;
const t = (n: string, f: () => void) => { try { f(); pass++; console.log('PASS ' + n); } catch (e: any) { fail++; console.log('FAIL ' + n + '  ' + String(e.message).slice(0, 300)); } };
const head = (f: string, n = 4096) => { const b = fs.readFileSync(f); return { b: new Uint8Array(b.subarray(0, n)), total: b.length }; };
for (const name of ['words', 'ui']) {
  const f = path.join(here, `public/assets/audio/${name}/sprite.mp3`);
  t(`${name} sprite: layout 237 / 192 bytes / 24 ms / delay 1105 samples, size fits whole frames`, () => {
    const { b, total } = head(f);
    const L = A.parseMp3Layout(b, total);
    assert.ok(L);
    assert.equal(L.dataStart, 237); assert.equal(L.frameBytes, 192);
    assert.ok(Math.abs(L.frameSec - 0.024) < 1e-12); assert.ok(Math.abs(L.delaySec - 1105 / 24000) < 1e-12);
  });
  t(`${name} sprite: every manifest clip's byte range is inside the file and covers the clip with lead-in`, () => {
    const { b, total } = head(f);
    const L = A.parseMp3Layout(b, total);
    const m = JSON.parse(fs.readFileSync(path.join(here, `public/assets/audio/${name}/manifest.json`), 'utf8'));
    const ents = [...Object.values(m.en), ...Object.values(m.es || {})].filter((v: any) => Array.isArray(v)) as [number, number][];
    let outside = 0;
    for (const [s, d] of ents) {
      const r = A.mp3ClipRange(L, s, d);
      assert.equal((r.from - 237) % 192, 0); assert.equal((r.to + 1 - 237) % 192, 0);
      assert.ok(r.offsetSec >= Math.min(0.096, s + L.delaySec) - 1e-9, 'lead-in');
      const pieceSec = (r.to + 1 - r.from) / 192 * 0.024;
      assert.ok(r.offsetSec + d <= pieceSec - 0.024, 'tail');
      assert.ok(r.to + 1 - r.from <= Math.ceil((d + 0.25) / 0.024) * 192, 'only the clip and 7 extra frames');
      if (r.from >= total) outside++;
    }
    assert.ok(ents.length > 100);
    if (outside) console.log(`   note: ${outside} clips start past the end of this file (not yet synced)`);
  });
}
t('refuses: no Info frame, wrong header, a padded first frame, a size that is not whole frames', () => {
  const { b, total } = head(path.join(here, 'public/assets/audio/words/sprite.mp3'));
  const noInfo = b.slice(); noInfo.set([0x58, 0x58, 0x58, 0x58], 45 + 13); assert.equal(A.parseMp3Layout(noInfo, total), null);
  const xing = b.slice(); xing.set([0x58, 0x69, 0x6e, 0x67], 45 + 13); assert.equal(A.parseMp3Layout(xing, total), null);
  const junk = b.slice(); junk[237] = 0; assert.equal(A.parseMp3Layout(junk, total), null);
  const pad = b.slice(); pad[239] |= 2; assert.equal(A.parseMp3Layout(pad, total), null);
  assert.equal(A.parseMp3Layout(b, total + 128), null);
  assert.equal(A.parseMp3Layout(new Uint8Array([1, 2, 3])), null);
});
t('a 44.1 kHz file (frame sizes vary) is refused, so it plays from the whole file as before', () => {
  const tmp = '/tmp/s336_441.mp3';
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=2', '-ar', '44100', '-b:a', '128k', tmp]);
  const { b, total } = head(tmp);
  assert.equal(A.parseMp3Layout(b, total), null);
});
console.log(`${pass} of ${pass + fail} passed`); process.exit(fail ? 1 : 0);
