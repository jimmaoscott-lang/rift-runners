// Dec 10 (Test 80): every word and choice in Stormspire Keep's battle orders and the Rift Seal, and whether each has a clip.
// Usage (from anywhere): STUDIO=/path/to/studio tsx keepwords.mts [OUT.json]   OUT.json feeds tools/word-sound-check/build.py.
import * as fs from 'fs';
const ST = process.env.STUDIO || '/home/claude/studio';
const B: any = await import(ST + '/src/data/battleOrders.ts');
const S: any = await import(ST + '/src/data/riftSeal.ts');
const man = JSON.parse(fs.readFileSync(ST + '/public/assets/audio/words/manifest.json', 'utf8')).en;
const words = new Set<string>();
const norm = (w: string) => w.toLowerCase().replace(/[^a-z']/g, '');
for (const o of B.W3_L6_BATTLE_ORDERS) { for (const w of o.text.split(/\s+/)) words.add(norm(w)); for (const c of (o.choices || [])) words.add(norm(c)); if (o.key) words.add(norm(o.key)); }
for (const seal of Object.values(S.RIFT_SEALS) as any[]) for (const len of S.SEAL_LENGTHS) {
  for (const s of S.sealSentences(seal, len)) for (const w of s.split(/\s+/)) words.add(norm(w));
  for (const c of (seal.checks?.[len] ? [seal.checks[len]].flat() : [])) for (const x of S.sealCheckChoices(c)) words.add(norm(x));
  try { for (const x of S.sealCheckChoices(S.pickSealCheck(seal, len))) words.add(norm(x)); } catch {}
}
words.delete('');
const miss = [...words].filter((w) => !man[w]);
console.log('orders', B.W3_L6_BATTLE_ORDERS.length, 'words', words.size, 'missing a clip', miss);
if (process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify({ title: "Stormspire Keep: battle order and Rift Seal words", words: [...words].sort() }));
