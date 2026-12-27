// Does the speech checker take every game word? Two gates look at a word before anything listens: the live checker (worker/speech-worker.js,
// used by the published site) and AI Studio's preview server (server.ts in the Studio). Test 194 fixed the first and missed the second (Test 214).
// Run from the Studio root after every Words batch: node_modules/.bin/tsx <this file>     Exit 1 if a gate refuses a word.
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem() {}, removeItem() {} }; (globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L: any = await import(process.cwd() + '/src/data/level1.ts'); const all = new Set<string>();
for (const l of Object.values<any>(L.LEVELS)) for (const e of [...(l.realWords || []), ...(l.runes || [])]) all.add((e.azureRef || e.w).toLowerCase());
let bad = 0;
for (const [name, f] of [['live checker', new URL('../../worker/speech-worker.js', import.meta.url).pathname], ['AI Studio preview server', process.cwd() + '/server.ts']]) {
  const m = fs.readFileSync(f, 'utf8').match(/\/(\^\[a-z\]\{\d+,\d+\}\$)\/\.test\(ref\)/); if (!m) { console.log('FAIL', name, 'no word rule found'); bad++; continue; }
  const no = [...all].filter((w) => !new RegExp(m[1]).test(w)); if (no.length) bad++; console.log(no.length ? 'FAIL' : 'PASS', name, m[1], `${all.size} words`, no.length ? 'refused: ' + no.join(', ') : ''); }
process.exit(bad ? 1 : 0);
