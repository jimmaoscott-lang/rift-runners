// W7-L4 (Dec 24): scores the saved checker replies with a Studio copy's own mic code. Usage, from a Studio copy with S-415:
//   tsx score.mts results.jsonl [V=1 every line that is not as wished] [ES=1 Spanish voice fit] [GRACE=1 easier mic]
// credit = pass, or a Sound check (the student still picks by sound). ok 1: a right reading. ok 0: a wrong one. ok 2: either.
import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts'), P: any = await import(process.cwd() + '/src/data/partWords.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const pat = (w: string) => { const i = P.PART_WORDS[w]; return i.root ? 'roots' : i.end === 'cher' ? 'ture' : i.end === 'able' ? 'able' : 'tion_sion'; };
const by: Record<string, any> = {}; const tot: any = { 0: {}, 1: {}, 2: {} };
for (const r of rows) {
  if (process.env.VOICES && !process.env.VOICES.split(',').includes(r.voice)) continue;
  const s = S.scoreAzureWord(r.json, r.target, false, { pattern: pat(r.target), spanishL1: Boolean(process.env.ES), grace: Boolean(process.env.GRACE), profile: null });
  const k = s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : 'miss';
  tot[r.ok][k] = (tot[r.ok][k] || 0) + 1;
  const b = (by[`${r.target} said "${r.said}" ok ${r.ok}`] ||= { ok: r.ok, pass: 0, check: 0, miss: 0, notes: [] }); b[k]++; b.notes.push(`${r.voice} ${k} ${s.note}`);
}
console.log('right readings', JSON.stringify(tot[1]), ' wrong readings', JSON.stringify(tot[0]), ' either', JSON.stringify(tot[2]));
for (const [k, b] of Object.entries(by)) if ((b.ok === 1 && b.check + b.miss) || (b.ok === 0 && b.pass > 0)) { console.log(k, `pass ${b.pass} check ${b.check} miss ${b.miss}`); if (process.env.V) for (const x of b.notes) if (b.ok === 1 ? !/^\S+ pass /.test(x) : /^\S+ pass /.test(x)) console.log('    ', x); }
if (process.env.ALL) for (const [k, b] of Object.entries(by)) console.log(k, `pass ${b.pass} check ${b.check} miss ${b.miss}`);
