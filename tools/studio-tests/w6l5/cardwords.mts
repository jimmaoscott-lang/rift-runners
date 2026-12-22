// W6-L5 stage 4 (Claude): every word an Overlord Spire student meets in the orders and the Rift Seal, as a listening page
// section (tools/word-sound-check/build.py extra). After S-364 it adds the scout reports too. Run from the Studio root: tsx cardwords.mts OUT.json
import * as fs from 'fs';
const B: any = await import(process.cwd() + '/src/data/battleOrders.ts'), L: any = await import(process.cwd() + '/src/data/level1.ts'), Q: any = await import(process.cwd() + '/src/data/riftSeal.ts');
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>();
const add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS['w6-l5']) { add(o.text); add(o.key); o.others.forEach(add); }
const seal = Q.getRiftSeal(L.LEVELS['w6-l5']); add(seal.title || '');
for (const k of ['short', 'normal', 'long']) { seal.sentences[k].forEach(add); for (const q of seal.checks[k]) { add(q.key); q.others.forEach(add); } }
const S = fs.readFileSync('src/data/scoutReports.ts', 'utf8'), at = S.indexOf("'w6-l5': [");
if (at > 0) for (const x of S.slice(at).match(/(text|question|answer): '([^']*)'|others: \[[^\]]*\]/g) || []) add(x.replace(/^\w+: /, ''));
const all = [...ws].filter((w) => m[w]).sort();
fs.writeFileSync(process.argv[2], JSON.stringify({ id: 'w6-l5', title: 'Overlord Spire: battle order, Rift Seal and card words', words: all }));
console.log('words', all.length, 'no clip', [...ws].filter((w) => !m[w]));
