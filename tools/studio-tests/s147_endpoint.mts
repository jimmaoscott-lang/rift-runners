// S-147 test: drives the game's real SpeechVerifier (src/lib/speech.ts) with a fake mic and a virtual clock.
// Usage: SRC=/path/to/studio/src tsx s147_endpoint.mts   -> prints JSON lines, one per scenario.
const SRC = process.env.SRC!;
const RATE = 48000, N = 1024, DT = (N / RATE) * 1000;
let now = 0;
type T = { at: number; fn: () => void; id: number };
let timers: T[] = []; let tid = 1;
const setT = (fn: any, ms = 0) => { const id = tid++; timers.push({ at: now + (ms || 0), fn, id }); return id; };
const clrT = (id: any) => { timers = timers.filter((t) => t.id !== id); };
Object.defineProperty(globalThis.performance, 'now', { value: () => now, configurable: true });
let proc: any = null;
const fakeCtx = class {
  sampleRate = RATE; state = 'running'; destination = {};
  createMediaStreamSource() { return { connect() {}, disconnect() {} }; }
  createScriptProcessor() { proc = { connect() {}, disconnect() {}, onaudioprocess: null }; return proc; }
  createGain() { return { gain: { value: 1 }, connect() {}, disconnect() {} }; }
  resume() { return Promise.resolve(); } close() { return Promise.resolve(); }
};
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = v; }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = { AudioContext: fakeCtx, setTimeout: setT, clearTimeout: clrT, location: { hostname: 'jimmaoscott-lang.github.io', pathname: '/rift-runners-studio/' }, localStorage: (globalThis as any).localStorage, addEventListener() {}, removeEventListener() {} };
(globalThis as any).setTimeout = setT; (globalThis as any).clearTimeout = clrT;
const track = { readyState: 'live', stop() {} };
Object.defineProperty(globalThis, 'navigator', { value: { mediaDevices: { getUserMedia: async () => ({ getAudioTracks: () => [track], getTracks: () => [track] }) }, userAgent: 'test' }, configurable: true });
let submittedAt = -1; let lineAtListen = -1;
(globalThis as any).fetch = async (url: string) => { if (String(url).includes('/check')) submittedAt = now; return { ok: false, status: 500, json: async () => ({}) }; };

const { speech } = await import(SRC + '/lib/speech.ts');
const sp: any = speech; sp.azureOnline = true; sp.tapOnly = false; 
const flush = async () => { for (let i = 0; i < 6; i++) await Promise.resolve(); };
let rng = 12345; const rand = () => ((rng = (rng * 1103515245 + 12345) % 2147483648) / 2147483648);

async function pump(ms: number, level: (t: number) => number, t0: number) {
  const end = now + ms;
  while (now < end) {
    now += DT;
    const due = timers.filter((t) => t.at <= now).sort((a, b) => a.at - b.at);
    timers = timers.filter((t) => t.at > now);
    for (const t of due) t.fn();
    await flush();
    if (lineAtListen < 0 && sp.activeFrameHandler) lineAtListen = sp.noiseFloor ? sp.noiseFloor.voiceThreshold() : 0.013;
    if (proc && proc.onaudioprocess) {
      const a = level(now - t0) * (0.85 + 0.3 * rand());
      const buf = new Float32Array(N); for (let i = 0; i < N; i++) buf[i] = rand() < 0.5 ? -a : a;
      proc.onaudioprocess({ inputBuffer: { getChannelData: () => buf } });
    }
    await flush();
  }
}
const word = { w: 'scrape', kind: 'word', pattern: 'a_e' };
// level(t): background plus speech segments [start, end, level] (ms after Say It)
const mk = (bg: number, segs: [number, number, number][], bursts: [number, number, number][] = []) => (t: number) => {
  let v = bg; for (const [s, e, l] of segs) if (t >= s && t < e) v = Math.sqrt(v * v + l * l);
  for (const [s, e, l] of bursts) if (t >= s && t < e) v = Math.sqrt(v * v + l * l); return v; };

async function scenario(name: string, bg: number, idleMs: number, segs: [number, number, number][], warmFirst = true, bursts: any[] = [], idleBursts: [number, number, number][] = []) {
  sp.releaseMicStream(); proc = null; timers = []; sp.azureFailures = 0; sp.azureCooldownUntil = 0; sp.busy = false;
  if (warmFirst) { // word 1 opens the mic (a quick read in this room), then the student waits between words
    submittedAt = -1; const t0 = now; const p = speech.listen(word); await pump(5000, mk(bg, [[200, 700, 0.1]]), t0); await p.catch(() => {});
    const ti = now; await pump(idleMs, mk(bg, [], idleBursts), ti);
  }
  sp.azureFailures = 0; sp.azureCooldownUntil = 0; lineAtListen = -1;
  submittedAt = -1; const t0 = now; const p = speech.listen(word);
  await pump(6000, mk(bg, segs, bursts), t0); const r: any = await p.catch((e: any) => ({ outcome: 'err ' + e }));
  const lastSpeech = Math.max(...segs.map((s) => s[1]));
  console.log(JSON.stringify({ name, submitMs: submittedAt < 0 ? null : Math.round(submittedAt - t0), afterSpeechEnd: submittedAt < 0 ? null : Math.round(submittedAt - t0 - lastSpeech), line: +lineAtListen.toFixed(4), outcome: r.outcome }));
}
await scenario('A quiet room, normal read', 0.002, 3000, [[300, 900, 0.08]]);
await scenario('B quiet room, soft reader (0.02)', 0.002, 3000, [[300, 900, 0.02]]);
await scenario('C quiet room, pause 500 ms mid word', 0.002, 3000, [[300, 600, 0.08], [1100, 1500, 0.08]]);
await scenario('D TV (0.02), normal read', 0.02, 3000, [[300, 900, 0.08]]);
await scenario('E TV (0.02), slow starter (2.5 s)', 0.02, 3000, [[2500, 3100, 0.08]]);
await scenario('F TV (0.02), pause 500 ms mid word', 0.02, 3000, [[300, 600, 0.08], [1100, 1500, 0.08]]);
await scenario('G TV (0.02), soft reader (0.03)', 0.02, 3000, [[300, 900, 0.03]]);
await scenario('H loud room (0.03), normal read', 0.03, 3000, [[300, 900, 0.1]]);
await scenario('I TV (0.02), first word after the mic opens', 0.02, 0, [[300, 900, 0.08]], false);
await scenario('J TV (0.02), only 0.2 s idle before the word', 0.02, 200, [[300, 900, 0.08]]);
await scenario('K TV (0.02), 1 s game sound during idle', 0.02, 3000, [[300, 900, 0.08]], true, [], [[1000, 2000, 0.08]]);
await scenario('L TV with loud bursts after the word', 0.02, 3000, [[300, 900, 0.08]], true, [[1100, 1300, 0.04], [1700, 1900, 0.04]]);
await scenario('M quiet room, stretched final s (0.015 for 700 ms)', 0.002, 3000, [[300, 800, 0.08], [800, 1500, 0.015]]);
process.exit(0);
