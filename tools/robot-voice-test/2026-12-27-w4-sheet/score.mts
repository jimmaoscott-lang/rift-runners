import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const by: any = {};
for (const r of rows) {
  if (r.json?.status !== 'Success') continue;
  const s = S.scoreAzureWord(r.json, r.target, r.rune, { pattern: r.pattern, spanishL1: false, vowelSound: r.vowelSound || undefined, profile: null });
  const k = s.outcome === 'match' ? 'pass' : 'miss';
  const b = (by[r.target] ||= { pass: 0, miss: 0, notes: [], exp: r.json.word.phonemes.map((q: any) => q.p).join(' '), ref: r.ref, missed: r.missed });
  b[k]++; if (k === 'miss' || process.env.V) b.notes.push(`${r.voice} ${k} ${s.note} :: acc ${Math.round(r.json.word.accuracy ?? -1)} ` + r.json.word.phonemes.map((q: any) => q.p + Math.round(q.score) + (q.best?.[0] && q.best[0].p !== q.p ? '>' + q.best[0].p : '')).join(' '));
}
for (const [w, b] of Object.entries(by) as any) { console.log(`${w} (ref ${b.ref}, expects ${b.exp}; his misses ${b.missed}) pass ${b.pass} miss ${b.miss}`); for (const n of b.notes) console.log('     ', n); }
