// S-222 unit check: each code gets its own first scan; old stores carry over once; End scan takes back a teacher scan.
// Run from the Studio copy: NEW=<studio copy> node_modules/.bin/tsx s222.test.mts
const NEW = process.env.NEW || '/home/claude/scratch222';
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
const SK = 'rift_runners_scan_v1';
const scans = (n: number) => { const s = T.loadReportStore(); s.scans = n; T.saveReportStore(s); };
const store = () => JSON.parse(mem[SK] || 'null');
let seq = 0;
const code = () => T.makeStudentCode('RR', () => ((seq = (seq * 7 + 3) % 97) / 97));
const A = 'RR-BCRH';
let B = code(); while (B === A) B = code();
ok(T.normalizeStudentCode(B) === B, `second test code is valid (${B})`);

// 1. fresh device
reset(); T.setStudentCode(A);
ok(R.scanDue({}) === 'start', 'fresh device, code A: start');

// 2. a finished scan for A, then B on the same device gets its own start
const s = R.createScan('start');
const fin = (st: any) => { let x = st; for (let i = 0; i < 60 && x.phase !== 'done'; i++) {
  if (x.phase === 'words') x = R.answerWord(x, { right: false, how: 'tap', checker: 'tap', picked: 'zzz' });
  else if (x.phase === 'read') x = R.passageRead(x, { mode: 'tap' });
  else if (x.phase === 'questions') x = R.answerQuestion(x, 'zzz'); }
  return x; };
const done = fin(s);
ok(done.phase === 'done', 'a scan runs to done');
R.finishRiftScan(done, {});
ok(R.scanDue({}) === null, 'after A finished: nothing due for A');
T.setStudentCode(B);
ok(R.scanDue({}) === 'start', 'B on the same device: its own start scan');
T.setStudentCode(A);
ok(R.scanDue({}) === null, 'back to A: still nothing due');

// 3. teacher skip is per code
reset(); T.setStudentCode(A); R.skipDueScan({});
ok(R.scanDue({}) === null, 'A skipped: nothing due');
T.setStudentCode(B);
ok(R.scanDue({}) === 'start', 'B after A was skipped: start');

// 4. End scan (teacher) takes back a teacher scan only
reset(); T.setStudentCode(A); R.finishRiftScan(fin(R.createScan('start')), {});
R.requestTeacherScan();
ok(R.scanDue({}) === 'teacher', 'teacher asked: teacher');
R.cancelTeacherScan();
ok(R.scanDue({}) === null, 'End scan: the teacher scan is gone, nothing due');
reset(); T.setStudentCode(A); R.requestTeacherScan(); R.cancelTeacherScan();
ok(R.scanDue({}) === 'start', 'End scan before a first scan: the start scan stays due');
reset(); T.setStudentCode(A); R.finishRiftScan(fin(R.createScan('start')), {});
R.requestTeacherScan(); R.cancelTeacherScan();
ok(R.scanDue({ 'w1-l5': { normal: 3 } }) === 'after:w1-l5', 'End scan: a boss re-scan stays due');

// 5. old store from the first S-219 build (startSkipped, no code lists)
reset(); T.setStudentCode(A); scans(1);
mem[SK] = JSON.stringify({ bossesDone: [], teacherAsked: false, startSkipped: false });
ok(R.scanDue({}) === null, 'old store, a scan made with code A: A is not asked again');
ok(JSON.stringify(store().doneCodes) === JSON.stringify([A]) && !('startSkipped' in store()), 'old store changed to the new form once');
T.setStudentCode(B);
ok(R.scanDue({}) === 'start', 'old store: a new code B gets its start scan');
reset(); T.setStudentCode(A); scans(0);
mem[SK] = JSON.stringify({ bossesDone: [], teacherAsked: false, startSkipped: true });
ok(R.scanDue({}) === null && JSON.stringify(store().skippedCodes) === JSON.stringify([A]), 'old store, skipped: A stays skipped');
T.setStudentCode(B);
ok(R.scanDue({}) === 'start', 'old store skipped: B gets its start scan');
reset(); T.setStudentCode(A); scans(0);
mem[SK] = JSON.stringify({ bossesDone: ['w1-l5'], teacherAsked: true, startSkipped: false });
ok(R.scanDue({}) === 'teacher' && JSON.stringify(store().bossesDone) === '["w1-l5"]', 'old store: teacher ask and bosses kept');
R.cancelTeacherScan();
ok(R.scanDue({}) === 'start', 'old store with no scans: start still due');
reset(); mem[SK] = '{bad json';
T.setStudentCode(A);
ok(R.scanDue({}) === 'start', 'damaged store: start');
console.log(`${pass} of ${pass + fail} passed`);
