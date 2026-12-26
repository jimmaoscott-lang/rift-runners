// Rift Edge cases for check_page.py, from the saved robot voice replies. Usage: STUDIO=<Studio folder> <Studio>/node_modules/.bin/tsx check_cases_w8l1.mts OUT.json
import * as fs from 'node:fs'; import * as path from 'node:path'; import { fileURLToPath } from 'node:url';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.env.STUDIO + '/src/lib/speech.ts');
const rows = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../robot-voice-test/w8l1/replies-w8l1.jsonl'), 'utf8').trim().split('\n').map((l) => JSON.parse(l)).filter((r) => r.json?.status === 'Success');
const verdict = (r: any) => { const s = S.scoreAzureWord(r.json, r.target, false, { pattern: r.pattern, spanishL1: false, grace: false, profile: null }); return s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : 'miss'; };
const out: any[] = [];
for (const [w, ok, v] of [['connect', 1, 'pass'], ['submarine', 1, 'pass'], ['interrupt', 1, 'pass'], ['import', 3, 'check'], ['transport', 3, 'check'], ['import', 0, 'miss'], ['exhale', 0, 'miss']] as any) {
  const r = rows.find((x) => x.target === w && x.ok === ok && verdict(x) === v); if (!r) { console.log('none', w, ok, v); continue; }
  console.log(w, '| said', r.said, '| expect', v); out.push([w, r.said, r.json]);
}
fs.writeFileSync(process.argv[2], JSON.stringify(out));
