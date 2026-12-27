// Scores replies-passages.jsonl with the game's own code (S-501). From a Studio copy with S-502: tsx score_passages.mts replies-passages.jsonl
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem() {}, removeItem() {} }; (globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/sealReading.ts'), P: any = await import(process.cwd() + '/src/lib/passageCard.ts'), C: any = await import(process.cwd() + '/src/lib/phraseCard.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l)); const marks = (r: any) => S.markSentence(C.phraseWords(r.target), r.json.words);
let pass = 0, all = 0, wr = 0, wt = 0; const miss: Record<string, number> = {};
for (const id of new Set(rows.map((r) => r.passage))) for (const v of ['rms', 'slt', 'awb', 'pico']) { const x = rows.filter((r) => r.passage === id && r.voice === v && r.ok === 1).sort((a, b) => a.s - b.s); if (x.length !== 3 || x.some((r) => !r.json.words)) continue; const c = P.checkPassage(x.map(marks)); all++; wr += c.right; wt += c.total; if (c.pass) pass++; else console.log('refused', id, v, `${c.right}/${c.total}`, c.missedWords.join(' ')); for (const w of c.missedWords) miss[w] = (miss[w] || 0) + 1; }
console.log(`right readings: ${pass} of ${all} passages pass; ${wr} of ${wt} words`); console.log('words missed in right readings', JSON.stringify(miss));
let caught = 0, n = 0; for (const r of rows.filter((q) => q.ok === 0 && q.json.words)) { n++; const m = marks(r), i = m.findIndex((q: any) => q.w === r.swapped); if (!m[i].ok) caught++; else console.log('swap not seen', r.said, r.voice); }
console.log(`one wrong word: marked ${caught} of ${n}`);
