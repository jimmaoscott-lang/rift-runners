// S-221 unit check: Mr. Scott's Sheet address is in the game. Run from the Studio copy:
//   NEW=<studio copy> node_modules/.bin/tsx s221.test.mts
// After S-221, s217.test.mts reports 49 of 50: its "no address waits" case expects the empty address of S-217. Expected.
const NEW = process.env.NEW || '/home/claude/scratch219';
const ADDR = 'https://script.google.com/macros/s/AKfycbz-6jxW7hroMZRFMZGjFjvOFujPArOnvjd-UWV_DE1EwrAf7WW_ohhXwepj4P9AiYBe/exec';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => (k in mem ? mem[k] : null), setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
ok(T.TEACHERS.RR.address === ADDR, 'RR address is the work Sheet address');
ok(T.cleanAddress(T.TEACHERS.RR.address) === ADDR, 'the address passes the game\'s own address check');
ok(Object.keys(T.TEACHERS).join() === 'RR', 'still one teacher (RR)');
ok(T.reportStatus().address === 'none', 'no code: Sending to says No address yet');
T.setStudentCode('RR-BCRH');
ok(T.sendAddressFor(T.loadReportStore(), 'RR-BCRH') === ADDR, 'an RR code sends to the work Sheet');
ok(T.reportStatus().address === 'teacher', 'status: Teacher Sheet');
T.startBattleLog('w2-l1', 'normal', Date.now() - 300000);
T.logForgedWord({ w: 'ship', pattern: 'sh', kind: 'real', firstTry: true, checker: 'tap' });
T.finishBattleLog({ win: true, stars: 3, waves: 7, anchor: 90, words: 1, firstTry: 1, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} });
const urls: string[] = [];
let r = await T.sendPending(async (u: any, init: any) => { urls.push(String(u)); const b = JSON.parse(init.body); return new Response(JSON.stringify({ ok: true, got: b.records.map((x: any) => x.id) })); });
ok(r.sent === 1 && r.left === 0 && urls.length === 1 && urls[0] === ADDR, `record posted to the work Sheet (${urls[0]})`);
// a test address still overrides on this device, and Clear goes back to the work Sheet
const test = 'https://script.google.com/macros/s/AKfycbx1234567890abcdefghijklmnop/exec';
T.setTestAddress(test);
ok(T.reportStatus().address === 'test' && T.sendAddressFor(T.loadReportStore(), 'RR-BCRH') === test, 'test address overrides');
T.setTestAddress('');
ok(T.reportStatus().address === 'teacher' && T.sendAddressFor(T.loadReportStore(), 'RR-BCRH') === ADDR, 'Clear: back to the work Sheet');
T.setStudentCode(null);
ok(T.reportStatus().address === 'none', 'code removed: nothing sends');
console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
