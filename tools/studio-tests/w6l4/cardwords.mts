// W6-L4 stage 6 (Claude): every word a Storm Gantry student meets in orders, scout reports and cards that has a clip,
// as a listening page section (tools/word-sound-check/build.py extra). Run from the Studio root: tsx cardwords.mts OUT.json
import * as fs from 'fs';
const REPO = process.env.REPO || '/home/user/rift-runners';
const B: any = await import(process.cwd() + '/src/data/battleOrders.ts');
const m = { ...JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en, ...(fs.existsSync('public/assets/audio/words2/manifest.json') ? JSON.parse(fs.readFileSync('public/assets/audio/words2/manifest.json', 'utf8')).en : {}) }; // S-337: words and words2
const d1 = JSON.parse(fs.readFileSync(REPO + '/docs/drafts/w6l4-word-ipa.json', 'utf8'));
const d2 = JSON.parse(fs.readFileSync(REPO + '/docs/drafts/w6l4-choice-ipa.json', 'utf8'));
const S = fs.readFileSync('src/data/scoutReports.ts', 'utf8'); const blk = S.slice(S.indexOf("'w6-l4': ["));
const ws = new Set<string>();
const add = (t: string) => { for (const w of t.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) || []) ws.add(w); };
for (const o of B.BATTLE_ORDER_BANKS['w6-l4']) { add(o.text); add(o.key); o.others.forEach(add); }
for (const x of blk.match(/(text|question|answer): '([^']*)'/g) || []) add(x.replace(/^\w+: /, ''));
for (const x of blk.match(/others: \[[^\]]*\]/g) || []) add(x.replace('others', ''));
add('You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance. Keep the report. Look back.');
// The Intel cards and the Missile Silo card (World 6 cards have no audio, but the teacher read-aloud setting reads them).
add('A giant ship that can fly. It is slow and has a metal coat. Shoot it down, and each jet in it will drop to the road. Hit it far from the base.');
add('A little robot that can fly fast. It will sting a cannon near the road and jam it for a moment. It can not jam a trap on the road.');
add('Set it far from the road. It can hit a target at the far end of the map. It is slow, but the blast is big. A wide blast. It can hit a whole pack. A huge blast for a giant target.');
const all = [...ws].filter((w) => m[w]).sort();
const out = process.argv[2];
if (out) fs.writeFileSync(out, JSON.stringify({ id: 'w6-l4', title: 'Storm Gantry: battle order, scout report and card words', words: all }));
console.log('words', all.length, 'no clip', [...ws].filter((w) => !m[w]));
