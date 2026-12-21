// S-337 unit test: words packs (a closed words/ file and a second words2/ file). Run from the Studio (scratch) root:
//   node_modules/.bin/tsx <this file>      env REPO = the director's repo (default /home/user/rift-runners)
// Needs a words2 pack in public/assets/audio/words2 (the real one after S-337 syncs, or make_words2.py's stand-in).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as os from 'node:os';
import * as path from 'node:path';
import * as crypto from 'node:crypto';
import { execFileSync, spawnSync } from 'node:child_process';
const here = process.cwd();
const REPO = process.env.REPO || '/home/user/rift-runners';
const A: any = await import(path.join(here, 'src/lib/audio.ts'));
let pass = 0, fail = 0;
const t = (n: string, f: () => void) => { try { f(); pass++; console.log('PASS ' + n); } catch (e: any) { fail++; console.log('FAIL ' + n + '  ' + String(e.message).slice(0, 400)); } };
const P = (d: string, f: string) => path.join(here, 'public/assets/audio', d, f);
const W = JSON.parse(fs.readFileSync(P('words', 'manifest.json'), 'utf8'));
const W2 = JSON.parse(fs.readFileSync(P('words2', 'manifest.json'), 'utf8'));
const FROZEN = { bytes: 33162477, sha: '7935828b0108e52549410ffd7cbce4cafe59f39f5caa41f7b7b158956213f2d2' };

t('mergeWordPacks: a later pack adds its clips with its own sound file; a key in both plays from the later pack', () => {
  const base = { sprite: '/a/words/sprite.mp3', en: { cat: [1, 0.5], dog: [2, 0.5] }, es: { gato: [3, 0.5] } };
  const m = A.mergeWordPacks(base, [
    { dir: 'words2', manifest: { sprite: '/a/words2/sprite.mp3', en: { lion: [0.3, 0.6], dog: [1.2, 0.4], bad: ['x', 1], f: 'f.mp3' }, es: { leon: [2, 0.5] } } },
    { dir: 'words3', manifest: null },
  ]);
  assert.deepEqual(m.en.cat, [1, 0.5]);
  assert.deepEqual(m.en.lion, [0.3, 0.6, '/a/words2/sprite.mp3']);
  assert.deepEqual(m.en.dog, [1.2, 0.4, '/a/words2/sprite.mp3']);
  assert.deepEqual(m.es.leon, [2, 0.5, '/a/words2/sprite.mp3']);
  assert.deepEqual(m.es.gato, [3, 0.5]);
  assert.equal(m.en.f, '../words2/f.mp3');
  assert.equal(m.en.bad, undefined);
  assert.equal(m.sprite, '/a/words/sprite.mp3');
  assert.deepEqual(base.en, { cat: [1, 0.5], dog: [2, 0.5] }, 'the first manifest is not changed');
  const noSprite = A.mergeWordPacks(base, [{ dir: 'words2', manifest: { en: { x: [0, 1] } } }]);
  assert.deepEqual(noSprite.en.x, [0, 1, '/assets/audio/words2/sprite.mp3']);
});

t('WORD_PACKS is words then words2', () => assert.deepEqual(A.WORD_PACKS, ['words', 'words2']));

t('words/sprite.mp3 is the closed GitHub file, byte for byte', () => {
  const b = fs.readFileSync(P('words', 'sprite.mp3'));
  assert.equal(b.length, FROZEN.bytes);
  assert.equal(crypto.createHash('sha256').update(b).digest('hex'), FROZEN.sha);
});

t('words2: layout like words (237-byte start or more, 192-byte frames of 24 ms), so clips load in small pieces', () => {
  const b = fs.readFileSync(P('words2', 'sprite.mp3'));
  const L = A.parseMp3Layout(new Uint8Array(b.subarray(0, 4096)), b.length);
  assert.ok(L, 'layout refused');
  assert.equal(L.frameBytes, 192);
  assert.ok(Math.abs(L.frameSec - 0.024) < 1e-12);
  assert.equal(W2.sprite, '/assets/audio/words2/sprite.mp3');
  assert.ok(b.length < 20 * 1024 * 1024);
});

