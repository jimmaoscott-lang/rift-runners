// S-153 test: the Rift Seal read-aloud logic (src/lib/sealReading.ts) with a fake mic and a stubbed speech worker.
// Usage: SRC=/path/to/studio/src tsx s153_seal_reading.mts
// Covers scoring, words correct per minute, the 75% line, the device store, Tap only, and the reader
// (happy path, 429, network failure, stop mid-read, quiet room, TV noise).
import assert from 'node:assert/strict';
const SRC = process.env.SRC!;
const RATE = 48000, N = 1024, DT = (N / RATE) * 1000;

let proc: any = null;
let ctxOpen = 0;
const fakeCtx = class {
  sampleRate = RATE; state = 'running'; destination = {};
  constructor() { ctxOpen++; }
  createMediaStreamSource() { return { connect() {}, disconnect() {} }; }
  createScriptProcessor() { proc = { connect() {}, disconnect() {}, onaudioprocess: null }; return proc; }
  createGain() { return { gain: { value: 1 }, connect() {}, disconnect() {} }; }
  resume() { return Promise.resolve(); }
  close() { ctxOpen--; return Promise.resolve(); }
};
let store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = v; }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = { AudioContext: fakeCtx, setTimeout, clearTimeout, location: { hostname: 'jimmaoscott-lang.github.io', pathname: '/rift-runners-studio/' }, localStorage: (globalThis as any).localStorage, addEventListener() {}, removeEventListener() {} };
let micOpens = 0, liveTracks = 0, micBlocked = false;
Object.defineProperty(globalThis, 'navigator', { value: { mediaDevices: { getUserMedia: async () => {
  if (micBlocked) throw new Error('NotAllowedError');
  micOpens++; liveTracks++;
  const track = { readyState: 'live', stop() { if (this.readyState === 'live') { this.readyState = 'ended'; liveTracks--; } } };
  return { getAudioTracks: () => [track], getTracks: () => [track] };
} }, userAgent: 'test' }, configurable: true });

type Call = { url: string; ref: string; bytes: number; type: string };
let calls: Call[] = [];
let answer: (call: Call, n: number) => any = () => ({ status: 500 });
(globalThis as any).fetch = async (url: string, init: any) => {
  const u = new URL(String(url), 'https://x.test');
  const call = { url: String(url), ref: u.searchParams.get('ref') || '', bytes: init?.body?.byteLength || 0, type: init?.headers?.['Content-Type'] || '' };
  calls.push(call);
  const a = answer(call, calls.length);
  if (a === 'throw') throw new Error('network');
  return { ok: a.status >= 200 && a.status < 300, status: a.status, json: async () => a.body };
};

const { speech } = await import(SRC + '/lib/speech.ts');
const SR: any = await import(SRC + '/lib/sealReading.ts');
const RS: any = await import(SRC + '/data/riftSeal.ts');
const { LEVELS }: any = await import(SRC + '/data/level1.ts');
const sp: any = speech;
const flush = async () => { for (let i = 0; i < 12; i++) await Promise.resolve(); await new Promise((r) => setImmediate(r)); };
let rngS = 12345; const rand = () => ((rngS = (rngS * 1103515245 + 12345) % 2147483648) / 2147483648);
async function pump(ms: number, level: number) {
  const frames = Math.round(ms / DT);
  for (let f = 0; f < frames; f++) {
    if (proc && proc.onaudioprocess) {
      const a = level * (0.9 + 0.2 * rand());
      const buf = new Float32Array(N); for (let i = 0; i < N; i++) buf[i] = rand() < 0.5 ? -a : a;
      proc.onaudioprocess({ inputBuffer: { getChannelData: () => buf } });
    }
  }
  await flush();
}
const W = (w: string, error = 'None', accuracy = 95, phonemes?: any[]) => ({ w, error, accuracy, phonemes });
const allRight = (ref: string) => ({ status: 200, body: { ok: true, heard: 'secret text', words: (ref.toLowerCase().match(/[a-z]+/g) || []).map((w) => W(w)) } });

let n = 0;
async function ok(name: string, fn: () => any) { await fn(); n++; console.log('PASS ' + name); }

const seal = RS.getRiftSeal(LEVELS['w3-l6']);
const normal: string[] = RS.sealSentences(seal, 'normal');

