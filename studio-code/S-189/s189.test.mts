// S-189 check (Claude). Run from a Studio folder that has the S-189 changes:
//   MASKS=masks.json OUT=spots.json node_modules/.bin/tsx <this file>
// 1. Every ground map in src/data/buildGround.ts decodes to the mask Claude traced (MASKS, optional).
// 2. Every map has 90 rows; spans are in order and inside 0..160.
// 3. The Balance Lab finds at least 20 tower spots on every map, and writes them to OUT for the Python cross-check.
import { readFileSync, writeFileSync } from 'node:fs';
const ST = process.cwd();
const G: any = await import(ST + '/src/data/buildGround.ts');
const B: any = await import(ST + '/src/game/buildGround.ts');
const L: any = await import(ST + '/src/data/level1.ts');
const P: any = await import(ST + '/src/data/placement.ts');
const BOT: any = await import(ST + '/src/balance/bot.ts');
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const masks = process.env.MASKS ? JSON.parse(readFileSync(process.env.MASKS, 'utf8')) : null;
const out: any = {};
for (const id of Object.keys(G.BUILD_GROUND)) {
  const rows = G.BUILD_GROUND[id];
  ok(rows.length === 90, `${id} has ${rows.length} rows`);
  let order = true;
  rows.forEach((r: number[]) => { if (r.length % 2) order = false; for (let k = 1; k < r.length; k++) if (r[k] <= r[k - 1]) order = false; if (r.length && (r[0] < 0 || r[r.length - 1] > 160)) order = false; });
  ok(order, `${id} spans in order`);
  if (masks && masks[id]) {
    let diff = 0;
    for (let j = 0; j < 90; j++) for (let i = 0; i < 160; i++) {
      if ((B.isOpenGroundCell(id, i * 10 + 5, j * 10 + 5) ? 1 : 0) !== masks[id][j][i]) diff++;
    }
    ok(diff === 0, `${id} mask differs in ${diff} cells`);
  }
  const level = id === 'placement' ? P.BASIC_TRAINING_LEVEL : L.LEVELS[id];
  const spots = BOT.samplePlacementSpots(id, 60, level).filter((s: any) => s.kind === 'tower');
  ok(spots.length >= 20, `${id} Lab tower spots ${spots.length}`);
  out[id] = spots.map((s: any) => [s.x, s.y]);
  console.log(id, 'Lab tower spots', spots.length);
}
if (process.env.OUT) writeFileSync(process.env.OUT, JSON.stringify(out));
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