t('every key in docs/word-ipa.json has a clip in exactly one pack, and every clip ends inside its own file', () => {
  const ipa = Object.keys(JSON.parse(fs.readFileSync(path.join(REPO, 'docs/word-ipa.json'), 'utf8')));
  const both = Object.keys(W2.en).filter((k) => k in W.en);
  assert.deepEqual(both, [], 'keys in both packs');
  const dur = (d: string) => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', P(d, 'sprite.mp3')]).toString());
  const end = { words: dur('words'), words2: dur('words2') } as Record<string, number>;
  const m = A.mergeWordPacks(W, [{ dir: 'words2', manifest: W2 }]);
  const missing = ipa.filter((k) => !m.en[k]);
  assert.deepEqual(missing.slice(0, 10), [], `${missing.length} missing`);
  const past: string[] = [];
  for (const [k, v] of Object.entries(m.en) as [string, any][]) {
    if (!Array.isArray(v)) continue;
    const file = v[2] ? 'words2' : 'words';
    if (v[0] + v[1] > end[file] + 0.02) past.push(`${file}:${k}`);
  }
  assert.deepEqual(past.slice(0, 10), [], `${past.length} past the end`);
});

t('the Storm Gantry words, runes and parts (docs/drafts/w6l4-word-ipa.json) are all in words2, none in words', () => {
  const keys = Object.keys(JSON.parse(fs.readFileSync(path.join(REPO, 'docs/drafts/w6l4-word-ipa.json'), 'utf8'))).filter((k) => !k.startsWith('_'));
  assert.equal(keys.length, 185);
  assert.deepEqual(keys.filter((k) => !(k in W2.en)), []);
  assert.deepEqual(keys.filter((k) => k in W.en), []);
});

// check:audio in a throwaway copy of the audio folders: it must refuse each mistake S-337 guards against.
const runCheck = (mutate: (dir: string) => void) => {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 's337-'));
  for (const p of ['words', 'words2']) {
    fs.mkdirSync(path.join(d, 'public/assets/audio', p), { recursive: true });
    for (const f of ['manifest.json', 'sprite.mp3']) fs.copyFileSync(P(p, f), path.join(d, 'public/assets/audio', p, f));
  }
  mutate(d);
  const r = spawnSync('node', [path.join(here, 'scripts/check-audio.mjs')], { cwd: d, encoding: 'utf8', maxBuffer: 64 << 20 });
  fs.rmSync(d, { recursive: true, force: true });
  return r.stdout + r.stderr;
};
const ok = runCheck(() => {});
t('check:audio on the pack as built: both packs listed, words closed, no clip out of bounds, no key in both', () => {
  assert.match(ok, /words\/sprite\.mp3: \d+ "en" clips, 4145\.\d+s, 33162477 bytes .*closed/);
  assert.match(ok, /words2\/sprite\.mp3: \d+ "en" clips/);
  assert.doesNotMatch(ok, /out of bounds|in both|is closed and must|missing from every|words2\/sprite\.mp3: (the|no)/);
});
t('check:audio refuses a words file that grew (an append to the closed pack)', () => {
  const out = runCheck((d) => fs.appendFileSync(path.join(d, 'public/assets/audio/words/sprite.mp3'), Buffer.alloc(192 * 10)));
  assert.match(out, /FAIL words: words\/sprite\.mp3 is closed and must stay exactly 33162477 bytes/);
});
t('check:audio refuses a key left in both manifests', () => {
  const out = runCheck((d) => {
    const f = path.join(d, 'public/assets/audio/words/manifest.json');
    const m = JSON.parse(fs.readFileSync(f, 'utf8')); m.en.fantastic = [4145.6, 0.8]; fs.writeFileSync(f, JSON.stringify(m));
  });
  assert.match(out, /FAIL fantastic: in both words and words2/);
});
t('check:audio refuses a words2 file made another way (variable bit rate, 44.1 kHz)', () => {
  const out = runCheck((d) => {
    const f = path.join(d, 'public/assets/audio/words2/sprite.mp3');
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', P('words2', 'sprite.mp3'), '-ar', '44100', '-c:a', 'libmp3lame', '-q:a', '4', f + '.v.mp3']);
    fs.renameSync(f + '.v.mp3', f);
  });
  assert.match(out, /FAIL words2: words2\/sprite\.mp3: the first frame is not 24,000 Hz/);
});
t('check:audio refuses a words2 manifest that names the wrong sound file', () => {
  const out = runCheck((d) => {
    const f = path.join(d, 'public/assets/audio/words2/manifest.json');
    const m = JSON.parse(fs.readFileSync(f, 'utf8')); m.sprite = '/assets/audio/words/sprite.mp3'; fs.writeFileSync(f, JSON.stringify(m));
  });
  assert.match(out, /FAIL words2: manifest "sprite" must be "\/assets\/audio\/words2\/sprite\.mp3"/);
});

console.log(`${pass} of ${pass + fail} passed`);
process.exit(fail ? 1 : 0);
