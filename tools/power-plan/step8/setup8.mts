// S-152/S-154 prewrite (Dec 10, 2026, Claude): the Stormspire Keep draft on a scratch copy that already has the
// S-152 code (real Flamethrower, Frost Witch, Wyrm and their rules). Puts the sketched or traced map and a wave
// file into W3-L6 at run time. Lab only. Env MAP (default map_k5.json; MAP=built keeps the level's own map),
// EXCLUDE (towers to leave out, comma list).
import * as fs from 'fs';
export async function apply(root: string, wavesFile?: string) {
  const L: any = await import(`${root}/src/data/level1.ts`);
  const lv = L.LEVELS['w3-l6'];
  if (process.env.MAP !== 'built') {
    const m = JSON.parse(fs.readFileSync(new URL(process.env.MAP || './map_k5.json', import.meta.url), 'utf8'));
    Object.assign(lv, m);
  }
  if (wavesFile && wavesFile !== 'built') { const w = JSON.parse(fs.readFileSync(wavesFile, 'utf8')); lv.waves = w.waves; lv.wavesByDifficulty = undefined; if (w.balance) lv.balance = w.balance; }
  if (process.env.EXCLUDE) lv.defenders = lv.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
  return L;
}
