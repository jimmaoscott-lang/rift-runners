// S-463 test harness (Claude's, not copied into the Studio): a pretend browser mic for startSealRead and the Forge's speech code.
// Sound is pushed in 1024-sample frames at 48 kHz. Timers run 50 times faster than the clock, so a 10 second wait takes 0.2 seconds.
import * as path from 'node:path';
const realSetTimeout = globalThis.setTimeout;
export const SPEED = Number(process.env.SPEED || 50);
const store: Record<string, string> = {};
export interface Env { S: any; SR: any; PC: any; PH: any; mic: Mic; posts: Array<{ url: string; wav: ArrayBuffer }>; }
export class Mic {
  procs: any[] = []; asks = 0; streams: any[] = []; hold: Array<(s: any) => void> = []; stallFirst = 0;
  getUserMedia = () => { this.asks++; const tr = { readyState: 'live', stop() { this.readyState = 'ended'; } };
    const s = { tr, getTracks: () => [tr], getAudioTracks: () => [tr] };
    return new Promise((res) => { if (this.asks <= this.stallFirst) this.hold.push(() => { this.streams.push(s); res(s); }); else { this.streams.push(s); res(s); } }); };
  live() { return this.streams.filter((s) => s.tr.readyState === 'live').length; }
  push(frame: Float32Array) { for (const p of this.procs) if (p.on && p.onaudioprocess) p.onaudioprocess({ inputBuffer: { getChannelData: () => frame } }); }
}
export const tick = (ms = 0) => new Promise<void>((r) => realSetTimeout(r, ms));
export async function load(root: string, real: boolean): Promise<Env> {
  const mic = new Mic(); const posts: Env['posts'] = [];
  const g: any = globalThis;
  g.localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
  g.window = g; g.location = { hostname: 'x.github.io', pathname: '/', search: '', href: 'https://x.github.io/' };
  g.setTimeout = ((fn: any, ms = 0, ...a: any[]) => realSetTimeout(fn, ms / SPEED, ...a)) as any;
  Object.defineProperty(g, 'navigator', { value: { mediaDevices: { getUserMedia: () => g.__mic.getUserMedia() } }, configurable: true });
  g.__mic = mic;
  g.AudioContext = class { sampleRate = 48000; state = 'running'; destination = {};
    createMediaStreamSource() { return { connect() {}, disconnect() {} }; }
    createScriptProcessor() { const p: any = { on: true, onaudioprocess: null, connect() {}, disconnect() { p.on = false; } }; g.__mic.procs.push(p); return p; }
    createGain() { return { gain: { value: 1 }, connect() {}, disconnect() {} }; }
    resume() { return Promise.resolve(); } close() { this.state = 'closed'; return Promise.resolve(); } };
  const realFetch = g.__realFetch || (g.__realFetch = g.fetch);
  g.fetch = async (url: string, o: any) => {
    if (!String(url).includes('/passage')) return realFetch(url, o);
    g.__posts.push({ url: String(url), wav: o.body });
    if (g.__delay) await tick(g.__delay);
    if (!g.__real) return new Response(JSON.stringify({ ok: true, words: [] }), { status: 200 });
    for (let a = 0; ; a++) { const r = await realFetch(url, { method: 'POST', headers: { 'Content-Type': 'audio/wav', Origin: 'https://jimmaoscott-lang.github.io' }, body: o.body });
      if (r.status === 200 || a >= 4) return r; await tick(3000 * (a + 1)); }
  };
  g.__posts = posts; g.__real = real;
  const imp = (f: string) => import(path.join(root, f)) as Promise<any>;
  const S = await imp('src/lib/speech.ts'), SR = await imp('src/lib/sealReading.ts'), PC = await imp('src/lib/phraseCard.ts'), PH = await imp('src/data/phrases.ts');
  S.speech.setTapOnly(false); S.speech.azureOnline = true;
  return { S, SR, PC, PH, mic, posts };
}
export function frames(x: Float32Array): Float32Array[] { const out: Float32Array[] = []; for (let i = 0; i + 1024 <= x.length; i += 1024) out.push(x.slice(i, i + 1024)); return out; }
export const rmsOf = (f: Float32Array) => { let s = 0; for (let i = 0; i < f.length; i++) s += f[i] * f[i]; return Math.sqrt(s / f.length); };
