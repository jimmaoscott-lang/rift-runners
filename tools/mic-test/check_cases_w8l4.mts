// Blackout Hollow cases for check_page.py, from the saved robot voice replies. Usage: STUDIO=<Studio folder> <Studio>/node_modules/.bin/tsx check_cases_w8l4.mts OUT.json
import * as fs from 'node:fs'; import * as path from 'node:path'; import { fileURLToPath } from 'node:url';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.env.STUDIO + '/src/lib/speech.ts');
const rows = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../robot-voice-test/w8l4/replies-w8l4.jsonl'), 'utf8').trim().split('\n').map((l) => JSON.parse(l)).filter((r) => r.json?.status === 'Success');
const verdict = (r: any) => { const s = S.scoreAzureWord(r.json, r.target, false, { pattern: r.pattern, spanishL1: false, grace: false, profile: null }); return s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : 'miss'; };
const out: any[] = [];
for (const [w, ok, v] of [['construct', 1, 'pass'], ['communicate', 1, 'pass'], ['telepathy', 1, 'pass'], ['photocopies', 1, 'pass'], ['subtotal', 1, 'pass'], ['graphed', 1, 'pass'], ['imprint', 0, 'miss'], ['inhabit', 0, 'miss'], ['explore', 0, 'miss']] as any) {
  const r = rows.find((x) => x.target === w && x.ok === ok && verdict(x) === v); if (!r) { console.log('none', w, ok, v); continue; }
  console.log(w, '| said', r.said, '| expect', v); out.push([w, r.said, r.json]);
}
fs.writeFileSync(process.argv[2], JSON.stringify(out));
