// S-219 unit check. Run from the Studio copy: NEW=<studio copy> node_modules/.bin/tsx s219.test.mts
// Optional: DOC=<director repo>/docs/RIFT-SCAN.md (default below) to check words and passages against the design.
import { readFileSync } from 'node:fs';
const NEW = process.env.NEW || '/home/claude/scratch219';
const DOC = process.env.DOC || '/home/user/rift-runners/docs/RIFT-SCAN.md';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = {
  getItem: (k: string) => (k in mem ? mem[k] : null),
  setItem: (k: string, v: string) => { mem[k] = String(v); },
  removeItem: (k: string) => { delete mem[k]; },
};
const R = await import(`${NEW}/src/lib/riftScan.ts`);
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const reset = () => { for (const k of Object.keys(mem)) delete mem[k]; };

// ---------- data against the design (docs/RIFT-SCAN.md) ----------
const doc = readFileSync(DOC, 'utf8');
const rows = [...doc.matchAll(/^\| ([a-z0-9-]+) \| [^|]+\| ([a-z]+), ([a-z]+) \| ([a-z]+), ([a-z]+) \|$/gm)];
ok(rows.length === 12, `doc table has 12 groups (${rows.length})`);
ok(R.SCAN_WORDS.length === 48, '48 words');
ok(JSON.stringify(R.SCAN_GROUP_IDS) === JSON.stringify(rows.map((r) => r[1])), 'group ids and order match the doc');
let orderOk = true, docOk = true;
rows.forEach((r, gi) => {
  const ws = R.SCAN_WORDS.slice(gi * 4, gi * 4 + 4);
  if (ws.map((w: any) => w.made).join() !== 'false,true,false,true') orderOk = false;
  if (ws.map((w: any) => w.entry.w).join() !== [r[2], r[4], r[3], r[5]].join()) docOk = false;
  if (!ws.every((w: any) => w.group === r[1])) docOk = false;
});
ok(orderOk, 'each group: real, made-up, real, made-up (made-up from the game data)');
ok(docOk, 'words match the doc table in that order');
ok(R.SCAN_WORDS.every((w: any) => w.pattern && w.entry.options.length === 2), 'every word has a pattern and two tap choices');
ok(R.SCAN_WORDS.find((w: any) => w.entry.w === 'cab').pattern === 'a' && R.SCAN_WORDS.find((w: any) => w.entry.w === 'snew').pattern === 'ew', 'patterns: World 1 vowel, later pattern keys');
const docPass = [...doc.matchAll(/<!-- check: w3-boss Scan passage \d \(([a-z-]+)\) -->\n([\s\S]*?)\n<!-- end check -->/g)];
ok(docPass.length === 3, 'doc has 3 passages');
ok(docPass.every((m, i) => R.SCAN_PASSAGES[i].id === m[1] && R.SCAN_PASSAGES[i].sentences.join(' ') === m[2].trim()), 'passage ids and text match the doc exactly');
const docQ = doc.match(/<!-- check: w3-boss Scan questions -->\n([\s\S]*?)\n<!-- end check -->/)![1].trim().split('\n');
const flatQ = R.SCAN_PASSAGES.flatMap((p: any) => p.questions);
ok(docQ.length === 6 && flatQ.every((q: any, i: number) => {
  const line = docQ[i];
  const [first, ...rest] = line.split('? ');
  const ch = rest.join('? ').split('. ').map((s: string) => s.replace(/\.$/, ''));
  return q.q === first + '?' && q.choices.map((c: string) => c.replace(/\.$/, '')).join('|') === ch.join('|');
}), 'questions and choices match the doc (right answer first)');
ok(flatQ.map((q: any) => q.type).join() === 'detail,inference,detail,inference,detail,inference', 'each passage: detail then inference');
ok(R.SCAN_PASSAGES.map(R.passageWordCount).join() === '52,52,50' || R.SCAN_PASSAGES.every((p: any) => { const n = R.passageWordCount(p); return n >= 50 && n <= 52; }), `passages 50 to 52 words (${R.SCAN_PASSAGES.map(R.passageWordCount)})`);

