// Every saved checker answer through the mic code of two Studio copies: the verdict and note must be the same, in three modes.
// Usage (Studio tsx): mic_same.mts OLD_STUDIO NEW_STUDIO files...   (mic-fixtures/*.json and tools/robot-voice-test/**/repl*.jsonl)
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const [o, n, ...files] = process.argv.slice(2);
const A: any = await import(o + '/src/lib/speech.ts'), B: any = await import(n + '/src/lib/speech.ts');
let lines = 0, diff = 0;
for (const f of files) {
  const t = fs.readFileSync(f, 'utf8');
  const rows = f.endsWith('l') ? t.trim().split('\n').map((l) => JSON.parse(l)).map((r) => [r.json, r.target || r.ref, r.kind === 'rune', r.pattern]) : JSON.parse(t).tries.filter((r: any) => r.azure?.body).map((r: any) => [r.azure.body, r.word, r.kind === 'rune', r.pattern]);
  for (const [j, w, rune, pattern] of rows) { lines++;
    for (const m of [{}, { grace: true }, { spanishL1: true }]) { const x = { pattern, profile: null, grace: false, spanishL1: false, ...m }; if (JSON.stringify(A.scoreAzureWord(j, w, rune, x)) !== JSON.stringify(B.scoreAzureWord(j, w, rune, x))) { diff++; if (diff < 5) console.log('DIFF', f, w, JSON.stringify(m)); } } }
}
console.log(`${lines} saved lines, 3 modes each: ${diff} different`); process.exit(diff ? 1 : 0);
