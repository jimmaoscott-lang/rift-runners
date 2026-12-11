// Dec 11 (W4-L2 stage 4): every word in one level's battle orders (text, key and the two other choices) that is not
// already a level word, and whether each has a clip. Feeds tools/word-sound-check/build.py as an extra section.
// Usage: STUDIO=/path/to/studio tsx orderwords.mts LEVEL_ID "Section title" [OUT.json]
//   e.g. STUDIO=... tsx orderwords.mts w4-l2 "The Mirror Shoals battle order words" /home/claude/tests/w4l2_orders.json
import * as fs from 'fs';
const ST = process.env.STUDIO || '/home/claude/jimmaoscott-lang/rift-runners-studio';
const [lid, title, out] = process.argv.slice(2);
const B: any = await import(ST + '/src/data/battleOrders.ts');
const man = JSON.parse(fs.readFileSync(ST + '/public/assets/audio/words/manifest.json', 'utf8')).en;
const bank = B.BATTLE_ORDER_BANKS[lid];
if (!bank) throw new Error('no battle order bank for ' + lid);
const norm = (w: string) => w.toLowerCase().replace(/[^a-z']/g, '');
const words = new Set<string>();
for (const o of bank) {
  for (const w of o.text.split(/\s+/)) words.add(norm(w));
  words.add(norm(o.key));
  for (const c of o.others) words.add(norm(c));
}
words.delete('');
const miss = [...words].filter((w) => !man[w]);
console.log('orders', bank.length, 'words', words.size, 'missing a clip', miss);
if (out) fs.writeFileSync(out, JSON.stringify({ id: lid, title, words: [...words].sort() }));