// clips: every word a student can tap has a clip, apart from the 12 new ones
const man = JSON.parse(readFileSync(`${NEW}/public/assets/audio/words/manifest.json`, 'utf8')).en;
const noClip = R.scanClipWords().filter((w: string) => !man[w]);
// Before S-219 the 12 new words had no clip; once S-219 is in the Studio every word has one.
ok(noClip.length === 0 || JSON.stringify(noClip) === JSON.stringify(R.SCAN_NEW_CLIPS), `words with no clip: none, or exactly SCAN_NEW_CLIPS (${noClip})`);

// tap choices
let seed = 11; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
ok(R.SCAN_WORDS.every((w: any) => { const c = R.wordChoices(w, rnd); return c.length === 3 && new Set(c).size === 3 && c.includes(w.entry.w); }), 'tap choices: the word plus its two, all different');
ok(flatQ.every((q: any) => { const c = R.questionChoices(q, rnd); return c.length === 3 && q.choices.every((x: string) => c.includes(x)); }), 'question choices shuffled, all three kept');

// ---------- the word check ----------
const say = (s: any, right: boolean) => R.answerWord(s, { right, how: 'said', checker: 'azure' });
let s = R.createScan('start', 1000);
ok(s.phase === 'words' && R.currentWord(s).entry.w === 'cab', 'starts on cab');
for (let i = 0; i < 48; i++) s = say(s, true);
ok(s.phase === 'read' && s.groups.length === 12 && s.stoppedAfter === '' && s.missed.length === 0, 'all right: 12 groups, on to the stories');
ok(s.groups.every((g: any) => g.real.join() === '2,2' && g.made.join() === '2,2'), 'group counts 2 of 2 and 2 of 2');
ok(s.checker.azure === 48, 'checker counts');
ok(R.answerWord(s, { right: true, how: 'said', checker: 'azure' }) === s, 'answers after the word check are ignored');

// heard first counts as not right
s = R.createScan('start');
s = R.markHeard(s);
s = say(s, true);
ok(s.wordRight[0] === false && s.missed[0].w === 'cab' && s.missed[0].heard === true && s.missed[0].how === 'said', 'heard first: not right, missed says heard');
ok(s.heard === false, 'heard clears for the next word');
// tap pick recorded
s = R.answerWord(s, { right: false, how: 'tap', checker: 'tap', picked: 'buf' });
ok(s.missed[1].w === 'baf' && s.missed[1].made === true && s.missed[1].picks.join() === 'buf' && s.missed[1].p === 'a', 'tap miss: the wrong pick is recorded');

// stop rule: group 1 fine, groups 2 and 3 weak -> stops after group 3
s = R.createScan('start');
for (let i = 0; i < 4; i++) s = say(s, i !== 3); // 3 right
for (let i = 0; i < 4; i++) s = say(s, i === 0); // 1 right (weak)
ok(s.phase === 'words', 'one weak group does not stop');
for (let i = 0; i < 4; i++) s = say(s, false); // 0 right (weak)
ok(s.phase === 'read' && s.stoppedAfter === 'digraphs' && s.groups.length === 3, 'two weak groups in a row stop after the second (digraphs)');
// weak, strong, weak does not stop
s = R.createScan('start');
for (let i = 0; i < 4; i++) s = say(s, false);
for (let i = 0; i < 4; i++) s = say(s, i < 2); // 2 right: not weak
for (let i = 0; i < 4; i++) s = say(s, false);
ok(s.phase === 'words' && s.weakRun === 1, 'weak, then 2 right, then weak: keeps going');

ok(R.listenOutcome('match') === 'right' && R.listenOutcome('miss') === 'wrong' && R.listenOutcome('nothing') === 'again' && R.listenOutcome('again') === 'again'
  && R.listenOutcome('down') === 'tap' && R.listenOutcome('switch') === 'tap' && R.listenOutcome('tapcheck') === 'tap', 'mic outcomes');

