// W7-L1 stage 4 (Claude): every word a Vault Gate student meets in the orders and scout reports, as a listening page
// section (extras/x00000.json). Before S-375 is in the Studio, run it on a scratch copy with S-373 to S-375 applied. The saved file also
// holds five creature card words added by hand (beasts bugs flames lots speeds). Run from the Studio root: tsx cardwords.mts OUT.json
import * as fs from 'fs';
const B: any = await import(process.cwd() + '/src/data/battleOrders.ts'), L: any = await import(process.cwd() + '/src/data/level1.ts'), Q: any = await import(process.cwd() + '/src/data/riftSeal.ts');
const man = (p: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${p}/manifest.json`, 'utf8')).en;
const m = { ...man('words'), ...man('words2') };
const ws = new Set<string>();
const add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS['w7-l1']) { add(o.text); add(o.key); o.others.forEach(add); }
const seal: any = Q.getRiftSeal(L.LEVELS['w7-l1']) || { sentences: {}, checks: {} };
for (const k of (Object.keys(seal.sentences))) { seal.sentences[k].forEach(add); for (const q of seal.checks[k]) { add(q.key); q.others.forEach(add); } }
const S = fs.readFileSync('src/data/scoutReports.ts', 'utf8'), at = S.indexOf("'w7-l1': [");
if (at > 0) for (const x of S.slice(at).match(/(text|question|answer): '([^']*)'|others: \[[^\]]*\]/g) || []) add(x.replace(/^\w+: /, ''));
const all = [...ws].filter((w) => m[w]).sort();
fs.writeFileSync(process.argv[2], JSON.stringify({ id: 'w7-l1', title: 'Vault Gate: battle order, scout report and card words', words: all }));
console.log('words', all.length, 'no clip', [...ws].filter((w) => !m[w]));
