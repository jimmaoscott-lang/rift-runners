// S-558 unit check: the cutscene scripts with Worlds 5 to 8 (from s496.test.mts). Run from the Studio copy:
//   NEW=<studio copy> node_modules/.bin/tsx s558.test.mts
// (the copy has src/data/cutsceneScripts.ts from this folder). Optional: CLIPS=<tts-cache folder> counts the missing clips.
import fs from 'node:fs';
const NEW = process.env.NEW || '/home/claude/scratch228';
const S = await import(`${NEW}/src/data/cutsceneScripts.ts`);
const L = await import(`${NEW}/src/data/level1.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const BOSS = ['w1-l5', 'w2-l5', 'w3-l6', 'w4-l5', 'w5-l5', 'w6-l5', 'w7-l5', 'w8-l5'];
const levels: string[] = Object.keys(L.LEVELS).filter((id) => /^w[1-8]-/.test(id));
ok(levels.length === 41, `41 levels in Worlds 1 to 8 (${levels.length})`);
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
ok(beats === 190, `190 beats (${beats})`);
ok(S.allScriptBeats().length === 190, 'allScriptBeats');
// the eight boss levels: no victory scene
for (const id of BOSS) ok(S.getCutsceneScript(L.LEVELS[id], 'victory').beats.length === 0, `${id} victory is empty`);
// accuracy rules found in Test 108 work: no script tells the student frost hits fliers, and no defeat says locks are saved
const all = S.allScriptBeats();
ok(!all.some((b: any) => /lock progress|already counts|stays banked|already saved/i.test(b.voiceText)), 'no line says the locks are saved');
ok(!all.some((b: any) => /Frost Totems? (and|to) (drop|slow the flock)/i.test(b.voiceText)), 'no line says frost hits fliers');
// unknown level falls back to the level's own cutscene
const fake = { id: 'zzz', cutscenes: L.LEVELS['w1-l2'].cutscenes } as any;
ok(S.getCutsceneScript(fake, 'opening') === fake.cutscenes.opening, 'unknown level uses its own cutscene');
// S-558: every tower a script names can be built on that level, and every creature it names walks there (or in the next level, for a victory's second scene)
const words = (t: string) => t.replace(/[^A-Za-z ]/g, ' ');
const order = Object.keys(L.LEVELS);
const inLevel = (id: string) => new Set<string>(L.getLevelWaves ? ['Easy', 'Normal', 'Hard', 'Expert', 'easy', 'normal', 'hard', 'expert'].flatMap((d) => { try { return L.getLevelWaves(L.LEVELS[id], d).flatMap((w: any) => w.groups.map((g: any) => g.type)); } catch { return []; } }) : []);
for (const id of levels.filter((i) => /^w[678]-/.test(i))) {
  const lv = L.LEVELS[id]; const next = order[order.indexOf(id) + 1];
  const here = inLevel(id); const after = next ? inLevel(next) : new Set<string>();
  ok(here.size > 0, `${id} waves found`);
  for (const k of ['opening', 'victory', 'defeat'] as const) S.CUTSCENE_SCRIPTS[id][k].forEach((b: any, i: number) => {
    const t = words(b.voiceText);
    for (const d of Object.values<any>(L.DEFENDERS)) if (t.includes(d.name)) ok(lv.defenders.includes(d.id), `${b.id}: ${d.name} can be built on ${id}`);
    for (const c of Object.values<any>(L.CREATURES)) {
      const n = c.name.replace(/^The /, '');
      if (!t.includes(n) || n === 'Heart of the Rift') continue;
      const split = Object.values<any>(L.CREATURES).some((p) => p.splitsInto?.type === c.id && (here.has(p.id) || after.has(p.id)));
      ok((k === 'victory' && i === 1 ? after : here).has(c.id) || split, `${b.id}: ${n} is in the right level`);
    }
  });
}
// clips
const dir = process.env.CLIPS;
if (dir) {
  const have = new Set(fs.readdirSync(dir));
  const miss = all.filter((b: any) => !have.has(`Leda_${b.id}.mp3`) && !have.has(`Leda_${b.id}.wav`));
  console.log(`clips: ${all.length - miss.length} of ${all.length} recorded; missing ${miss.length}`);
  if (process.env.WORLDS) { // e.g. WORLDS=w6 : every clip of these worlds is there
    const m = miss.filter((b: any) => process.env.WORLDS!.split(',').some((w) => b.id.startsWith(w)));
    ok(m.length === 0, `clips missing: ${m.map((b: any) => b.id).join(', ')}`);
  }
  if (process.env.NEED_ALL) ok(miss.length === 0, `all clips recorded (${miss.length} missing: ${miss.slice(0, 5).map((b: any) => b.id).join(', ')}...)`);
}
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
