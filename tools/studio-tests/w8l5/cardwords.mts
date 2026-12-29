// W8-L5 stage 4 (Claude, Dec 29): the Heart of the Rift section of the listening page: battle order, story, scout report and card words.
// The eight story parts and the two card lines are in the ui pack: they are on the learning card page (dump_rules.mts adds them).
// Run from the Studio root: tsx cardwords.mts EXTRAS_FOLDER ORDERS.md   (ORDERS.md = docs/W8-L5-ORDERS.md of the director's repo)
import * as fs from 'fs';
const imp = (f: string) => import(process.cwd() + '/src/' + f) as Promise<any>;
const B = await imp('data/battleOrders.ts'), T = await imp('data/stories.ts');
const [dir, orders] = process.argv.slice(2), id = 'w8-l5';
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en, m = { ...man('words'), ...man('words2'), ...man('words3') };
const ws = new Set<string>(), add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS[id]) { add(o.text); add(o.key); o.others.forEach(add); }
for (const p of T.STORIES[id].parts) { p.sentences.forEach(add); add(p.title); add(p.question); add(p.answer); p.others.forEach(add); }
add(T.STORY_SO_FAR.line); add(T.LOOK_BACK.line);
for (const l of fs.readFileSync(orders, 'utf8').split('## Scout reports')[1].split('## Intel and tower cards')[0].split('\n')) if (l.startsWith('> ')) add(l.slice(2));
const words = [...ws].sort(), title = 'Heart of the Rift: battle order, story and scout report words';
fs.writeFileSync(`${dir}/x00000000000000.json`, JSON.stringify({ id, title, tags: ['battle orders'], words })); console.log(title, words.length, 'no clip', words.filter((w) => !m[w]));
