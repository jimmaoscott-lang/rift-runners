// W8-L2 stage 4 (Claude, Dec 26): the three Null Field extra sections of the listening page: phrases, word parts, card words.
// Run from the Studio root: tsx cardwords.mts EXTRAS_FOLDER ORDERS.md   (ORDERS.md = docs/W8-L2-ORDERS.md of the director's repo)
import * as fs from 'fs';
const imp = (f: string) => import(process.cwd() + '/src/' + f) as Promise<any>;
const B = await imp('data/battleOrders.ts'), P = await imp('data/phrases.ts'), X = await imp('data/greekWords.ts');
const [dir, orders] = process.argv.slice(2), id = 'w8-l2';
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>(), add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS[id]) { add(o.text); add(o.key); o.others.forEach(add); }
for (const p of P.PHRASE_BANKS[id]) { add(p.text); p.others.forEach(add); }
// The scout reports come from the orders page until S-471 is in, and equal it after.
for (const l of fs.readFileSync(orders, 'utf8').split('## Scout reports')[1].split('\n')) if (l.startsWith('> ')) add(l.slice(2));
const parts = [...new Set(Object.values(X.GREEK_WORDS as any).flatMap((v: any) => v.sounds as string[]).filter((k) => k.startsWith('syl:')))].sort();
const phrases = [...new Set(P.PHRASE_BANKS[id].flatMap((p: any) => [p.text, ...p.others]))];
const save = (f: string, title: string, tags: string[], words: string[]) => { fs.writeFileSync(`${dir}/${f}.json`, JSON.stringify({ id, title, tags, words })); console.log(title, words.length, 'no clip', words.filter((w) => !m[w])); };
save('x00000000000', 'Null Field: battle order, phrase, scout report and creature card words', ['battle orders'], [...ws].sort());
save('x00000000000a', 'Null Field word parts (each part alone, as a tap on a tile plays it)', ['word parts'], parts);
save('x00000000000b', 'Null Field phrases (each one should be one smooth group, with no word louder than the others)', ['phrase cards'], phrases as string[]);
