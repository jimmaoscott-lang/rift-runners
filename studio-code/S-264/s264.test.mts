// S-264 unit check: only two scans (the baseline in three parts, and one end scan). No re-scan after boss levels.
// Run from a Studio copy: NEW=<studio copy> node_modules/.bin/tsx s264.test.mts
const NEW = process.env.NEW || '.';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => (k in mem ? mem[k] : null), setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const R = await import(`${NEW}/src/lib/riftScan.ts`);
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const W = (...ids: string[]) => Object.fromEntries(ids.map((id) => [id, { normal: 2 }]));
function run(s: any) { let x = s; for (let i = 0; i < 300 && x.phase !== 'done'; i++) {
  if (x.phase === 'words') x = R.answerWord(x, { right: true, how: 'said', checker: 'azure' });
  else if (x.phase === 'read') x = R.passageRead(x, { mode: 'aloud', right: 45, total: 50, wcpm: 70 });
  else x = R.answerQuestion(x, R.currentQuestion(x).choices[0]); } return x; }
T.setStudentCode('RR-BCRH');
ok(Array.isArray(R.SCAN_AFTER_BOSSES) && R.SCAN_AFTER_BOSSES.length === 0, 'no boss level brings a scan yet');
for (let k = 0; k < 3; k++) R.finishRiftScan(run(R.createScanFor('start')), W(...['w1-l1', 'w1-l2', 'w1-l3'].slice(0, k + 1)), new Date(), k + 1);
ok(T.loadReportStore().scans === 1 && R.baselinePartsDone() === 3, 'baseline done in three parts, one record');
const all = W('w1-l1', 'w1-l2', 'w1-l3', 'w1-l5', 'w2-l5', 'w3-l6', 'w4-l5', 'w5-l1', 'w5-l3');
ok(R.scanDue(all, 40) === null, 'no re-scan after the World 1 to 4 bosses');
ok(R.scanDueLabel(all, 40) === 'No', 'teacher label: No');
R.requestTeacherScan();
ok(R.scanDue(all, 40) === 'teacher', 'teacher starts the end scan');
const end = R.createScanFor('teacher');
ok(end.piece === null && end.wordEnd === 48 && end.passageEnd === 3, 'end scan: the same test, whole');
const rec = R.finishRiftScan(run(end), all, new Date(), 40);
ok(rec && rec.reason === 'teacher' && rec.scanNo === 2 && rec.groups.length === 12 && rec.passages.length === 3 && !('pieces' in rec), 'end scan record: scan 2, 12 groups, 3 stories');
ok(R.scanDue(all, 41) === null, 'nothing due after the end scan');
console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
