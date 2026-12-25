// W7-L5 stage 4 (Claude): every word on the Keeper Throne orders, scout reports and creature cards, as a listening page section.
// Run from the Studio root: tsx cardwords.mts OUT.json ORDERS.md   (ORDERS.md = docs/W7-L5-ORDERS-AND-SEAL.md of the director's repo)
import * as fs from 'fs';
const B: any = await import(process.cwd() + '/src/data/battleOrders.ts'), L: any = await import(process.cwd() + '/src/data/level1.ts'), Q: any = await import(process.cwd() + '/src/data/riftSeal.ts');
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>();
const add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS['w7-l5']) { add(o.text); add(o.key); o.others.forEach(add); }
const seal: any = Q.getRiftSeal(L.LEVELS['w7-l5']) || { sentences: {}, checks: {} };
for (const k of (Object.keys(seal.sentences))) { seal.sentences[k].forEach(add); for (const q of seal.checks[k]) { add(q.key); q.others.forEach(add); } }
const S = fs.readFileSync('src/data/scoutReports.ts', 'utf8'), at = S.indexOf("'w7-l5': [");
if (at > 0) for (const x of S.slice(at).match(/(text|question|answer): '([^']*)'|others: \[[^\]]*\]/g) || []) add(x.replace(/^\w+: /, ''));
// Until S-439 is in, the scout reports are read from ORDERS.md too, so their new clips are on the page.
const md = fs.readFileSync(process.argv[3], 'utf8');
for (const l of (at > 0 ? md.split('## Intel and tower cards')[1] : md).split('\n')) if (l.startsWith('> ')) add(l.slice(2));
const all = [...ws].filter((w) => m[w]).sort();
fs.writeFileSync(process.argv[2], JSON.stringify({ id: 'w7-l5', title: 'Keeper Throne: battle order, scout report and creature card words', words: all }));
console.log('words', all.length, 'no clip', [...ws].filter((w) => !m[w]));
