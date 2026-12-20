// W6-L3 stage 2 (Claude): every word a Cloud Deck student meets in orders, scout reports and the bonus card that has
// no clip in the Studio and none drafted for S-314 or S-315. Run from the Studio root: tsx clipgap.mts
import * as fs from 'fs';
const REPO = process.env.REPO || '/home/user/rift-runners';
const B: any = await import(process.cwd() + '/src/data/battleOrders.ts');
const m = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
const d1 = JSON.parse(fs.readFileSync(REPO + '/docs/drafts/w6l3-word-ipa.json', 'utf8'));
const d2 = JSON.parse(fs.readFileSync(REPO + '/docs/drafts/w6l3-choice-ipa.json', 'utf8'));
const S = fs.readFileSync('src/data/scoutReports.ts', 'utf8'); const blk = S.slice(S.indexOf("'w6-l3': ["));
const ws = new Set<string>();
const add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS['w6-l3']) { add(o.text); add(o.key); o.others.forEach(add); }
for (const x of blk.match(/(text|question|answer): '([^']*)'/g) || []) add(x.replace(/^\w+: /, ''));
for (const x of blk.match(/others: \[[^\]]*\]/g) || []) add(x.replace('others', ''));
add('You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance. Keep the report. Look back.');
const miss = [...ws].filter((w) => !m[w] && !(w in d1) && !(w in d2)).sort();
console.log(JSON.stringify(miss));
