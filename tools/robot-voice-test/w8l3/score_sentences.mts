// Hydra Pools sentence cards on robot voices: the saved answers scored with the game's own code. Usage, from a Studio copy with S-479:
//   tsx score_sentences.mts replies-sentences.jsonl   (V=1 prints each surprise)
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem() {}, removeItem() {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const M: any = await import(process.cwd() + '/src/lib/sealReading.ts'), P: any = await import(process.cwd() + '/src/lib/phraseCard.ts');
const t: any = { right: [0, 0], wrong: [0, 0], pointed: 0, none: 0 };
for (const l of fs.readFileSync(process.argv[2], 'utf8').trim().split('\n')) { const r = JSON.parse(l); if (!r.json?.words) { t.none++; continue; }
  const w = P.phraseWords(r.target), miss = P.phraseMisses(M.markSentence(w, r.json.words)), good = miss.length === 0; const k = r.ok ? 'right' : 'wrong'; t[k][1]++; if (good === Boolean(r.ok)) t[k][0]++;
  if (!r.ok) { const said = P.phraseWords(r.said), at = w.findIndex((x: string, i: number) => x !== said[i]); if (miss.includes(at)) t.pointed++; }
  if (process.env.V && good !== Boolean(r.ok)) console.log(r.voice, JSON.stringify(r.target), 'said', JSON.stringify(r.said), miss.map((i: number) => w[i]).join(','), r.json.words.map((x: any) => `${x.w}${Math.round(x.accuracy)}`).join(' ')); }
console.log(`right readings that pass ${t.right.join(' of ')}; wrong readings caught ${t.wrong.join(' of ')}, the changed word marked ${t.pointed}; no answer ${t.none}`);