// ---------- scoring ----------
await ok('a word is right on None, right on an accent-level Mispronunciation (50 and up), missed under 50 or on Omission', () => {
  assert.equal(SR.passageWordOk(W('gate')), true);
  assert.equal(SR.passageWordOk(W('gate', 'Mispronunciation', 50)), true);
  assert.equal(SR.passageWordOk(W('gate', 'Mispronunciation', 49)), false);
  assert.equal(SR.passageWordOk(W('gate', 'Omission', 0)), false);
  assert.equal(SR.passageWordOk(null), false);
});
await ok('vowel check: long i for short i misses; short i heard as long e (accent) passes; pin/pen before n passes', () => {
  const thin = (best: string, score: number) => W('thin', 'None', 94, [{ p: 'θ', score: 90 }, { p: 'ɪ', score, best: [{ p: best, score: 90 }] }, { p: 'n', score: 90 }]);
  assert.equal(SR.passageWordOk(thin('aɪ', 40)), false);
  assert.ok(SR.passageVowelMiss(thin('aɪ', 40)).includes('aɪ'));
  assert.equal(SR.passageWordOk(thin('i', 40)), true);
  assert.equal(SR.passageWordOk(thin('ɛ', 40)), true);
  assert.equal(SR.passageWordOk(thin('aɪ', 85)), true, 'its own score is clearly high');
  const gate = W('gate', 'None', 90, [{ p: 'g', score: 90 }, { p: 'eɪ', score: 20, best: [{ p: 'æ', score: 80 }] }, { p: 't', score: 90 }]);
  assert.equal(SR.passageWordOk(gate), false, 'short a for a_e misses');
});
await ok('markSentence: same count is one to one; extra words are skipped over; a missing word is a skipped miss', () => {
  const ref = ['the', 'pass', 'was', 'safe'];
  assert.deepEqual(SR.markSentence(ref, ref.map((w) => W(w))).map((m: any) => m.ok), [true, true, true, true]);
  const om = SR.markSentence(ref, [W('the'), W('pass', 'Omission', 0), W('was'), W('safe', 'Mispronunciation', 30)]);
  assert.deepEqual(om.map((m: any) => [m.ok, m.skipped]), [[true, false], [false, true], [true, false], [false, false]]);
  const extra = SR.markSentence(ref, [W('the'), W('um'), W('pass'), W('was'), W('safe')]);
  assert.deepEqual(extra.map((m: any) => m.ok), [true, true, true, true]);
  const short = SR.markSentence(ref, [W('the'), W('was'), W('safe')]);
  assert.deepEqual(short.map((m: any) => [m.ok, m.skipped]), [[true, false], [false, true], [true, false], [true, false]]);
  assert.deepEqual(SR.markSentence(ref, []).map((m: any) => m.skipped), [true, true, true, true]);
  assert.deepEqual(SR.markSentence(ref, null).length, 4);
});
await ok('totals: words right, percent, missed list once each, speed; time floor of 0.25 s a word; no voice gives 0', () => {
  const mk = (oks: boolean[], words: string[]) => oks.map((o, i) => ({ w: words[i], ok: o, skipped: false }));
  const t = SR.sealReadTotals([
    { marks: mk([true, true, false, true], ['the', 'pass', 'was', 'safe']), voiceMs: 3000 },
    { marks: mk([true, false, false], ['the', 'was', 'ice']), voiceMs: 3000 },
  ]);
  assert.deepEqual([t.wordsRight, t.wordsTotal, t.percent, t.ms, t.wcpm], [4, 7, 57, 6000, 40]);
  assert.deepEqual(t.missed, ['was', 'ice']);
  assert.equal(SR.sealWcpm(40, 30000), 80);
  assert.equal(SR.sealWcpm(0, 30000), 0); assert.equal(SR.sealWcpm(10, 0), 0);
  const tiny = SR.sealReadTotals([{ marks: mk([true, true, true, true], ['a', 'b', 'c', 'd']), voiceMs: 100 }]);
  assert.deepEqual([tiny.ms, tiny.wcpm], [1000, 240]);
  const unread = SR.sealReadTotals([{ marks: mk([true, true], ['a', 'b']), voiceMs: 2000 }, { marks: SR.unreadSentence(['c', 'd']), voiceMs: 0 }]);
  assert.deepEqual([unread.wordsRight, unread.wordsTotal, unread.ms, unread.wcpm], [2, 4, 2000, 60]);
  assert.equal(SR.sealReadTotals([{ marks: SR.unreadSentence(['c']), voiceMs: 0 }]).wcpm, 0);
});
await ok('the 75% line: 30 of 40 is a full read (90 crystals), 29 of 40 pays the help share (18)', () => {
  const L6 = LEVELS['w3-l6'];
  assert.equal(RS.sealPay(L6, true, RS.sealReadResult(30, 40)), 90);
  assert.equal(RS.sealPay(L6, true, RS.sealReadResult(29, 40)), 18);
});

