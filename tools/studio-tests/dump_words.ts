// Run from the Studio folder: node_modules/.bin/tsx <this file> [OUT.json]. Dec 22: it reads the folder it runs in (it used to
// read a fixed path and could pick up an old clone). Check that the last printed line is the newest level.
import { writeFileSync } from 'fs';
const L: any = require(process.cwd() + '/src/data/level1.ts');
const P: any = require(process.cwd() + '/src/data/placement.ts');
const out: any = { order: L.LEVEL_ORDER, levels: {}, rules: L.PATTERN_RULES, placement: P.PLACEMENT_STAGES };
for (const [id, lv] of Object.entries((L as any).LEVELS as Record<string, any>)) {
  out.levels[id] = { worldId: lv.worldId, num: lv.num, name: lv.name, worldName: lv.worldName, vowels: lv.vowels, comingSoon: lv.comingSoon, isPlacement: lv.isPlacement,
    headline: lv.headline, description: lv.description, wordsSummary: lv.wordsSummary,
    realWords: lv.realWords, runes: lv.runes };
}
writeFileSync(process.argv[2] || '/home/claude/tests/studio_words.json', JSON.stringify(out, null, 1));
console.log(Object.keys(out.levels).map(k => `${k}: ${out.levels[k].realWords.length} real, ${out.levels[k].runes.length} runes, patterns ${out.levels[k].vowels}`).join('\n'));
