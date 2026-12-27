// S-496 unit check: the cutscene scripts with World 5 (from s496.test.mts). Run from the Studio copy:
//   NEW=<studio copy> node_modules/.bin/tsx s496.test.mts
// (the copy has src/data/cutsceneScripts.ts from this folder). Optional: CLIPS=<tts-cache folder> counts the missing clips.
import fs from 'node:fs';
const NEW = process.env.NEW || '/home/claude/scratch228';
const S = await import(`${NEW}/src/data/cutsceneScripts.ts`);
const L = await import(`${NEW}/src/data/level1.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const BOSS = ['w1-l5', 'w2-l5', 'w3-l6', 'w4-l5', 'w5-l5'];
const levels: string[] = Object.keys(L.LEVELS).filter((id) => /^w[1-5]-/.test(id));
ok(levels.length === 26, `26 levels in Worlds 1 to 5 (${levels.length})`);
ok(levels.every((id) => S.CUTSCENE_SCRIPTS[id]), 'every level has scripts');
const ids = new Set<string>();
let beats = 0;
for (const id of levels) {
  const lv = L.LEVELS[id];
  const sc = S.CUTSCENE_SCRIPTS[id];
  const want = { opening: id === 'w1-l1' ? 3 : 2, victory: BOSS.includes(id) ? 0 : 2, defeat: 1 };
  for (const k of ['opening', 'victory', 'defeat'] as const) {
    ok(sc[k].length === want[k], `${id} ${k} has ${want[k]} beats (${sc[k].length})`);
    const made = S.getCutsceneScript(lv, k);
    ok(made.beats.length === sc[k].length, `${id} ${k} merged beats`);
    ok(S.getCutsceneScript(lv, k) === made, `${id} ${k} same object on every call`);
    ok(made.title === lv.cutscenes[k].title, `${id} ${k} keeps the level's title`);
    made.beats.forEach((b: any, i: number) => {
      ok(typeof b.image === 'string' && b.image.length > 0, `${id} ${k} ${i} has a picture`);
      ok(b.speaker === 'The Rift Warden', `${id} ${k} speaker`);
    });
    for (const b of sc[k]) {
      beats++;
      ok(!ids.has(b.id), `unique id ${b.id}`); ids.add(b.id);
      ok(/^[a-z0-9-]+$/.test(b.id) && b.id.length <= 40, `id shape ${b.id}`);
      ok(b.voiceText.length > 40 && b.voiceText.length <= 600, `voice length ${b.id} (${b.voiceText.length})`);
      ok(b.captions.length === 0 || b.captions.length === b.es.length, `captions and Spanish match ${b.id}`);
      ok(b.es.length >= 1 && b.es.every((e: string) => e.length > 5), `Spanish present ${b.id}`);
      ok(S.getScriptSpanishCaption(b.id, 0) === b.es[0], `Spanish lookup ${b.id}`);
      for (const t of [b.voiceText, ...b.captions, ...b.es]) ok(!/[–—]/.test(t), `no dash ${b.id}`);
    }
  }
}
ok(beats === 121, `121 beats (${beats})`);
ok(S.allScriptBeats().length === 121, 'allScriptBeats');
// the five boss levels: no victory scene
for (const id of BOSS) ok(S.getCutsceneScript(L.LEVELS[id], 'victory').beats.length === 0, `${id} victory is empty`);
// accuracy rules found in Test 108 work: no script tells the student frost hits fliers, and no defeat says locks are saved
const all = S.allScriptBeats();
ok(!all.some((b: any) => /lock progress|already counts|stays banked|already saved/i.test(b.voiceText)), 'no line says the locks are saved');
ok(!all.some((b: any) => /Frost Totems? (and|to) (drop|slow the flock)/i.test(b.voiceText)), 'no line says frost hits fliers');
// unknown level falls back to the level's own cutscene
const fake = { id: 'zzz', cutscenes: L.LEVELS['w1-l2'].cutscenes } as any;
ok(S.getCutsceneScript(fake, 'opening') === fake.cutscenes.opening, 'unknown level uses its own cutscene');
// clips
const dir = process.env.CLIPS;
if (dir) {
  const have = new Set(fs.readdirSync(dir));
  const miss = all.filter((b: any) => !have.has(`Leda_${b.id}.mp3`) && !have.has(`Leda_${b.id}.wav`));
  console.log(`clips: ${all.length - miss.length} of ${all.length} recorded; missing ${miss.length}`);
  if (process.env.NEED_ALL) ok(miss.length === 0, `all clips recorded (${miss.length} missing: ${miss.slice(0, 5).map((b: any) => b.id).join(', ')}...)`);
}
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
