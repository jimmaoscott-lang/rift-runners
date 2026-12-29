// Scores the saved answers with a Studio copy's own mic code (S-535 in). From the Studio copy: tsx score.mts replies.jsonl [V=1 for each odd line]
import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const { SCAN_WORDS }: any = await import(process.cwd() + '/src/lib/riftScan.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l)).filter((r) => r.group !== 'story4');
const tot: any = {}, by: any = {};
for (const r of rows) {
  const w = r.pattern ? { pattern: r.pattern, entry: { vowelSound: r.vs || undefined } } : SCAN_WORDS.find((x: any) => x.entry.w === r.target); if (!w || r.json.status !== 'Success') { tot.none = (tot.none || 0) + 1; continue; }
  const s = S.scoreAzureWord(r.json, r.target, false, { pattern: w.pattern, vowelSound: w.entry.vowelSound, spanishL1: Boolean(process.env.ES), profile: null });
  const k = s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : 'miss';
  (tot[r.ok] ||= { pass: 0, check: 0, miss: 0 })[k]++;
  const b = (by[`${r.target} said "${r.said}"`] ||= { ok: r.ok, pass: 0, check: 0, miss: 0, n: [] }); b[k]++;
  b.n.push(`${r.voice} ${k} ${s.note} :: ${r.json.word.phonemes.map((q: any) => q.p + Math.round(q.score) + (q.best?.[0] && q.best[0].p !== q.p ? '>' + q.best[0].p + Math.round(q.best[0].score) : '')).join(' ')}`);
}
console.log('right', JSON.stringify(tot[1]), 'wrong', JSON.stringify(tot[0]), 'no answer', tot.none || 0);
if (process.env.ALL) for (const [k, b] of Object.entries<any>(by).sort((a: any, b: any) => b[1].pass - a[1].pass)) console.log(b.pass, b.check, b.miss, k, 'missed by', b.n.filter((x: string) => / miss /.test(x)).map((x: string) => x.split(' ')[0].slice(3)).join(' '));
else for (const [k, b] of Object.entries<any>(by)) if (b.ok ? b.miss + b.check > 1 : b.pass + b.check > 1) { console.log(b.ok ? 'REFUSED' : 'ACCEPTED', k, `pass ${b.pass} check ${b.check} miss ${b.miss}`); if (process.env.V) for (const x of b.n) console.log('    ', x); }
