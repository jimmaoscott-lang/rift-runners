// S-478: every saved checker reply of older robot tests, scored by two Studio copies. 0 different means the older words' mic is untouched.
// Usage from any Studio copy: tsx replay.mts STUDIO_A STUDIO_B tools/robot-voice-test
import * as fs from 'node:fs'; import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem() {}, removeItem() {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const [a, b, dir] = process.argv.slice(2);
const A: any = await import(path.resolve(a, 'src/lib/speech.ts')), B: any = await import(path.resolve(b, 'src/lib/speech.ts'));
let n = 0, diff = 0;
const walk = (d: string): string[] => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : /\.jsonl$/.test(e.name) ? [path.join(d, e.name)] : []));
for (const f of walk(dir)) if (!/w8l3|phrases|sentences/.test(f)) for (const l of fs.readFileSync(f, 'utf8').trim().split('\n')) {
  let r: any; try { r = JSON.parse(l); } catch { continue; }
  const json = r.json || r.res; if (!json?.word || !r.target) continue;
  for (const spanishL1 of [false, true]) { const o = { pattern: r.pattern, spanishL1, grace: false, profile: null }; const run = (S: any) => { try { return JSON.stringify(S.scoreAzureWord(json, r.target, false, o)); } catch (e) { return 'ERR ' + e; } }; n++; if (run(A) !== run(B)) diff++; }
}
console.log(n, 'readings scored,', diff, 'different');