// ---------- the device store ----------
await ok('store: first read is the baseline; later reads show the change; best only on a faster read; per passage and length', () => {
  store = {};
  assert.equal(SR.getSealRecord('p1', 'normal'), null);
  const a = SR.recordSealRead('p1', 'normal', { wcpm: 62, wordsRight: 36, wordsTotal: 40 });
  assert.deepEqual([a.isFirst, a.isBest, a.change, a.reads, a.baseline.wcpm, a.best.wcpm], [true, false, 0, 1, 62, 62]);
  const b = SR.recordSealRead('p1', 'normal', { wcpm: 70, wordsRight: 38, wordsTotal: 40 });
  assert.deepEqual([b.isFirst, b.isBest, b.change, b.reads, b.baseline.wcpm, b.best.wcpm, b.last.wcpm], [false, true, 8, 2, 62, 70, 70]);
  const c = SR.recordSealRead('p1', 'normal', { wcpm: 58, wordsRight: 35, wordsTotal: 40 });
  assert.deepEqual([c.isBest, c.change, c.best.wcpm, c.last.wcpm, c.reads], [false, -4, 70, 58, 3]);
  const d = SR.recordSealRead('p1', 'normal', { wcpm: 70, wordsRight: 40, wordsTotal: 40 });
  assert.equal(d.isBest, false, 'a tie is not a new best');
  const s = SR.recordSealRead('p1', 'short', { wcpm: 50, wordsRight: 19, wordsTotal: 19 });
  assert.equal(s.isFirst, true);
  assert.equal(SR.getSealRecord('p1', 'normal').reads, 4);
  assert.equal(SR.getAllSealRecords().length, 2);
  assert.deepEqual(SR.getAllSealRecords().map((r: any) => r.passageId + '/' + r.length).sort(), ['p1/normal', 'p1/short']);
});
await ok('store holds numbers only (no words, no text heard, no dates) and survives corrupted or blocked storage', () => {
  const raw = Object.values(store).join('');
  assert.ok(!/[A-Za-z]{2,}/.test(raw.replace(/baseline|best|last|reads|wcpm|wordsRight|wordsTotal|p1|normal|short/g, '')), raw);
  const key = Object.keys(store)[0];
  assert.ok(key.startsWith('rift_runners_gemini_w1l1_v1'));
  store[key] = '{not json';
  assert.equal(SR.getSealRecord('p1', 'normal'), null);
  assert.equal(SR.recordSealRead('p1', 'normal', { wcpm: 44, wordsRight: 30, wordsTotal: 40 }).isFirst, true);
  store[key] = JSON.stringify({ 'p1|normal': { baseline: { wcpm: 'fast' }, best: null, last: 3, reads: 2 }, 'p2|long': [1, 2] });
  assert.deepEqual(SR.getAllSealRecords(), []);
  store[key] = JSON.stringify([1, 2, 3]);
  assert.deepEqual(SR.getAllSealRecords(), []);
  const real = (globalThis as any).localStorage;
  (globalThis as any).localStorage = { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); }, removeItem() { throw new Error('blocked'); } };
  const o = SR.recordSealRead('p1', 'normal', { wcpm: 51, wordsRight: 30, wordsTotal: 40 });
  assert.deepEqual([o.isFirst, o.last.wcpm], [true, 51]);
  SR.clearSealRecords();
  (globalThis as any).localStorage = real;
  SR.recordSealRead('p9', 'long', { wcpm: 51, wordsRight: 30, wordsTotal: 40 });
  SR.clearSealRecords();
  assert.deepEqual(SR.getAllSealRecords(), []);
});

// ---------- the reader ----------
function start(sentences: string[]) {
  const ev: any = { sentences: [] as number[], checking: 0, done: [] as any[] };
  proc = null;
  const reader = SR.startSealRead(sentences, { onSentence: (i: number) => ev.sentences.push(i), onChecking: () => ev.checking++, onDone: (r: any) => ev.done.push(r) });
  return { reader, ev };
}
async function readAll(sentences: string[], reader: any, bg: number, voice: number, speakMs = 2000) {
  await flush();
  await pump(600, bg); // settle: the room is learned, then sentence 0 lights up
  for (let i = 0; i < sentences.length; i++) {
    await pump(400, bg); await pump(speakMs, voice); await pump(700, bg);
    reader.next(); await flush();
  }
  await flush();
}

