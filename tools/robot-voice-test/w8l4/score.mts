// W8-L2 (Dec 26): scores the saved checker replies with a Studio copy's own mic code. Usage, from a Studio copy with S-465:
//   tsx score.mts replies.jsonl   (env: V=1 every line that is not as wished, ES=1 Spanish voice fit, GRACE=1 easier mic, RULES=1 a
//   table by kind of reading, VOICES=rms,slt)
// ok 1: a right reading. ok 0: a wrong one. ok 2: every part in its clear form. ok 3: the first part left off. Both should be a Sound check or pass. A Sound check is a fair answer
// for a wrong reading too (the student still picks by sound).
import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const by: Record<string, any> = {}, tot: any = {}, rule: any = {};
for (const r of rows) {
  if (process.env.VOICES && !process.env.VOICES.split(',').includes(r.voice)) continue;
  if (r.json?.status !== 'Success') { tot.noanswer = (tot.noanswer || 0) + 1; continue; }
  const s = S.scoreAzureWord(r.json, r.target, false, { pattern: r.pattern, spanishL1: Boolean(process.env.ES), grace: Boolean(process.env.GRACE), profile: null });
  const k = s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : 'miss';
  for (const [o, n] of [[tot, r.ok], [rule, `${r.ok} ${r.rule}`]] as any) { o[n] ||= { pass: 0, check: 0, miss: 0 }; o[n][k]++; }
  const b = (by[`${r.target} said "${r.said}" (${r.rule}) ok ${r.ok}`] ||= { ok: r.ok, pass: 0, check: 0, miss: 0, notes: [] }); b[k]++; b.notes.push(`${r.voice} ${k} ${s.note} :: ${r.json.word.phonemes.map((q: any) => q.p + Math.round(q.score) + (q.best?.[0] && q.best[0].p !== q.p ? '>' + q.best[0].p + Math.round(q.best[0].score) : '')).join(' ')}`);
}
console.log('right', JSON.stringify(tot[1]), ' wrong', JSON.stringify(tot[0]), ' prefix left off', JSON.stringify(tot[3]), ' no answer', tot.noanswer || 0);
if (process.env.RULES) for (const [k, v] of Object.entries(rule).sort()) console.log('  ', k, JSON.stringify(v));
const odd = (b: any, l: string) => (b.ok === 1 ? !/^\S+ pass /.test(l) : b.ok === 0 ? /^\S+ pass /.test(l) : !/^\S+ check /.test(l));
for (const [k, b] of Object.entries(by)) if (b.notes.some((l: string) => odd(b, l))) { if (process.env.V) { console.log(k, `pass ${b.pass} check ${b.check} miss ${b.miss}`); for (const x of b.notes) if (odd(b, x)) console.log('    ', x); } }
