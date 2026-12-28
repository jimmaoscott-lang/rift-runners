// W8-L4 stage 4 (Claude, Dec 28): the two Blackout Hollow extra sections of the listening page: card words and word parts. The passages are in the ui pack: they are on the learning card page.
// Run from the Studio root: tsx cardwords.mts EXTRAS_FOLDER ORDERS.md   (ORDERS.md = docs/W8-L4-ORDERS.md of the director's repo)
import * as fs from 'fs';
const imp = (f: string) => import(process.cwd() + '/src/' + f) as Promise<any>;
const B = await imp('data/battleOrders.ts'), P = await imp('data/passages.ts'), X = await imp('data/greekWords.ts'), Y = await imp('data/latinWords.ts'), L = await imp('data/level1.ts');
const [dir, orders] = process.argv.slice(2), id = 'w8-l4';
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>(), add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS[id]) { add(o.text); add(o.key); o.others.forEach(add); }
for (const p of P.PASSAGE_BANKS[id]) { p.sentences.forEach(add); for (const q of p.questions) { add(q.answer); q.others.forEach(add); } }
for (const l of fs.readFileSync(orders, 'utf8').split('## Scout reports')[1].split('## Rule card')[0].split('\n')) if (l.startsWith('> ')) add(l.slice(2));
// word parts of this level's words
const mine = new Set([...L.LEVELS[id].realWords, ...L.LEVELS[id].runes].map((w: any) => w.w));
const parts = [...new Set([X.GREEK_WORDS, Y.LATIN_WORDS].flatMap((T: any) => Object.entries(T)).filter(([w]) => mine.has(w)).flatMap(([, v]: any) => v.sounds as string[]).filter((k) => k.startsWith('syl:')))].sort();
const save = (f: string, title: string, tags: string[], words: string[], shown?: Record<string, string>) => { fs.writeFileSync(`${dir}/${f}.json`, JSON.stringify({ id, title, tags, words, shown })); console.log(title, words.length, 'no clip', words.filter((w) => !m[w])); };
save('x0000000000000', 'Blackout Hollow: battle order, passage, scout report and creature card words', ['battle orders'], [...ws].sort());
save('x0000000000000a', 'Blackout Hollow word parts (each part alone, as a tap on a tile plays it)', ['word parts'], parts);
