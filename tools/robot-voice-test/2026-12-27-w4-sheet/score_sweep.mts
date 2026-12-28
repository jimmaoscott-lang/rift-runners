import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const by: any = {};
for (const r of rows) {
  if (r.json?.status !== 'Success') continue;
  const s = S.scoreAzureWord(r.json, r.target, true, { pattern: r.pattern, spanishL1: false, vowelSound: r.vowelSound || undefined, profile: null });
  const b = (by[r.target] ||= { ref: r.ref, ipa: r.ipa, pattern: r.pattern, pass: 0, miss: 0, exp: {}, notes: [] });
  const e = r.json.word.phonemes.map((q: any) => q.p).join('');
  b[s.outcome === 'match' ? 'pass' : 'miss']++; b.exp[e] = (b.exp[e] || 0) + 1; if (s.outcome !== 'match') b.notes.push(r.voice + ' ' + s.note);
}
fs.writeFileSync(process.argv[3], JSON.stringify(by, null, 1));
