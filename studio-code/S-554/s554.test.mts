// S-554 unit check: the end scan in the same three parts, after W8-L1, L2 and L3, done before the final boss.
// Run from a Studio copy: node_modules/.bin/tsx <this file>. SNAP=1 prints the saved games the browser test uses.
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => (k in mem ? mem[k] : null), setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const R: any = await import(`${process.cwd()}/src/lib/riftScan.ts`);
const T: any = await import(`${process.cwd()}/src/lib/teacherReport.ts`);
const SH: any = await import(`${process.cwd()}/src/lib/shop.ts`);
let pass = 0, fail = 0;
const ok = (c: any, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const W = (...ids: string[]) => Object.fromEntries(ids.map((id) => [id, { normal: 2 }]));
const ONE = ['w1-l1', 'w1-l2', 'w1-l3'], END = ['w8-l1', 'w8-l2', 'w8-l3'];
const wipe = () => { for (const k of Object.keys(mem)) delete mem[k]; T.setStudentCode('RR-BCRH'); };
const seen: string[] = [];
function run(x: any, right = true, log?: string[]) { for (let i = 0; i < 300 && x.phase !== 'done'; i++) {
  if (x.phase === 'words') { log?.push(R.currentWord(x).entry.w); x = R.answerWord(x, { right, how: 'said', checker: 'azure' }); }
  else if (x.phase === 'read') { log?.push(R.currentPassage(x).id); x = R.passageRead(x, { mode: 'aloud', right: right ? 45 : 5, total: 50, wcpm: right ? 70 : 8 }); }
  else x = R.answerQuestion(x, R.currentQuestion(x).choices[0]); } return x; }
const part = (kind: string, w: any, b: number, right = true, log?: string[]) => R.finishRiftScan(run(R.createScanFor(kind), right, log), w, new Date(), b);
const first = (log?: string[]) => { let r; for (let k = 0; k < 3; k++) r = part('start', W(...ONE.slice(0, k + 1)), k + 1, true, log); return r; };

const snaps: any[] = [];
wipe(); snaps.push({ ...mem });
{ const a: string[] = [], b: string[] = [];
  for (let k = 0; k < 3; k++) { part('start', W(...ONE.slice(0, k + 1)), k + 1, true, a); snaps.push({ ...mem }); }
  const mid = W(...ONE, 'w1-l5', 'w4-l5', 'w7-l5');
  ok(R.scanDue(mid, 40) === null && R.scanDueLabel(mid, 40) === 'No', 'nothing due between the two scans');
  const cogs = SH.loadShop().cogs; let rec: any = null;
  for (let k = 0; k < 3; k++) {
    const w = W(...ONE, 'w7-l5', ...END.slice(0, k + 1));
    if (k) ok(R.scanDue(w, 40 + k) === null, `end part ${k + 1} waits for one more battle`);
    if (k) ok(R.scanDue(W(...ONE, ...END.slice(0, k)), 90) === null, `end part ${k + 1} waits for its level's win`);
    ok(R.scanDue(w, 41 + k) === 'end', `end part ${k + 1} due`); ok(R.scanDueLabel(w, 41 + k) === `End scan part ${k + 1} of 3`, 'teacher label');
    const s = R.createScanFor('end'); ok(s.piece === k && R.scanPartInfo(s).last === (k === 2), 'part info');
    rec = part('end', w, 41 + k, true, b); ok((rec !== null) === (k === 2), 'one record, after the last part'); snaps.push({ ...mem });
  }
  ok(JSON.stringify(a) === JSON.stringify(b) && a.length === 51, 'the end scan is the same 48 words and 3 stories in the same order');
  ok(rec.reason === 'end' && rec.scanNo === 2 && rec.groups.length === 12 && rec.passages.length === 3 && rec.wcpmMiddle === 70, 'end record');
  ok(JSON.stringify(rec.pieces.map((p: any) => p.after)) === JSON.stringify(END), 'its three levels are in the record');
  ok(SH.loadShop().cogs === cogs + 30, '10 cogs a part');
  ok(R.scanDue(W(...ONE, ...END, 'w8-l4'), 99) === null && R.scanDue(W(...ONE, ...END, 'w8-l4', 'w8-l5'), 99) === null, 'nothing due before or after the final boss');
  ok(T.loadReportStore().scans === 2, 'two scans in all'); }
// A weak reader: stop rules carry across the end parts too.
wipe(); first(); { const w = W(...ONE, 'w8-l1'); const r = part('end', w, 50, false); ok(r && r.reason === 'end' && r.groups.length === 2 && r.passages.length === 1, 'stop rules end the scan in part 1, one record'); ok(R.scanDue(W(...ONE, ...END), 60) === null, 'nothing after it'); }
// A closed part starts over; a teacher may run or skip.
wipe(); first(); ok(R.scanDue(W(...ONE, 'w8-l1'), 50) === 'end' && R.createScanFor('end').wordIndex === 0, 'a part closed early starts over');
R.requestTeacherScan(); ok(R.scanDue(W(...ONE, 'w8-l1'), 50) === 'teacher', 'teacher scan first'); R.skipDueScan(W(...ONE, 'w8-l1')); ok(R.scanDue(W(...ONE, 'w8-l1'), 50) === 'end', 'taking back a teacher scan keeps the end scan');
R.skipDueScan(W(...ONE, 'w8-l1')); ok(R.scanDue(W(...ONE, ...END), 60) === null, 'teacher skip ends the end scan');
wipe(); first(); R.requestTeacherScan(); { const r = part('teacher', W(...ONE, 'w5-l1'), 30); ok(r.reason === 'teacher' && r.groups.length === 12 && !r.pieces, 'whole teacher scan in World 5'); ok(R.scanDue(W(...ONE, 'w8-l1'), 50) === 'end', 'the end scan still comes'); }
R.requestTeacherScan(); part('teacher', W(...ONE, 'w8-l1'), 50); ok(R.scanDue(W(...ONE, ...END), 60) === null, 'a whole teacher scan in World 8 is the end scan');
// A teacher's device with World 8 won and no first scan yet: first scan only, never six parts.
wipe(); { const w = W(...ONE, ...END); let r: any; for (let k = 0; k < 3; k++) { ok(R.scanDue(w, 80 + k) === 'start', 'first scan first'); r = part('start', w, 80 + k); } ok(r.reason === 'start' && R.scanDue(w, 99) === null, 'no end scan on top'); }
wipe(); R.skipDueScan(W('w1-l1')); ok(R.scanDue(W(...ONE), 9) === null && R.scanDue(W(...ONE, 'w8-l1'), 50) === 'end', 'first scan skipped: the end scan still comes');
// Two codes on one device, no code, an old save.
wipe(); first(); part('end', W(...ONE, 'w8-l1'), 50); T.setStudentCode(T.makeStudentCode ? T.makeStudentCode('RR') : 'RR-7K4M'); ok(R.scanDue(W(...ONE, ...END), 60) !== 'end', 'another code gets its own first scan');
for (const k of Object.keys(mem)) delete mem[k]; ok(R.scanDue(W(...ONE, ...END), 60) === null, 'no code, no scan');
wipe(); first(); { const st = JSON.parse(mem['rift_runners_scan_v1']); delete st.endParts; delete st.endDoneCodes; mem['rift_runners_scan_v1'] = JSON.stringify(st); ok(R.scanDue(W(...ONE, 'w8-l1'), 50) === 'end', 'a save from before S-554 works'); }
if (process.env.SNAP) console.log(JSON.stringify({ stores: snaps, words: R.SCAN_WORDS.map((w: any) => w.entry.w), text: R.SCAN_TEXT, stories: R.SCAN_PASSAGES.map((p: any) => p.sentences[0]) }));
else console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
