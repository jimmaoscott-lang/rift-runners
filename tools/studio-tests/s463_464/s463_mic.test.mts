// S-463 test 2 (Claude's): the mic's opening and closing around a phrase read, with a pretend browser mic (no checker is called).
// Run from a Studio copy: ROOT=<Studio copy> CLIPS=<folder of f32 clips> node_modules/.bin/tsx s463_mic.test.mts
// On the Studio before S-463 the checks marked (new) fail; that is the proof each one tests the change.
import * as fs from 'node:fs';
import * as crypto from 'node:crypto';
import { load, frames, tick, SPEED } from './mic_harness.mts';
const E = await load(process.env.ROOT!, false); const g: any = globalThis; const sp = E.S.speech;
const buf = fs.readFileSync(`${process.env.CLIPS}/rms_10.f32`); const clip = frames(new Float32Array(buf.buffer, buf.byteOffset, buf.byteLength / 4));
const hush = () => new Float32Array(1024).map(() => (Math.random() - 0.5) * 0.002);
const pump = async (fs_: Float32Array[]) => { for (const f of fs_) { E.mic.push(f); await tick(0); } };
const quiet = (n: number) => Array.from({ length: n }, hush);
const reset = () => { sp.setTapOnly(false); sp.azureOnline = true; sp.stop(); sp.releaseMicStream(); E.mic.procs = []; E.mic.asks = 0; E.mic.streams = []; E.mic.hold = []; E.mic.stallFirst = 0; g.__delay = 0; E.posts.length = 0; };
const secs = (s: number) => tick((s * 1000) / SPEED);
let n = 0, pass = 0;
async function ok(name: string, fn: () => Promise<void>) { n++; reset(); try { await fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + String(e.message).slice(0, 300)); } }
const eq = (a: any, b: any, m = '') => { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error(`${m} got ${JSON.stringify(a)}, wanted ${JSON.stringify(b)}`); };
const read = (opts: any, during: (r: any, st: any) => Promise<void>) => new Promise<any>(async (resolve, reject) => { const st: any = { sentence: -1 }; const r = E.SR.startSealRead(['a subway under the camp'], { onSentence: (i: number) => (st.sentence = i), onDone: resolve }, opts); try { await tick(2); await during(r, st); } catch (e) { r.stop(); reject(e); } });
const now = (fs_: Float32Array[]) => { for (const f of fs_) E.mic.push(f); }; // all at once: no clock time passes

await ok('(new) a late answer from the checker is still scored: read ends at about 8 seconds, the answer comes at about 12 (phrase read)', async () => {
  const res = await read({ phrase: true }, async (r) => { await pump(quiet(8)); await tick(400 / SPEED + 5); now(quiet(30)); now(clip); now(quiet(40)); await secs(7.5); g.__delay = 4000 / SPEED; r.next(); });
  eq(res.ok, true, res.why);
});
await ok('(new) the same late answer on a Rift Seal read', async () => {
  const res = await read({}, async (r) => { now(quiet(30)); now(clip); now(quiet(40)); await secs(8); g.__delay = 4000 / SPEED; r.next(); });
  eq(res.ok, true, res.why);
});
await ok('a mic that never opens still ends as no-mic at 10 seconds (Seal read and phrase read)', async () => {
  for (const o of [{}, { phrase: true }]) { reset(); E.mic.stallFirst = 99; const t0 = Date.now(); const res = await read(o, async () => {}); eq([res.ok, res.why], [false, 'no-mic']); const s = ((Date.now() - t0) * SPEED) / 1000; if (s < 9 || s > 13) throw new Error('ended at ' + s + ' s'); }
});
await ok('(new) a mic request with no answer is asked again at 4 seconds; the read starts; the late mic is let go', async () => {
  E.mic.stallFirst = 1; let started = -1;
  const res = await read({ phrase: true }, async (r, st) => { await secs(3.5); eq(E.mic.asks, 1, 'asks at 3.5 s'); await secs(1.5); eq(E.mic.asks, 2, 'asks at 5 s'); await pump(quiet(12)); await tick(400 / SPEED + 5); await pump(quiet(4)); started = st.sentence; await pump(clip); await pump(quiet(40)); E.mic.hold[0](); await tick(2); r.next(); });
  eq(started, 0, 'listening'); eq(res.ok, true, res.why); eq(E.mic.live(), 1, 'mics left open');
});
await ok('(new) the card opens the mic once; the press shares it; after the read the Forge still has it; a second read asks for no new mic', async () => {
  sp.prepareMic(); 
  const one = await read({ phrase: true }, async (r, st) => { await pump(quiet(12)); await tick(400 / SPEED + 5); await pump(quiet(2)); eq(st.sentence, 0, 'listening'); await pump(clip); await pump(quiet(40)); r.next(); });
  eq([one.ok, E.mic.asks, E.mic.live()], [true, 1, 1]);
  const two = await read({ phrase: true }, async (r, st) => { eq(st.sentence, 0, 'listening at the press'); await pump(clip); await pump(quiet(40)); r.next(); });
  eq([two.ok, E.mic.asks, E.mic.live()], [true, 1, 1]);
});
await ok('(new) with the mic open, the recording sent holds the sound from the press on (within 0.1 second of the full clip)', async () => {
  sp.prepareMic(); await pump(quiet(12)); await tick(400 / SPEED + 5); await pump(quiet(20));
  await read({ phrase: true }, async (r) => { await pump(clip); await pump(quiet(40)); r.next(); });
  const ms = (E.posts[0].wav.byteLength - 44) / 32, want = clip.length * 21.333;
  if (ms < want - 100) throw new Error(`sent ${Math.round(ms)} ms of a ${Math.round(want)} ms reading`);
});
await ok('Tap only mode: the mic is never opened', async () => {
  for (const o of [{}, { phrase: true }]) { reset(); sp.setTapOnly(true); const res = await read(o, async () => {}); eq([res.ok, res.why, E.mic.asks], [false, 'tap-only', 0]); }
});
await ok('leaving the card in the middle of a read lets go of the mic frames, and a word can be heard after', async () => {
  const res = await read({ phrase: true }, async (r) => { await pump(quiet(12)); await tick(400 / SPEED + 5); await pump(clip.slice(0, 20)); r.stop(); });
  eq([res.ok, res.why], [false, 'stopped']); if ('lendMic' in sp) eq([sp.busy, sp.activeFrameHandler], [false, null]);
});
await ok('a Rift Seal read sends the same recording as before (print the fingerprint and compare the two builds)', async () => {
  await read({}, async (r) => { await pump(quiet(30)); await pump(clip); await pump(quiet(40)); r.next(); });
  console.log('     seal wav sha1', crypto.createHash('sha1').update(Buffer.from(E.posts[0].wav)).digest('hex').slice(0, 12), 'bytes', E.posts[0].wav.byteLength, '(noise is random: compare the bytes count)');
});
console.log(`${pass} of ${n} pass`); process.exit(0);
