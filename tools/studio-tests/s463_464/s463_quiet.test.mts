// S-463 test 3 (Claude's): when does a phrase read send itself? A robot reader, with a second voice talking the whole time as the TV.
// Run from a Studio copy: ROOT=<Studio copy> CLIPS=<folder of f32 clips> node_modules/.bin/tsx s463_quiet.test.mts
import * as fs from 'node:fs';
import { load, frames, rmsOf } from './mic_harness.mts';
const E = await load(process.env.ROOT!, false); const C = process.env.CLIPS!;
const f32 = (n: string) => { const b = fs.readFileSync(`${C}/${n}.f32`); return new Float32Array(b.buffer, b.byteOffset, b.byteLength / 4); };
const cat = (a: Float32Array[]) => { const o = new Float32Array(a.reduce((s, x) => s + x.length, 0)); let p = 0; for (const x of a) { o.set(x, p); p += x.length; } return o; };
const gap = (s: number) => new Float32Array(Math.round(s * 48000)).map(() => (Math.random() - 0.5) * 0.002);
const scale = (x: Float32Array, k: number) => x.map((v) => v * k);
const tv = cat(Array.from({ length: 16 }, (_, i) => f32('awb_' + i))); // 30 seconds of talk with no long gaps
const reader = f32('rms_10'), reader2 = f32('rms_14');
const level = (x: Float32Array) => { const r = frames(x).map(rmsOf).sort((a, b) => a - b); return r[Math.floor(r.length * 0.9)]; };
const FR = 1024 / 48;
/** Plays voice over tvShare of TV talk. Returns the seconds from the reader's last sound to the send (null: never in 20 seconds), and whether it sent before the end. */
function run(voice: Float32Array, endAt: number, tvShare: number) {
  const total = voice.length + 20 * 48000, k = tvShare ? (tvShare * level(reader)) / level(tv) : 0; const mix = new Float32Array(total);
  for (let i = 0; i < total; i++) mix[i] = (i < voice.length ? voice[i] : 0) + (k ? tv[i % tv.length] * k : (Math.random() - 0.5) * 0.002);
  const q = new E.PC.PhraseQuiet(); const fr = frames(mix);
  for (let i = 0; i < fr.length; i++) if (q.hear(rmsOf(fr[i]), 1000 + i * FR)) return { at: +((i * FR) / 1000 - endAt).toFixed(1), early: (i * FR) / 1000 < endAt };
  return { at: null, early: false };
}
const len = (x: Float32Array) => x.length / 48000;
const plain = cat([gap(1), reader]), bad: string[] = [];
console.log('reader loudness', level(reader).toFixed(3), ' TV loudness before scaling', level(tv).toFixed(3));
for (const s of [0, 0.03, 0.05, 0.1, 0.15, 0.2, 0.25, 0.4, 0.7]) { const r = run(plain, len(plain), s); console.log(`TV at ${Math.round(s * 100)}% of the reader: sends ${r.at === null ? 'never (the reader taps the button)' : r.at + ' s after the last word'}`); if (r.early) bad.push('early with TV ' + s); if (s <= 0.1 && (r.at === null || r.at > 6)) bad.push('TV ' + s + ' did not send'); }
const cases: Array<[string, Float32Array]> = [
  ['a 3 second stop in the middle of the phrase', cat([gap(1), reader.slice(0, reader.length >> 1), gap(3), reader.slice(reader.length >> 1)])],
  ['a knock on the desk, then a slow read', cat([gap(0.5), new Float32Array(3072).fill(0.9), gap(1), reader, gap(3), reader2])],
  ['the second half read at a third of the loudness', cat([gap(1), reader, gap(2), scale(reader2, 0.35)])],
  ['a soft reader (a quarter as loud)', cat([gap(1), scale(reader, 0.25), gap(3), scale(reader2, 0.25)])],
];
for (const [name, v] of cases) for (const s of [0, 0.1]) { const r = run(v, len(v) - 0.3, s); console.log(`${name}, TV ${s * 100}%: ${r.early ? 'CUT OFF EARLY' : 'not cut off'}, sends ${r.at === null ? 'never' : r.at + ' s after the end'}`); if (r.early) bad.push(name + ' TV ' + s); if (s === 0 && r.at === null) bad.push(name + ' never sends in a quiet room'); }
console.log(bad.length ? 'FAIL ' + bad.join('; ') : 'PASS: no read is cut off, and a TV at 10% or less no longer holds the read open');
process.exit(0);
