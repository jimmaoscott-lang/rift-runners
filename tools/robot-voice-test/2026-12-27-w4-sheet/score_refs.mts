import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const by: any = {};
for (const r of rows) {
  if (r.json?.status !== 'Success') { console.log('no answer', r.target, r.ref, r.voice); continue; }
  const s = S.scoreAzureWord(r.json, r.target, r.rune, { pattern: r.pattern, spanishL1: false, vowelSound: r.vowelSound || undefined, profile: null });
  const k = s.outcome === 'match' ? 'pass' : 'miss';
  const e = r.json.word.phonemes.map((q: any) => q.p).join(' ');
  const b = (by[`${r.target} said "${r.said}" ref ${r.ref}`] ||= { pass: 0, miss: 0, exp: {}, notes: [] });
  b[k]++; b.exp[e] = (b.exp[e] || 0) + 1; if (k === 'miss' && process.env.V) b.notes.push(`${r.voice} ${s.note}`);
}
for (const [w, b] of Object.entries(by) as any) { if (process.env.ONLY && b.miss < +process.env.ONLY && Object.keys(b.exp).length < 2) continue; console.log(`${w}: pass ${b.pass} miss ${b.miss} expects ${JSON.stringify(b.exp)}`); for (const n of b.notes) console.log('     ', n); }
