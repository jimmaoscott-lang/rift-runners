// Scores replies-choices.jsonl with the Studio's own rules. Run with tsx from a Studio copy: tsx score.mts replies-choices.jsonl
import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const by: any = {};
for (const r of rows) {
  const b = (by[r.target] ||= { level: r.level, target: r.target, ipa: '', own: null, opts: [] });
  if (r.noclip) { if (r.ok) b.own = { noclip: true }; else b.opts.push({ said: r.said, noclip: true }); continue; }
  const s = S.scoreAzureWord(r.json, r.target, true, { pattern: r.pattern, spanishL1: false, profile: null });
  const o = { said: r.said, ipa: r.ipa, pass: s.outcome === 'match', acc: Math.round(r.json.word?.accuracy ?? -1), low: Math.min(...r.json.word.phonemes.map((q: any) => Math.round(q.score))), ph: r.json.word.phonemes.map((q: any) => q.p + Math.round(q.score)).join(' ') };
  if (r.ok) { b.own = o; b.ipa = r.ipa; } else b.opts.push(o);
}
fs.writeFileSync('choices-scored.json', JSON.stringify(Object.values(by), null, 1));
let n = 0;
for (const b of Object.values(by) as any[]) {
  if (!b.own || b.own.noclip) continue;
  const bad = b.opts.filter((o: any) => !o.noclip && (o.pass || o.acc >= b.own.acc - 8));
  if (bad.length || !b.own.pass) { n++; console.log(`${b.level} ${b.target} /${b.ipa}/ own clip ${b.own.pass ? 'pass' : 'MISS'} ${b.own.acc} | ` + b.opts.map((o: any) => `${o.said} /${o.ipa}/ ${o.pass ? 'ACCEPTED' : 'refused'} ${o.acc} low ${o.low}`).join(' | ')); }
}
console.log(n, 'words flagged of', Object.keys(by).length);