await ok('Tap only: the mic is never opened, no request is made, the result says tap-only', async () => {
  sp.tapOnly = true; sp.azureOnline = true; micOpens = 0; calls = [];
  assert.equal(SR.canReadSealAloud(), false);
  const { reader, ev } = start(normal);
  await flush(); reader.next(); await flush();
  assert.deepEqual(ev.done, [{ ok: false, why: 'tap-only' }]);
  assert.equal(micOpens, 0); assert.equal(calls.length, 0); assert.equal(liveTracks, 0);
  sp.tapOnly = false;
  assert.equal(SR.canReadSealAloud(), true);
  sp.azureOnline = false; assert.equal(SR.canReadSealAloud(), false); sp.azureOnline = true;
});
await ok('happy path: 5 sentences, one mic stream, one request a sentence in order, 40 of 40, mic released', async () => {
  micOpens = 0; calls = []; answer = (c) => allRight(c.ref);
  const { reader, ev } = start(normal);
  await readAll(normal, reader, 0.002, 0.08);
  assert.equal(micOpens, 1);
  assert.deepEqual(ev.sentences, [0, 1, 2, 3, 4]); assert.equal(ev.checking, 1); assert.equal(ev.done.length, 1);
  const r = ev.done[0];
  assert.equal(r.ok, true);
  assert.deepEqual([r.wordsRight, r.wordsTotal, r.percent, r.missed.length], [40, 40, 100, 0]);
  assert.deepEqual(calls.map((c) => c.ref), normal);
  assert.ok(calls.every((c) => c.url.startsWith('https://rift-runners-speech.jimmaoscott.workers.dev/passage?ref=')), calls[0].url);
  assert.ok(calls.every((c) => /^[A-Za-z0-9 '.,!?;:"\-]+$/.test(c.ref)));
  assert.ok(calls.every((c) => c.type.startsWith('audio/wav')));
  // each clip: 2 s of voice plus 0.3 s lead and 0.4 s tail at 16 kHz 16-bit, well under the worker's 960 KB
  assert.ok(calls.every((c) => c.bytes > 44 + 2.3 * 32000 && c.bytes < 44 + 3.0 * 32000), String(calls.map((c) => c.bytes)));
  assert.ok(Math.abs(r.ms - 10000) < 300, 'reading time is voice only: about 5 x 2 s, got ' + r.ms);
  assert.ok(Math.abs(r.wcpm - 240) <= 8, 'wcpm ' + r.wcpm);
  assert.equal(liveTracks, 0); assert.equal(ctxOpen, 0);
  assert.ok(!JSON.stringify(r).includes('secret text'), 'the text heard is never passed on');
  console.log('   normal passage:', r.wordsRight + '/' + r.wordsTotal, r.ms + ' ms', r.wcpm + ' wcpm', 'clip bytes', calls.map((c) => c.bytes).join(' '));
});
await ok('a slower read with misses: words marked from the answer, missed list, speed from the voiced time', async () => {
  calls = [];
  answer = (c) => { const a = allRight(c.ref); for (const w of a.body.words) { if (w.w === 'shrank') { w.error = 'Mispronunciation'; w.accuracy = 20; } if (w.w === 'ridge') w.error = 'Omission'; } return a; };
  const { reader, ev } = start(normal);
  await readAll(normal, reader, 0.002, 0.08, 5000);
  const r = ev.done[0];
  assert.deepEqual([r.ok, r.wordsRight, r.wordsTotal], [true, 38, 40]);
  assert.deepEqual(r.missed, ['ridge', 'shrank']);
  assert.ok(Math.abs(r.ms - 25000) < 400, String(r.ms));
  assert.ok(Math.abs(r.wcpm - 91) <= 2, String(r.wcpm));
  assert.equal(RS.sealReadResult(r.wordsRight, r.wordsTotal), 'full');
});
await ok('TV on (steady 0.02 noise): the room is learned, so the time still counts voice only', async () => {
  calls = []; answer = (c) => allRight(c.ref);
  const { reader, ev } = start(normal);
  await readAll(normal, reader, 0.02, 0.1);
  const r = ev.done[0];
  assert.equal(r.ok, true);
  assert.ok(Math.abs(r.ms - 10000) < 400, 'got ' + r.ms);
});
await ok('checker busy (429): ok false, why busy, asked once, mic released at once', async () => {
  calls = []; answer = () => ({ status: 429, body: { ok: false } });
  const { reader, ev } = start(normal);
  await flush(); await pump(600, 0.002); await pump(2000, 0.08); await pump(700, 0.002);
  reader.next(); await flush();
  assert.deepEqual(ev.done, [{ ok: false, why: 'busy' }]);
  assert.equal(calls.length, 1); assert.equal(liveTracks, 0); assert.equal(ctxOpen, 0);
  reader.next(); reader.stop(); await flush();
  assert.equal(ev.done.length, 1, 'onDone is called once');
});
await ok('network failure: one more try, then ok false, why offline; a 500 gives why checker; a first failure then success passes', async () => {
  calls = []; answer = () => 'throw';
  let x = start(normal);
  await flush(); await pump(600, 0.002); await pump(2000, 0.08); await pump(700, 0.002); x.reader.next(); await flush();
  assert.deepEqual(x.ev.done, [{ ok: false, why: 'offline' }]); assert.equal(calls.length, 2); assert.equal(liveTracks, 0);
  calls = []; answer = () => ({ status: 502, body: { ok: false } });
  x = start(normal);
  await flush(); await pump(600, 0.002); await pump(2000, 0.08); await pump(700, 0.002); x.reader.next(); await flush();
  assert.deepEqual(x.ev.done, [{ ok: false, why: 'checker' }]); assert.equal(calls.length, 2);
  calls = []; answer = () => ({ status: 404, body: { ok: false, error: 'not-found' } });
  x = start(normal);
  await flush(); await pump(600, 0.002); await pump(2000, 0.08); await pump(700, 0.002); x.reader.next(); await flush();
  assert.deepEqual(x.ev.done, [{ ok: false, why: 'checker' }]);
  calls = []; answer = (c, k) => (k === 1 ? 'throw' : allRight(c.ref));
  x = start(normal);
  await readAll(normal, x.reader, 0.002, 0.08);
  assert.equal(x.ev.done[0].ok, true); assert.equal(calls.length, 6);
});
await ok('stop() in the middle of a read releases the mic, sends nothing more and reports stopped once', async () => {
  calls = []; answer = (c) => allRight(c.ref);
  const { reader, ev } = start(normal);
  await flush(); await pump(600, 0.002); await pump(2000, 0.08); await pump(700, 0.002); reader.next(); await flush();
  await pump(1000, 0.08);
  assert.equal(liveTracks, 1);
  reader.stop(); await flush();
  assert.deepEqual(ev.done, [{ ok: false, why: 'stopped' }]);
  assert.equal(liveTracks, 0); assert.equal(ctxOpen, 0);
  const before = calls.length;
  reader.next(); await pump(1000, 0.08); await flush();
  assert.equal(calls.length, before); assert.equal(ev.done.length, 1);
});
await ok('stop() before the mic answers: the late stream is closed', async () => {
  const { reader, ev } = start(normal);
  reader.stop(); await flush();
  assert.deepEqual(ev.done, [{ ok: false, why: 'stopped' }]); assert.equal(liveTracks, 0);
});
await ok('mic blocked: why mic-blocked; nobody speaks: why quiet and no request', async () => {
  micBlocked = true; let x = start(normal); await flush();
  assert.deepEqual(x.ev.done, [{ ok: false, why: 'mic-blocked' }]); micBlocked = false;
  calls = []; x = start(normal);
  await flush(); await pump(600, 0.002);
  for (let i = 0; i < normal.length; i++) { await pump(800, 0.002); x.reader.next(); await flush(); }
  assert.deepEqual(x.ev.done, [{ ok: false, why: 'quiet' }]); assert.equal(calls.length, 0); assert.equal(liveTracks, 0);
});
await ok('a skipped sentence (Next with no voice) counts as missed words; the rest still scores', async () => {
  calls = []; answer = (c) => allRight(c.ref);
  const { reader, ev } = start(normal);
  await flush(); await pump(600, 0.002);
  for (let i = 0; i < normal.length; i++) { if (i === 4) { await pump(500, 0.002); } else { await pump(300, 0.002); await pump(2000, 0.08); await pump(500, 0.002); } reader.next(); await flush(); }
  await flush();
  const r = ev.done[0];
  assert.deepEqual([r.ok, r.wordsRight, r.wordsTotal, calls.length], [true, 36, 40, 4]);
  assert.deepEqual(r.missed, ['the', 'pass', 'was', 'safe']);
});
await ok('a very long sentence recording is cut under the checker\'s 30 second limit; a long wait before reading keeps no audio', async () => {
  calls = []; answer = (c) => allRight(c.ref);
  const one = [normal[0]];
  const { reader, ev } = start(one);
  await flush(); await pump(600, 0.002);
  await pump(20000, 0.002); // the student waits 20 s before reading
  await pump(40000, 0.08); reader.next(); await flush(); await flush();
  assert.equal(ev.done[0].ok, true);
  assert.ok(calls[0].bytes <= 960 * 1024 && calls[0].bytes > 27 * 32000, String(calls[0].bytes));
});
console.log(n + ' of ' + n + ' passed');
process.exit(0);