// ---------- the stories ----------
const toRead = () => { let x = R.createScan('start', Date.now() - 12 * 60000); for (let i = 0; i < 48; i++) x = say(x, true); return x; };
s = toRead();
ok(R.currentPassage(s).id === 'scan-dock' && R.currentQuestion(s) === null, 'first story: scan-dock, no question yet');
s = R.passageRead(s, { mode: 'aloud', right: 8, total: 52, wcpm: 30 });
ok(s.phase === 'questions' && R.currentQuestion(s).type === 'detail', 'after reading: the detail question');
s = R.answerQuestion(s, 'a lamp');
ok(R.currentQuestion(s).type === 'inference', 'then the inference question');
s = R.answerQuestion(s, 'It was a gift.');
ok(s.phase === 'done' && s.passages.length === 1, 'story 1 aloud under 10 right: stories 2 and 3 skipped');
ok(s.passages[0].questions.map((q: any) => `${q.type}:${q.right}`).join() === 'detail:true,inference:false', 'question results');

s = toRead();
s = R.passageRead(s, { mode: 'tap' });
s = R.answerQuestion(R.answerQuestion(s, 'a lamp'), 'It was not safe.');
ok(s.phase === 'read' && R.currentPassage(s).id === 'scan-mine', 'tap read of story 1 does not stop: story 2 next');
ok(s.passages[0].mode === 'tap' && s.passages[0].wcpm === null && s.passages[0].total === 0, 'tap story: no words a minute');

const fullRun = (wcpms: Array<number | null>) => {
  let x = toRead();
  for (const w of wcpms) {
    x = R.passageRead(x, w === null ? { mode: 'tap' } : { mode: 'aloud', right: 48, total: 52, wcpm: w });
    x = R.answerQuestion(R.answerQuestion(x, 'zzz'), 'zzz');
  }
  return x;
};
s = fullRun([60, 80, 70]);
ok(s.phase === 'done' && s.passages.length === 3, 'three stories, then done');
ok(R.scanProgress(R.createScan('x')) === 0 && R.scanProgress(s) === 1, 'progress 0 to 1');
{ let x = R.createScan('x'); let last = -1, mono = true; for (let i = 0; i < 48; i++) { const p = R.scanProgress(x); if (p < last) mono = false; last = p; x = say(x, true); }
  for (let k = 0; k < 3; k++) { for (const f of [() => R.passageRead(x, { mode: 'tap' }), () => R.answerQuestion(x, 'a'), () => R.answerQuestion(x, 'b')]) { const p = R.scanProgress(x); if (p < last) mono = false; last = p; x = f(); } }
  ok(mono && x.phase === 'done', 'progress never goes back'); }

