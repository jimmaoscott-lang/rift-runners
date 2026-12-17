// S-261 unit check: the baseline Rift Scan in three parts after W1-L1, W1-L2 and W1-L3.
// Run from the Studio copy: NEW=<studio copy> node_modules/.bin/tsx s261.test.mts
const NEW = process.env.NEW || '.';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = {
  getItem: (k: string) => (k in mem ? mem[k] : null),
  setItem: (k: string, v: string) => { mem[k] = String(v); },
  removeItem: (k: string) => { delete mem[k]; },
};
const R = await import(`${NEW}/src/lib/riftScan.ts`);
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
const S = await import(`${NEW}/src/lib/shop.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const reset = () => { for (const k of Object.keys(mem)) delete mem[k]; };
const A = 'RR-BCRH';
const cogs = () => S.loadShop().cogs;
const W = (...ids: string[]) => Object.fromEntries(ids.map((id) => [id, { easy: 1 }]));
const W1 = W('w1-l1'), W2 = W('w1-l1', 'w1-l2'), W3 = W('w1-l1', 'w1-l2', 'w1-l3');

// Answer every word (right or not) and read stories (aloud with `right` words right, or tap), answer questions right.
function run(s: any, o: { wordRight?: (i: number) => boolean; aloud?: number | null } = {}) {
  let x = s; let n = 0;
  for (let i = 0; i < 200 && x.phase !== 'done'; i++) {
    if (x.phase === 'words') {
      const r = o.wordRight ? o.wordRight(x.wordIndex) : true;
      x = R.answerWord(x, r ? { right: true, how: 'said', checker: 'azure' } : { right: false, how: 'tap', checker: 'tap', picked: R.currentWord(x).entry.options[0] });
      n++;
    } else if (x.phase === 'read') {
      x = o.aloud == null ? R.passageRead(x, { mode: 'tap' }) : R.passageRead(x, { mode: 'aloud', right: o.aloud, total: 50, wcpm: 60 + x.passageIndex * 10 });
    } else if (x.phase === 'questions') {
      x = R.answerQuestion(x, R.currentQuestion(x).choices[0]);
    }
  }
  return { s: x, words: n };
}

// ---- 1. nothing before the first win ----
reset(); T.setStudentCode(A);
ok(R.scanDue({}, 0) === null, 'code, no wins: no scan before Level 1');
ok(R.scanDue({ 'w1-l2': {} }, 3) === null, 'losses only: still nothing');
ok(R.scanDue(W1, 1) === 'start', 'W1-L1 won: part 1 due');
ok(R.scanDueLabel(W1, 1) === 'Baseline part 1 of 3', 'teacher label part 1');
ok(R.baselinePartsDone() === 0, 'parts done 0');
reset();
ok(R.scanDue(W1, 1) === null, 'no code: no scan');

// ---- 2. a full baseline in three parts ----
reset(); T.setStudentCode(A);
let p = R.createScanFor('start', Date.now() - 4 * 60000);
ok(p.piece === 0 && p.phase === 'words' && p.wordIndex === 0 && p.wordEnd === 16 && p.passageIndex === 0 && p.passageEnd === 1, 'part 1 starts at word 1, ends after word 16 and story 1');
ok(R.scanProgress(p) === 0, 'part 1 progress starts at 0');
ok(R.scanPartInfo(p).part === 1 && R.scanPartInfo(p).of === 3 && !R.scanPartInfo(p).last, 'part info 1 of 3');
let r = run(p, { aloud: 40 });
ok(r.words === 16 && r.s.groups.length === 4 && r.s.passages.length === 1 && r.s.passages[0].passage === 'scan-dock', 'part 1: 16 words, 4 groups, story 1');
ok(R.scanProgress(r.s) === 1, 'part 1 progress ends at 1');
ok(R.finishRiftScan(r.s, W1, new Date(), 1) === null && T.pendingCount() === 0, 'part 1: no record yet');
ok(cogs() === 10, 'part 1 pays 10 cogs');
ok(R.finishRiftScan(r.s, W1, new Date(), 1) === null && cogs() === 10, 'a second finish call pays nothing');
ok(R.baselinePartsDone() === 1, 'parts done 1');
ok(R.scanDue(W1, 1) === null, 'part 2 not due before W1-L2 is won');
ok(R.scanDue(W1, 5) === null, 'part 2 not due after more battles without a W1-L2 win');
ok(R.scanDue(W2, 2) === 'start' && R.scanDueLabel(W2, 2) === 'Baseline part 2 of 3', 'W1-L2 won: part 2 due');

// a part closed halfway starts over
p = R.createScanFor('start');
let half = p; for (let i = 0; i < 7; i++) half = R.answerWord(half, { right: true, how: 'said', checker: 'azure' });
ok(R.baselinePartsDone() === 1, 'half a part is not saved');
p = R.createScanFor('start', Date.now() - 3 * 60000);
ok(p.piece === 1 && p.wordIndex === 16 && p.wordEnd === 32 && p.passageIndex === 1 && p.groups.length === 4 && p.passages.length === 1, 'part 2 starts over at word 17 with part 1 kept');
ok(R.currentWord(p).entry.w === 'notch', 'part 2 first word is notch');
r = run(p, { aloud: 40 });
ok(r.words === 16 && r.s.groups.length === 8 && r.s.passages.length === 2 && r.s.passages[1].passage === 'scan-mine', 'part 2: 16 words, story 2');
ok(R.finishRiftScan(r.s, W2, new Date(), 2) === null && cogs() === 20, 'part 2: no record, 20 cogs in all');
ok(R.scanDue(W3, 2) === null, 'part 3 waits for one more battle');
ok(R.scanDue(W3, 3) === 'start', 'W1-L3 won and played: part 3 due');
p = R.createScanFor('start', Date.now() - 5 * 60000);
ok(p.piece === 2 && R.currentWord(p).entry.w === 'steam' && R.scanPartInfo(p).last, 'part 3 starts at steam and is the last');
r = run(p, { aloud: 40 });
const rec = R.finishRiftScan(r.s, W3, new Date(), 3);
ok(rec && rec.kind === 'scan' && rec.reason === 'start' && rec.scanNo === 1, 'part 3 sends one start record');
ok(rec.groups.length === 12 && rec.passages.length === 3 && rec.stoppedAfter === '', 'record has 12 groups and 3 stories');
ok(rec.wcpmMiddle === 70, 'middle words a minute across the three parts');
ok(rec.minutes >= 11.9 && rec.minutes <= 12.2, `minutes are the parts added up (${rec.minutes})`);
ok(Array.isArray(rec.pieces) && rec.pieces.length === 3, 'record lists the three parts');
ok(rec.pieces.map((x: any) => x.after).join() === 'w1-l1,w1-l2,w1-l3', 'parts after W1-L1, L2, L3');
ok(rec.pieces.map((x: any) => x.battles).join() === '1,2,3', 'battles before each part');
ok(rec.pieces.map((x: any) => x.levelsWon).join() === '1,2,3', 'levels won before each part');
ok(rec.pieces.map((x: any) => x.words).join() === '16,16,16' && rec.pieces.map((x: any) => x.passage).join() === 'scan-dock,scan-mine,scan-ledge', 'words and story per part');
ok(/^\d{4}-\d\d-\d\d$/.test(rec.pieces[0].day), 'part day');
ok(rec.checker.azure === 48, 'checker counts carried across parts');
ok(cogs() === 30 && T.pendingCount() === 1, '30 cogs in all, one record waiting');
ok(R.scanDue(W3, 9) === null && R.baselinePartsDone() === 3, 'after the baseline: nothing due, 3 of 3');
ok(!JSON.parse(mem['rift_runners_scan_v1']).parts[A], 'saved parts cleared after the record');

// ---- 3. re-scans ----
ok(R.scanDue({ ...W3, 'w1-l5': { normal: 2 } }, 10) === null, 'no re-scan after W1-L5');
ok(R.scanDue({ ...W3, 'w2-l5': { normal: 2 } }, 12) === 'after:w2-l5', 'first re-scan after the World 2 boss');
const re = R.createScanFor('after:w2-l5');
ok(re.piece === null && re.wordEnd === 48 && re.passageEnd === 3, 'a re-scan runs whole');
const reRec = R.finishRiftScan(run(re, { aloud: 40 }).s, { ...W3, 'w2-l5': { normal: 2 } }, new Date(), 12);
ok(reRec.reason === 'after:w2-l5' && reRec.groups.length === 12 && !('pieces' in reRec) && cogs() === 30, 'whole re-scan: no parts, no cogs');

// ---- 4. stop rules carry across parts ----
// words stop in part 1 after groups 1 and 2; part 1 still reads story 1; parts 2 and 3 are one story each
reset(); T.setStudentCode(A);
p = R.createScanFor('start');
r = run(p, { wordRight: () => false, aloud: 40 });
ok(r.words === 8 && r.s.stoppedAfter === 'short-o-u-e' && r.s.passages.length === 1, 'part 1: two weak groups stop the words, story 1 still read');
ok(!R.scanPartInfo(r.s).last, 'stories left: not the last part');
R.finishRiftScan(r.s, W1, new Date(), 1);
p = R.createScanFor('start');
ok(p.piece === 1 && p.phase === 'read' && R.currentPassage(p).id === 'scan-mine' && R.scanProgress(p) === 0, 'part 2: story only');
r = run(p, { aloud: 40 });
ok(r.words === 0, 'part 2 has no words');
R.finishRiftScan(r.s, W2, new Date(), 2);
p = R.createScanFor('start'); r = run(p, { aloud: 40 });
const recStop = R.finishRiftScan(r.s, W3, new Date(), 3);
ok(recStop && recStop.groups.length === 2 && recStop.stoppedAfter === 'short-o-u-e' && recStop.passages.length === 3, 'record: 2 groups, stopped, 3 stories');
ok(recStop.missed.length === 8, 'missed words kept');

// weak, then weak at the start of part 2: the weak run carries across parts
reset(); T.setStudentCode(A);
p = R.createScanFor('start');
r = run(p, { wordRight: (i) => i < 12, aloud: 40 }); // groups 1 to 3 strong, group 4 weak
ok(r.s.weakRun === 1 && r.words === 16, 'part 1 ends with one weak group');
R.finishRiftScan(r.s, W1, new Date(), 1);
p = R.createScanFor('start');
r = run(p, { wordRight: () => false, aloud: 40 });
ok(r.words === 4 && r.s.stoppedAfter === 'ng-nk-tch-floss', 'weak run carries: part 2 stops after its first group');

// story 1 read aloud under 10 right ends the stories; words go on
reset(); T.setStudentCode(A);
p = R.createScanFor('start');
r = run(p, { aloud: 6 });
ok(r.s.passagesStopped && r.s.passages.length === 1 && r.s.passages[0].questions.length === 2, 'story 1 under 10: questions asked, stories stop');
R.finishRiftScan(r.s, W1, new Date(), 1);
p = R.createScanFor('start');
ok(p.piece === 1 && p.passageEnd === 2 && p.passagesStopped, 'part 2 knows the stories stopped');
r = run(p, { aloud: 40 });
ok(r.words === 16 && r.s.passages.length === 1, 'part 2: words only');
R.finishRiftScan(r.s, W2, new Date(), 2);
r = run(R.createScanFor('start'), { aloud: 40 });
const recLow = R.finishRiftScan(r.s, W3, new Date(), 3);
ok(recLow.groups.length === 12 && recLow.passages.length === 1 && recLow.wcpmMiddle === 60, 'record: 12 groups, one story');
ok(recLow.pieces.map((x: any) => x.passage).join() === 'scan-dock,,', 'parts 2 and 3 read no story');

// both stopped in part 1: part 1 is the last, the record goes at once
reset(); T.setStudentCode(A);
p = R.createScanFor('start');
r = run(p, { wordRight: () => false, aloud: 3 });
ok(R.scanPartInfo(r.s).last, 'nothing left: part 1 is the last');
const recEarly = R.finishRiftScan(r.s, W1, new Date(), 1);
ok(recEarly && recEarly.pieces.length === 1 && recEarly.groups.length === 2 && recEarly.passages.length === 1, 'record after part 1');
ok(cogs() === 10 && R.scanDue(W3, 5) === null, '10 cogs; no more parts');

// ---- 5. a student who already won W1-L1 to W1-L3 before the code was saved ----
reset(); T.setStudentCode(A);
ok(R.scanDue(W3, 6) === 'start', 'all three won: part 1 due');
R.finishRiftScan(run(R.createScanFor('start')).s, W3, new Date(), 6);
ok(R.scanDue(W3, 6) === null, 'not two parts in a row');
ok(R.scanDue(W3, 7) === 'start', 'next part after one more battle');
ok(R.scanDue(W3) === 'start', 'battles not given: no battle gap check');

// ---- 6. teacher tools ----
reset(); T.setStudentCode(A);
R.finishRiftScan(run(R.createScanFor('start')).s, W1, new Date(), 1);
R.requestTeacherScan();
ok(R.scanDue(W2, 2) === 'teacher' && R.scanDueLabel(W2, 2) === 'Teacher scan', 'teacher scan comes first');
const tw = R.createScanFor('teacher');
ok(tw.piece === null, 'teacher scan runs whole');
R.finishRiftScan(run(tw, { aloud: 40 }).s, W2, new Date(), 2);
ok(R.scanDue(W3, 9) === null && R.baselinePartsDone() === 3, 'a whole teacher scan ends the baseline parts');
ok(cogs() === 10, 'teacher scan pays no cogs');

reset(); T.setStudentCode(A);
R.finishRiftScan(run(R.createScanFor('start')).s, W1, new Date(), 1);
R.skipDueScan(W2);
ok(R.scanDue(W3, 9) === null && !JSON.parse(mem['rift_runners_scan_v1']).parts[A], 'skip drops the rest of the baseline');

// End scan (teacher) during a part: nothing saved, the part stays due
reset(); T.setStudentCode(A);
R.cancelTeacherScan();
ok(R.scanDue(W1, 1) === 'start', 'End scan during part 1: part 1 still due');

// ---- 7. per code on a shared device ----
reset(); T.setStudentCode(A);
R.finishRiftScan(run(R.createScanFor('start')).s, W1, new Date(), 1);
let seq = 0;
let B = T.makeStudentCode('RR', () => ((seq = (seq * 7 + 3) % 97) / 97));
while (B === A) B = T.makeStudentCode('RR', () => ((seq = (seq * 7 + 3) % 97) / 97));
ok(T.normalizeStudentCode(B) === B, 'code B valid');
T.setStudentCode(B);
ok(R.baselinePartsDone() === 0 && R.createScanFor('start').piece === 0, 'B starts at part 1');
T.setStudentCode(A);
ok(R.baselinePartsDone() === 1 && R.createScanFor('start').piece === 1, 'A keeps part 1');

// ---- 8. damaged store ----
reset(); T.setStudentCode(A);
mem['rift_runners_scan_v1'] = JSON.stringify({ bossesDone: [], teacherAsked: false, doneCodes: [], skippedCodes: [], parts: { [A]: { pieces: 'x' } } });
ok(R.scanDue(W1, 1) === 'start' && R.createScanFor('start').piece === 0, 'damaged part entry: start again at part 1');
mem['rift_runners_scan_v1'] = '{bad';
ok(R.scanDue(W1, 1) === 'start', 'damaged store: part 1 due');
mem['rift_runners_scan_v1'] = JSON.stringify({ bossesDone: [], teacherAsked: false, doneCodes: [], skippedCodes: [] });
ok(R.scanDue(W1, 1) === 'start', 'store from before S-261 (no parts): part 1 due');

// ---- 9. text ----
ok(R.SCAN_TEXT.partIntro.length === 3 && R.SCAN_TEXT.partIntroEs.length === 3 && R.SCAN_TEXT.partDoneTitle.length === 2, 'part lines');
ok(R.SCAN_TEXT.cogsLine.includes(String(R.SCAN_PART_COGS)), 'cogs line matches the cogs paid');
const all = JSON.stringify(R.SCAN_TEXT);
ok(!/\u2014/.test(all), 'no em dashes in screen text');

console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
