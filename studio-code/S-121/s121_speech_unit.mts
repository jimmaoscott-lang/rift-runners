// S-121 unit check of the speech object, no browser. Usage (from the Studio clone, after npm install):
//   node_modules/.bin/tsx /path/to/s121_speech_unit.mts /path/to/studio/src/lib/speech.ts
// The setting is OFF by default; the flag inside the speech object still starts true as a safe start, and App sets it
// to the saved value at startup (before the same initAzure call as before). Shows that in tap only mode nothing reaches fetch, getUserMedia or SpeechRecognition, even by the back door
// (calling the private ensureWarmPipeline directly), and that turning it off brings the health check back.
const [, , speechPath] = process.argv;
const calls = { fetch: [] as string[], gum: 0, rec: 0 };
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
Object.defineProperty(globalThis, 'navigator', { configurable: true, value: { mediaDevices: { getUserMedia: async () => { calls.gum++; throw new Error('should not run'); } } } });
(globalThis as any).window = Object.assign(globalThis, {
  location: { hostname: 'x.github.io', pathname: '/' },
  AudioContext: function () {},
  SpeechRecognition: function () { calls.rec++; },
  setTimeout, clearTimeout,
});
(globalThis as any).fetch = async (u: string) => { calls.fetch.push(String(u)); return { ok: true, json: async () => ({ ok: true, region: 'test' }) }; };
const { speech } = (await import(speechPath)) as any;
let bad = 0;
const t = (name: string, ok: boolean, d = '') => { if (!ok) bad++; console.log((ok ? 'PASS ' : 'FAIL ') + name + (d ? `  [${d}]` : '')); };

t('safe start: the flag is true before App reads the saved setting', speech.isTapOnly() === true);
t('engine() is off', speech.engine() === 'off');
t('canCheck is false', speech.canCheck({ w: 'sun', kind: 'real' } as any) === false);
const ok1 = await speech.initAzure();
t('initAzure returns false and makes no fetch', ok1 === false && calls.fetch.length === 0 && speech.azureChecked === true && speech.azureOnline === false, JSON.stringify(calls));
const r = await speech.listen({ w: 'sun', kind: 'real' } as any);
t('listen returns outcome down, engine off', r.outcome === 'down' && r.engine === 'off', JSON.stringify(r));
let threw = '';
try { await (speech as any).ensureWarmPipeline(); } catch (e: any) { threw = e.message; }
t('ensureWarmPipeline (back door) throws Tap only mode and never calls getUserMedia', threw === 'Tap only mode' && calls.gum === 0, threw);
t('micBlockedReason is not set by that error (not sticky)', speech.micBlockedReason === null);
t('no SpeechRecognition constructed', calls.rec === 0);

speech.setTapOnly(false);
t('setTapOnly(false) makes no request by itself', calls.fetch.length === 0 && speech.isTapOnly() === false);
const ok2 = await speech.initAzure();
t('startup with the setting OFF (App: setTapOnly(false) then initAzure): the health request is made, as in the unpatched build', ok2 === true && calls.fetch.length === 1 && calls.fetch[0].endsWith('/health'), JSON.stringify(calls.fetch));
t('after OFF: engine() is azure', speech.engine() === 'azure');
speech.setTapOnly(true);
t('setTapOnly(true) at once: engine off, azure forgotten', speech.engine() === 'off' && speech.azureOnline === false && speech.busy === false);
const n = calls.fetch.length;
await speech.initAzure(); await speech.listen({ w: 'sun', kind: 'real' } as any);
t('ON again: no further fetch', calls.fetch.length === n && calls.gum === 0 && calls.rec === 0);
console.log(bad ? `${bad} FAILED` : 'all passed');
process.exit(bad ? 1 : 0);
