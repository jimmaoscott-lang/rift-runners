// W8-L3 stage 4 (Claude, Dec 27): the three Hydra Pools extra sections of the listening page: phrases, word parts, card words.
// Run from the Studio root: tsx cardwords.mts EXTRAS_FOLDER ORDERS.md   (ORDERS.md = docs/W8-L3-ORDERS.md of the director's repo)
import * as fs from 'fs';
const imp = (f: string) => import(process.cwd() + '/src/' + f) as Promise<any>;
const B = await imp('data/battleOrders.ts'), P = await imp('data/phrases.ts'), X = await imp('data/greekWords.ts'), Y = await imp('data/latinWords.ts'), PC = await imp('lib/phraseCard.ts'), L = await imp('data/level1.ts');
const [dir, orders] = process.argv.slice(2), id = 'w8-l3';
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>(), add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS[id]) { add(o.text); add(o.key); o.others.forEach(add); }
for (const p of P.PHRASE_BANKS[id]) { add(p.text); p.others.forEach(add); }
// The scout reports come from the orders page until S-485 is in, and equal it after.
for (const l of fs.readFileSync(orders, 'utf8').split('## Scout reports')[1].split('## Rule cards for the marks')[0].split('\n')) if (l.startsWith('> ')) add(l.slice(2));
const mine = new Set([...L.LEVELS[id].realWords, ...L.LEVELS[id].runes].map((w: any) => w.w));
const parts = [...new Set([X.GREEK_WORDS, Y.LATIN_WORDS].flatMap((T: any) => Object.entries(T)).filter(([w]) => mine.has(w)).flatMap(([, v]: any) => v.sounds as string[]).filter((k) => k.startsWith('syl:')))].sort();
const phrases = [...new Set(P.PHRASE_BANKS[id].flatMap((p: any) => [p.text, ...p.others].map((t: string) => PC.phraseClip(t))))];
const save = (f: string, title: string, tags: string[], words: string[], shown?: Record<string, string>) => { fs.writeFileSync(`${dir}/${f}.json`, JSON.stringify({ id, title, tags, words, shown })); console.log(title, words.length, 'no clip', words.filter((w) => !m[w])); };
save('x000000000000', 'Hydra Pools: battle order, phrase, scout report and creature card words', ['battle orders'], [...ws].sort());
save('x000000000000a', 'Hydra Pools word parts (each part alone, as a tap on a tile plays it)', ['word parts'], parts);
save('x000000000000b', 'Hydra Pools sentences (the voice should do what the marks ask)', ['sentence cards'], phrases as string[], Object.fromEntries(P.PHRASE_BANKS[id].flatMap((p: any) => [p.text, ...p.others].map((t: string) => [PC.phraseClip(t), t]))));
