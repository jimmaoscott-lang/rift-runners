// S-225 unit check: Teacher Mode can pause sending records. Run from the Studio copy:
//   NEW=<studio copy> node_modules/.bin/tsx s225.test.mts
const NEW = process.env.NEW || '/home/claude/scratch225';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => (k in mem ? mem[k] : null), setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const good = (urls: string[]) => async (u: any, init: any) => { urls.push(String(u)); const b = JSON.parse(init.body); return new Response(JSON.stringify({ ok: true, got: b.records.map((x: any) => x.id) })); };
const level = (w: string) => {
  T.startBattleLog(w, 'normal', Date.now() - 300000);
  T.logForgedWord({ w: 'ship', pattern: 'sh', kind: 'real', firstTry: true, checker: 'tap' });
  T.finishBattleLog({ win: true, stars: 3, waves: 7, anchor: 90, words: 1, firstTry: 1, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} });
};
ok(T.reportStatus().paused === false && T.isReportPaused() === false, 'new device: not paused');
T.setStudentCode('RR-BCRH');
// pause, then play: records queue, nothing is posted
T.setReportPaused(true);
ok(T.isReportPaused() && T.reportStatus().paused, 'paused shows in the status');
level('w1-l1'); level('w1-l2');
ok(T.reportStatus().waiting === 2, 'while paused, finished levels still queue (2 waiting)');
const urls: string[] = [];
let r = await T.sendPending(good(urls));
ok(urls.length === 0 && r.sent === 0 && r.left === 2 && r.error === T.PAUSED_MESSAGE, 'while paused, Send now posts nothing and says paused');
const st = T.loadReportStore();
ok(st.lastError === '' && st.failStreak === 0 && st.queue.length === 2, 'pausing is not a failure: no problem line, no retry count, queue intact');
ok(T.copyReportText().includes('2 waiting, sending paused') && T.copyReportText().split('\n').filter((l: string) => l.startsWith('RR1 ')).length === 2, 'Copy report still works while paused and says so');
// the pause survives a reload (stored on the device)
const raw = JSON.parse(mem['rift_runners_report_v1']);
ok(raw.paused === true, 'saved in the report store');
ok(T.loadReportStore().paused === true, 'reload keeps the pause');
// a student code change or a scan does not clear the pause
T.setStudentCode('RR-BCRJ');
ok(T.isReportPaused(), 'changing the code keeps the pause');
T.setStudentCode('RR-BCRH');
// resume: waiting records go out
T.setReportPaused(false);
ok(!T.isReportPaused() && !T.reportStatus().paused, 'resumed');
r = await T.sendPending(good(urls));
ok(r.sent === 2 && r.left === 0 && urls.length === 1, 'after Resume, Send now posts both waiting records');
// pausing mid-queue with a full queue keeps scans
T.setReportPaused(true);
for (let i = 0; i < 305; i++) level('w1-l1');
ok(T.reportStatus().waiting === 300, 'a long pause keeps the newest 300 (same cap as before)');
T.setReportPaused(false);
// old store without the field loads as not paused
mem['rift_runners_report_v1'] = JSON.stringify({ code: 'RR-BCRH', asked: true, dev: 'ABC123', seq: 1, queue: [], sent: [], scans: 0, testAddress: '' });
ok(T.loadReportStore().paused === false, 'a store from before S-225 loads as not paused');
// damaged value
mem['rift_runners_report_v1'] = JSON.stringify({ code: 'RR-BCRH', paused: 'yes' });
ok(T.loadReportStore().paused === false, 'a damaged paused value counts as not paused');
// the address checks still work
ok(T.reportStatus().address === 'teacher', 'address unchanged');
console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
