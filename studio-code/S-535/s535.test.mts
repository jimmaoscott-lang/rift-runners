// S-535 unit check: the grown Rift Scan (64 real words, four stories, four baseline parts, the end scan after W8-L5).
// Run from a Studio copy with S-535 in: npx tsx s535.test.mts   (CLIPS=1: every scan word, choice and story word has a clip)
import * as fs from 'node:fs';
const NEW = process.cwd();
const mem: Record<string, string> = {};
(globalThis as any).localStorage = {
  getItem: (k: string) => (k in mem ? mem[k] : null),
  setItem: (k: string, v: string) => { mem[k] = String(v); },
  removeItem: (k: string) => { delete mem[k]; },
};
const R: any = await import(`${NEW}/src/lib/riftScan.ts`);
const T: any = await import(`${NEW}/src/lib/teacherReport.ts`);
const S: any = await import(`${NEW}/src/lib/shop.ts`);
const { LEVELS }: any = await import(`${NEW}/src/data/level1.ts`);
let pass = 0, fail = 0;
const ok = (c: any, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const reset = () => { for (const k of Object.keys(mem)) delete mem[k]; T.setStudentCode('RR-BCRH'); };
const A = 'RR-BCRH', KEY = 'rift_runners_scan_v1';
const cogs = () => S.loadShop().cogs;
const W = (...ids: string[]) => Object.fromEntries(ids.map((id) => [id, { easy: 1 }]));
const WINS = [W('w1-l1'), W('w1-l1', 'w1-l2'), W('w1-l1', 'w1-l2', 'w1-l3'), W('w1-l1', 'w1-l2', 'w1-l3', 'w1-l4')];
const ids = R.SCAN_GROUP_IDS;

function run(s: any, o: { wordRight?: (i: number) => boolean; aloud?: number | null } = {}) {
  let x = s, n = 0;
  for (let i = 0; i < 300 && x.phase !== 'done'; i++) {
    if (x.phase === 'words') {
      const r = o.wordRight ? o.wordRight(x.wordIndex) : true;
      x = R.answerWord(x, r ? { right: true, how: 'said', checker: 'azure' } : { right: false, how: 'tap', checker: 'tap', picked: R.currentWord(x).entry.options[0] });
      n++;
    } else if (x.phase === 'read') {
      x = o.aloud == null ? R.passageRead(x, { mode: 'tap' }) : R.passageRead(x, { mode: 'aloud', right: o.aloud, total: 50, wcpm: x.passageIndex === 3 ? 20 : 60 + x.passageIndex * 10 });
    } else x = R.answerQuestion(x, R.currentQuestion(x).choices[0]);
  }
  return { s: x, words: n };
}
/** Plays the baseline part by part; returns the record and how many parts were asked for. */
function baseline(o: any) {
  let rec = null, parts = 0; const words: number[] = [];
  for (let k = 0; k < 4 && !rec; k++) {
    ok(R.scanDue(WINS[k], k + 1) === 'start', `part ${k + 1} due`);
    const r = run(R.createScanFor('start'), o); words.push(r.words); parts++;
    const last = R.scanPartInfo(r.s).last;
    ok((R.finishRiftScan(r.s, WINS[k], new Date(), k + 1) !== null) === last, `part ${k + 1}: the record goes with the last part only`);
    if (T.pendingCount() > 0) rec = T.loadReportStore().queue[0];
  }
  return { rec, parts, words };
}

// ---- 1. the words ----
ok(R.SCAN_WORDS.length === 64 && ids.length === 16 && new Set(R.SCAN_WORDS.map((w: any) => w.entry.w)).size === 64, '64 different words in 16 groups');
ok(R.SCAN_WORDS.every((w: any) => w.entry.kind === 'real' && !w.entry.noSpeak), 'every word is real and may be said');
ok(R.SCAN_WORDS.every((w: any) => w.pattern && w.entry.options.length === 2 && new Set([w.entry.w, ...w.entry.options]).size === 3), 'pattern and three different choices');
ok(ids.every((g: string, i: number) => R.SCAN_WORDS.slice(i * 4, i * 4 + 4).every((w: any) => w.group === g)), 'four words a group, in order');
const inGame = new Set<string>();
for (const lv of Object.values<any>(LEVELS)) for (const e of [...lv.realWords, ...lv.runes]) [e.w, ...e.options].forEach((x: string) => inGame.add(x));
ok(R.SCAN_WORDS.every((w: any) => !inGame.has(w.entry.w)), 'no scan word is a word or tap choice of any level');
const c = R.wordChoices(R.SCAN_WORDS[0]); ok(c.length === 3 && c.includes("nab") && c.includes("nib") && c.includes('nub'), 'tap choices');
ok(R.listenOutcome('match') === 'right' && R.listenOutcome('match', true) === 'tap' && R.listenOutcome('miss', true) === 'wrong' && R.listenOutcome('nothing') === 'again', 'a doubtful read goes to the tap choices');

// ---- 2. a full baseline ----
reset();
ok(R.scanDue({}, 0) === null && R.scanDueLabel(WINS[0], 1) === 'Baseline part 1 of 4', 'nothing before a win; label 1 of 4');
let b = baseline({ aloud: 40 });
ok(b.parts === 4 && b.words.join() === '16,16,16,16', 'four parts of 16 words');
ok(b.rec.groups.length === 16 && b.rec.groups.every((g: any) => g.real[0] === 4 && g.real[1] === 4 && !('made' in g)), 'each group is right of 4');
ok(b.rec.passages.map((p: any) => p.passage).join() === 'scan-dock,scan-mine,scan-ledge,scan-trench', 'four stories in order');
ok(b.rec.wcpmMiddle === 70, `story 4 stays out of the middle score (${b.rec.wcpmMiddle})`);
ok(b.rec.passages[3].wcpm === 20, 'story 4 keeps its own words a minute');
ok(b.rec.pieces.map((p: any) => p.after).join() === 'w1-l1,w1-l2,w1-l3,w1-l4', 'parts after W1-L1 to W1-L4');
ok(cogs() === 40 && R.baselinePartsDone() === 4 && R.scanDue(WINS[3], 9) === null, '40 cogs, 4 parts done, nothing due');
ok(R.scanDue({ ...WINS[3], 'w1-l5': { easy: 1 }, 'w4-l5': { easy: 1 } }, 30) === null, 'no re-scan after other bosses');

// ---- 3. the end scan ----
const END = { ...WINS[3], 'w8-l5': { normal: 1 } };
ok(R.scanDue(END, 99) === 'after:w8-l5', 'Heart of the Rift won: the end scan');
const e = R.createScanFor('after:w8-l5'); ok(e.piece === null && e.wordEnd === 64 && e.passageEnd === 4 && R.scanProgress(e) === 0, 'the end scan runs whole');
const re = run(e, { aloud: 45 }); ok(re.words === 64 && R.scanProgress(re.s) === 1, 'all 64 words');
const rec2 = R.finishRiftScan(re.s, END, new Date(), 99);
ok(rec2.groups.length === 16 && rec2.passages.length === 4 && !('pieces' in rec2) && cogs() === 40 && R.scanDue(END, 100) === null, 'one end scan, no cogs, not asked again');

// ---- 4. stop rules ----
reset(); b = baseline({ wordRight: () => false, aloud: 40 }); // words stop after group 2: stories 1 to 3 only
ok(b.parts === 3 && b.rec.stoppedAfter === ids[1] && b.rec.passages.length === 3 && b.rec.groups.length === 2, 'early word stop: no story 4, and part 3 is the last');
ok(cogs() === 30, '30 cogs for three parts');
reset(); b = baseline({ wordRight: (i: number) => i < 24, aloud: 40 }); // stops after group 8
ok(b.rec.stoppedAfter === ids[7] && b.rec.passages.length === 3 && b.parts === 3, 'stop at group 8: no story 4');
reset(); b = baseline({ wordRight: (i: number) => i < 28, aloud: 40 }); // stops after group 9
ok(b.rec.stoppedAfter === ids[8] && b.rec.passages.length === 4 && b.parts === 4 && b.words[3] === 0, 'stop at group 9: story 4 is read');
reset(); b = baseline({ aloud: 5 }); // story 1 under 10 words right
ok(b.rec.passages.length === 1 && b.rec.groups.length === 16 && b.parts === 4 && b.rec.wcpmMiddle === 60, 'low story 1: words only after that');
reset(); b = baseline({ wordRight: () => false, aloud: 5 });
ok(b.parts === 1 && b.rec.groups.length === 2 && b.rec.passages.length === 1, 'both stopped in part 1: the record goes at once');
reset(); b = baseline({ wordRight: (i: number) => i % 4 < 2, aloud: 40 }); ok(b.rec.groups.length === 16 && b.rec.groups.every((g: any) => g.real[0] === 2) && b.rec.missed.length === 32, '2 of 4 never stops');
ok(b.rec.missed.every((m: any) => m.made === false && m.p), 'missed words: never made-up, with a pattern');
const whole = run(R.createScan('teacher'), { wordRight: () => false, aloud: 40 }); ok(whole.s.passages.length === 3 && whole.words === 8, 'whole scan: the same story 4 rule');
const tap = run(R.createScan('teacher'), {}); reset(); const tr = R.finishRiftScan(tap.s, {}, new Date(), 0); ok(tr.wcpmMiddle === null && tr.passages.length === 4, 'tap path: no words a minute');

// ---- 5. saved parts ----
reset(); R.finishRiftScan(run(R.createScanFor('start'), { aloud: 40 }).s, WINS[0], new Date(), 1);
ok(R.createScanFor('start').piece === 1 && R.currentWord(R.createScanFor('start')).entry.w === R.SCAN_WORDS[16].entry.w, 'part 2 starts at word 17');
ok(R.scanDue(WINS[1], 1) === null && R.scanDue(WINS[1], 2) === 'start', 'one more battle between parts');
const st = JSON.parse(mem[KEY]); delete st.parts[A].list; mem[KEY] = JSON.stringify(st);
ok(R.createScanFor('start').piece === 0 && R.baselinePartsDone() === 0, 'parts of the older 48-word scan are dropped');
mem[KEY] = '{bad'; ok(R.scanDue(WINS[0], 1) === 'start', 'damaged store: part 1');
reset(); R.requestTeacherScan(); ok(R.scanDue({}, 0) === 'teacher', 'teacher scan'); R.cancelTeacherScan(); ok(R.scanDue({}, 0) === null, 'teacher scan taken back');

// ---- 6. text ----
ok(R.SCAN_TEXT.partIntro.length === 4 && R.SCAN_TEXT.partIntroEs.length === 4 && R.SCAN_TEXT.partDoneTitle.length === 3, 'part lines');
ok(R.SCAN_TEXT.partIntro.every((t: string, i: number) => t.includes(`part ${i + 1} of 4`) && t.includes(`${R.SCAN_PART_COGS} cogs`)), 'each intro names its part and its cogs');
ok(!/made up|made-up|inventad|\u2014/i.test(JSON.stringify(R.SCAN_TEXT)), 'no made-up note, no em dash');
if (process.env.CLIPS) {
  const have = new Set<string>(); for (const p of ['words', 'words2', 'words3']) Object.keys(JSON.parse(fs.readFileSync(`${NEW}/public/assets/audio/${p}/manifest.json`, 'utf8')).en).forEach((k) => have.add(k.toLowerCase()));
  const ui = JSON.parse(fs.readFileSync(`${NEW}/public/assets/audio/ui/manifest.json`, 'utf8')).en;
  const gone = R.scanClipWords().filter((w: string) => !have.has(w)); ok(gone.length === 0, `words with no clip: ${gone.join(' ')}`);
  ok([1, 2, 3, 4].every((k) => ui[`scan.part${k}of4`]), 'four intro lines recorded');
}
console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
