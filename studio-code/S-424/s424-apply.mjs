// S-424: adds Mr. Scott's eleven picked sounds to the words2 sound pack. Written and tested by Claude (Dec 24, 2026).
// Run once from the Studio's root folder:  node s424-apply.mjs FOLDER
// FOLDER holds s424-data.json and the eleven .frames.mp3 files (or their .b64.txt copies) from studio-code/S-424.
// It checks every size and SHA-256, appends the frames to words2/sprite.mp3, and sets the manifest values.
// If any check fails it changes nothing and says why. It records, encodes and decodes no audio.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const dir = process.argv[2];
if (!dir) { console.error('Usage: node s424-apply.mjs FOLDER'); process.exit(1); }
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
const stop = (why) => { console.error('STOP, nothing was changed: ' + why); process.exit(1); };
const D = JSON.parse(fs.readFileSync(path.join(dir, 's424-data.json'), 'utf8'));
const spritePath = D.sprite;
const m2Path = 'public/assets/audio/words2/manifest.json';
const m1Path = 'public/assets/audio/words/manifest.json';
for (const p of [spritePath, m2Path, m1Path, D.closedSprite]) if (!fs.existsSync(p)) stop(p + ' not found. Run this from the Studio root folder.');

const old = fs.readFileSync(spritePath);
if (old.length === D.newSize && sha(old) === D.newSha256) stop('words2/sprite.mp3 already has the S-424 sounds.');
if (old.length !== D.oldSize || sha(old) !== D.oldSha256) stop(`words2/sprite.mp3 is ${old.length} bytes; S-424 was made for ${D.oldSize} bytes, SHA-256 ${D.oldSha256}. Tell Mr. Scott.`);
if (fs.statSync(D.closedSprite).size !== D.closedSize) stop('words/sprite.mp3 is not ' + D.closedSize + ' bytes.');

const parts = [];
for (const f of D.frames) {
  const p = path.join(dir, f.file);
  let b = null;
  if (fs.existsSync(p)) b = fs.readFileSync(p);
  if ((!b || sha(b) !== f.sha256) && fs.existsSync(p + '.b64.txt')) b = Buffer.from(fs.readFileSync(p + '.b64.txt', 'utf8').replace(/\s+/g, ''), 'base64');
  if (!b) stop(f.file + ' not found.');
  if (b.length !== f.size || sha(b) !== f.sha256) stop(f.file + ' does not match its size or SHA-256. Get the file again.');
  parts.push(b);
}
const next = Buffer.concat([old, ...parts]);
if (next.length !== D.newSize || sha(next) !== D.newSha256) stop('the joined file does not match.');

const read = (p) => { const text = fs.readFileSync(p, 'utf8'); return { text, json: JSON.parse(text) }; };
const m1 = read(m1Path), m2 = read(m2Path);
if (Object.keys(m1.json.en).length !== D.enBefore.words) stop(`words/manifest.json has ${Object.keys(m1.json.en).length} "en" clips, expected ${D.enBefore.words}.`);
if (Object.keys(m2.json.en).length !== D.enBefore.words2) stop(`words2/manifest.json has ${Object.keys(m2.json.en).length} "en" clips, expected ${D.enBefore.words2}.`);
for (const k of D.removeFromWords) { if (!(k in m1.json.en)) stop(k + ' is not in words/manifest.json.'); delete m1.json.en[k]; }
for (const [k, v] of Object.entries(D.set)) m2.json.en[k] = v;
if (Object.keys(m1.json.en).length !== D.enAfter.words || Object.keys(m2.json.en).length !== D.enAfter.words2) stop('the clip counts do not match.');
// keep each manifest's own layout, so only the named entries change
const write = (m) => {
  const indent = (m.text.match(/^\{\n( +)"/) || [null, null])[1];
  return JSON.stringify(m.json, null, indent ? indent.length : 0) + (m.text.endsWith('\n') ? '\n' : '');
};
const out1 = write(m1), out2 = write(m2);

fs.writeFileSync(spritePath, next);
fs.writeFileSync(m1Path, out1);
fs.writeFileSync(m2Path, out2);
console.log(`S-424 done. words2/sprite.mp3 is ${next.length} bytes, SHA-256 ${sha(next)}.`);
console.log(`words/manifest.json: ${D.enAfter.words} "en" clips (removed ${D.removeFromWords.join(', ')}).`);
console.log(`words2/manifest.json: ${D.enAfter.words2} "en" clips (set ${Object.keys(D.set).join(', ')}).`);
