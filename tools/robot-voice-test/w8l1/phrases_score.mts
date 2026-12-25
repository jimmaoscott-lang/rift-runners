// Scores replies-phrases.jsonl with a Studio copy's own code (S-449). Run from the Studio copy: tsx phrases_score.mts FILE
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const Q: any = await import(process.cwd() + '/src/lib/sealReading.ts'), P: any = await import(process.cwd() + '/src/lib/phraseCard.ts');
const t: any = {};
for (const r of fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l))) {
  const w = P.phraseWords(r.target), miss = P.phraseMisses(Q.markSentence(w, r.json.words)).map((i: number) => w[i]);
  const s = P.phraseWords(r.said), diff = w.filter((x: string, i: number) => x !== s[i]);
  const k = r.ok ? 'right' : 'wrong'; t[k] ||= { pass: 0, miss: 0, sameWord: 0 }; t[k][miss.length ? 'miss' : 'pass']++; if (!r.ok && miss.includes(diff[0])) t[k].sameWord++;
  if (Boolean(r.ok) === miss.length > 0) console.log(`${r.voice} "${r.target}" said "${r.said}" missed [${miss}]`, (r.json.words || []).map((x: any) => `${x.w} ${x.error} ${x.accuracy} ${(x.phonemes || []).map((q: any) => q.p + Math.round(q.score) + (q.best?.[0] && q.best[0].p !== q.p ? '>' + q.best[0].p : '')).join(' ')}`).join(' | '), r.json.words ? '' : JSON.stringify(r.json).slice(0, 200));
}
console.log(JSON.stringify(t));
