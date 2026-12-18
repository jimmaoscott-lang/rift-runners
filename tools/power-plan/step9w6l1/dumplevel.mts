// Dump the Skyport Docks level the Lab fights (MODE=lab: setup.mts on map_traced.json and waves_traced.json) or the
// game's own built level (MODE=built), minus words and cutscenes, so the two can be compared. Env ROOT, MODE, OUT.
import * as fs from 'fs';
const root = process.env.ROOT!;
let L: any;
if (process.env.MODE === 'lab') {
  process.env.MAP = process.env.MAP || './map_traced.json';
  const S: any = await import('./setup.mts');
  L = await S.apply(root, new URL('./waves_traced.json', import.meta.url).pathname);
} else {
  L = await import(`${root}/src/data/level1.ts`);
}
const lv = JSON.parse(JSON.stringify(L.LEVELS['w6-l1']));
for (const k of ['realWords', 'runes', 'cutscenes', 'description', 'headline', 'wordsSummary', 'rewardSummary', 'enemiesSummary']) delete lv[k];
const out: any = {};
for (const k of Object.keys(lv).sort()) if (lv[k] !== undefined) out[k] = lv[k];
out.__drone = L.DEFENDERS.drone; out.__glider = L.CREATURES.skyglider; out.__bot = L.CREATURES.hoverbot;
fs.writeFileSync(process.env.OUT!, JSON.stringify(out, null, 1));