// ---------- records and when a scan is due ----------
reset();
const wins0 = {};
ok(R.scanDue(wins0) === null, 'no code: no scan due');
ok(R.finishRiftScan(fullRun([60, 80, 70]), wins0) === null && T.pendingCount() === 0, 'no code: no record kept');
T.setStudentCode('RR-BCRH');
ok(R.scanDue(wins0) === 'start', 'code, no scan yet: start');
const rec = R.finishRiftScan(fullRun([60, 80, 70]), wins0);
ok(rec && rec.kind === 'scan' && rec.code === 'RR-BCRH' && rec.scanNo === 1 && rec.reason === 'start', 'scan record: kind, code, number, reason');
ok(rec.wcpmMiddle === 70, `middle of 60, 80, 70 is 70 (${rec.wcpmMiddle})`);
ok(rec.groups.length === 12 && rec.passages.length === 3 && rec.checker.azure === 48, 'groups, passages, checker in the record');
ok(rec.minutes >= 11.9 && rec.minutes <= 12.1, `minutes (${rec.minutes})`);
const allowed = ['v', 'id', 'code', 'dev', 'kind', 'at', 'tz', 'scanNo', 'reason', 'minutes', 'groups', 'stoppedAfter', 'missed', 'passages', 'wcpmMiddle', 'checker'];
ok(Object.keys(rec).every((k) => allowed.includes(k)), `only format fields (${Object.keys(rec).filter((k) => !allowed.includes(k))})`);
ok(T.pendingCount() === 1 && T.loadReportStore().queue[0].kind === 'scan', 'queued to send');
ok(R.scanDue(wins0) === null, 'after the start scan: nothing due');
ok(R.finishRiftScan(fullRun([null, 50]), wins0).wcpmMiddle === 50, 'one aloud story: that one');
ok(R.finishRiftScan(fullRun([90, 50, null]), wins0).wcpmMiddle === 50, 'two aloud stories: the lower one');
ok(R.finishRiftScan(fullRun([null, null, null]), wins0).wcpmMiddle === null, 'all tap: no middle number');
const w1 = { 'w1-l5': { easy: 1 } };
ok(R.scanDue(w1) === 'after:w1-l5', 'first W1 boss win: re-scan due');
ok(R.scanDue({ 'w1-l5': { easy: 0 } }) === null, 'a boss entry with 0 wins is not a win');
ok(R.scanDue({ 'w1-l4': { hard: 1 } }) === null, 'a non-boss win brings no scan');
const r2 = R.finishRiftScan(fullRun([60, 60, 60]), w1);
ok(r2.reason === 'after:w1-l5' || r2.reason === 'start', 'reason passed through');
ok(R.scanDue(w1) === null, 'after the re-scan: nothing due');
const w12 = { 'w1-l5': { easy: 1 }, 'w2-l5': { normal: 1 }, 'w3-l6': { hard: 2 } };
ok(R.scanDue(w12) === 'after:w3-l6', 'two new bosses: one re-scan, named for the latest');
R.finishRiftScan(fullRun([60, 60, 60]), w12);
ok(R.scanDue(w12) === null, 'one scan clears both');
R.requestTeacherScan();
ok(R.scanDue(w12) === 'teacher', 'teacher asked: due');
R.skipDueScan(w12);
ok(R.scanDue(w12) === null, 'teacher skipped: not due');
// a student whose first scan comes after bosses were already won gets no re-scan right after
reset(); T.setStudentCode('RR-BCRH');
const wAll = { 'w1-l5': { easy: 1 }, 'w2-l5': { easy: 1 }, 'w4-l5': { expert: 1 } };
ok(R.scanDue(wAll) === 'start', 'existing wins, no scan yet: start first');
R.finishRiftScan(fullRun([60, 60, 60]), wAll);
ok(R.scanDue(wAll) === null, 'start scan marks bosses already won as done');
// teacher skip of the start scan
reset(); T.setStudentCode('RR-BCRH');
R.skipDueScan({});
ok(R.scanDue({}) === null && R.scanDue({ 'w1-l5': { easy: 1 } }) === 'after:w1-l5', 'start skipped by a teacher; a later boss still brings a scan');
// stop-rule record
reset(); T.setStudentCode('RR-BCRH');
{ let x = R.createScan('start'); for (let i = 0; i < 8; i++) x = R.answerWord(x, { right: false, how: 'tap', checker: 'tap', picked: R.currentWord(x).entry.options[0] });
  x = R.passageRead(x, { mode: 'aloud', right: 5, total: 52, wcpm: 12 }); x = R.answerQuestion(R.answerQuestion(x, 'a stone'), 'It was not safe.');
  const r = R.finishRiftScan(x, {});
  ok(r.stoppedAfter === 'short-o-u-e' && r.groups.length === 2 && r.missed.length === 8 && r.missed.every((m: any) => m.picks.length === 1), 'stop-rule record: stoppedAfter, 2 groups, 8 missed with picks');
  ok(r.passages.length === 1 && r.wcpmMiddle === 12 && r.checker.tap === 8, 'one story, middle 12, tap count 8'); }
// a new code on the same device gets its own first scan (a teacher's test code does not use it up)
reset(); T.setStudentCode('RR-BCRH');
R.finishRiftScan(fullRun([60, 60, 60]), {});
ok(R.scanDue({}) === null, 'test code scanned: nothing due');
const other = T.makeStudentCode('RR');
T.setStudentCode(other);
ok(R.scanDue({}) === 'start', 'a different code on the same device: its own start scan');
R.finishRiftScan(fullRun([60, 60, 60]), {});
ok(R.scanDue({}) === null, 'after it: nothing due');
T.setStudentCode('RR-BCRH');
ok(R.scanDue({}) === null, 'back to the first code: still done');
// damaged scan store
mem['rift_runners_scan_v1'] = '{bad json';
ok(R.scanDue({}) === null || typeof R.scanDue({}) === 'string', 'damaged scan store does not throw');

console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
