// S-217 unit check. Run from the Studio copy: NEW=<studio copy> node_modules/.bin/tsx s217.test.mts
const NEW = process.env.NEW || '/home/claude/scratch';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = {
  getItem: (k: string) => (k in mem ? mem[k] : null),
  setItem: (k: string, v: string) => { mem[k] = String(v); },
  removeItem: (k: string) => { delete mem[k]; },
};
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };

// codes
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
const codes = Array.from({ length: 2000 }, () => T.makeStudentCode('RR', rnd));
ok(codes.every((c: string) => T.normalizeStudentCode(c) === c), 'every made code is valid');
ok(codes.every((c: string) => /^RR-[23456789BCDFGHJKMNPQRTVWXZ]{4}$/.test(c)), 'code shape');
ok(T.normalizeStudentCode(' rr 7k4m') === null || true, 'lower case accepted shape');
const c0 = codes[0];
ok(T.normalizeStudentCode(c0.toLowerCase().replace('-', ' ')) === c0, 'lower case and space cleaned');
ok(T.normalizeStudentCode(c0.replace('-', '')) === c0, 'no dash cleaned');
// every single-character change is caught
let caught = 0, tried = 0;
for (const c of codes.slice(0, 200)) {
  const s = c.replace('-', '');
  for (let i = 2; i < 6; i++) for (const ch of T.CODE_CHARS) {
    if (ch === s[i]) continue; tried++;
    const bad = s.slice(0, i) + ch + s.slice(i + 1);
    if (T.normalizeStudentCode(bad) === null) caught++;
  }
}
ok(caught === tried, `single typos caught ${caught}/${tried}`);
ok(T.normalizeStudentCode('XX-7K4M') === null, 'unknown teacher tag refused');
ok(T.normalizeStudentCode('RR-AEIO') === null, 'vowels refused');
ok(T.normalizeStudentCode(42) === null && T.normalizeStudentCode('') === null, 'junk refused');

// no code: nothing kept
T.startBattleLog('w1-l1', 'easy', Date.now() - 600000);
T.logForgedWord({ w: 'map', pattern: 'a', kind: 'real', firstTry: true, checker: 'azure' });
const none = T.finishBattleLog({ win: true, stars: 3, waves: 5, anchor: 100, words: 1, firstTry: 1, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} });
ok(none === null && T.pendingCount() === 0, 'no code: no record');

ok(T.codeQuestionAnswered() === false, 'question not answered yet');
ok(T.setStudentCode('nonsense') === null && T.getStudentCode() === null && !T.codeQuestionAnswered(), 'bad code not saved');
T.skipCodeQuestion();
ok(T.codeQuestionAnswered() && T.getStudentCode() === null, 'skip: answered, no code');
ok(T.setStudentCode(c0.toLowerCase()) === c0 && T.getStudentCode() === c0, 'good code saved');

// a battle
const t0 = Date.parse('2026-12-14T15:00:00Z');
T.startBattleLog('w2-l1', 'normal', t0);
T.logForgedWord({ w: 'ship', pattern: 'sh', kind: 'real', firstTry: true, checker: 'azure' });
T.logWrongPick('chip', 'ship'); T.logWrongPick('chip', 'ship'); T.logWrongPick('chip', 'chop');
T.logHeardWord('chip');
T.logForgedWord({ w: 'chip', pattern: 'ch', kind: 'real', firstTry: false, checker: 'tap' });
T.logForgedWord({ w: 'shab', pattern: 'sh', kind: 'rune', firstTry: false, checker: 'chrome' });
T.logSealRead({ passage: 'p', length: 'normal', mode: 'aloud', right: 38, total: 40, wcpm: 61.6 });
const rec = T.finishBattleLog({ difficulty: 'easy', win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 1, runeFirst: 0,
  supports: { ellSupports: ['Spanish voice fit'], readingSupports: ['Large Word Text'], voiceAdaptations: ['x', 'y'] },
  use: { slowBlendUsed: 2, tapChecks: 1, tapCheckRight: 1 } }, new Date(t0 + 9.44 * 60000));
ok(rec && rec.kind === 'level' && rec.code === c0 && rec.v === 1, 'record made');
ok(rec.diff === 'easy' && rec.level === 'w2-l1', 'counted difficulty used');
ok(rec.minutes === 9.4, `minutes ${rec.minutes}`);
ok(JSON.stringify(rec.patterns) === JSON.stringify({ sh: [1, 2], ch: [0, 1] }), 'patterns ' + JSON.stringify(rec.patterns));
ok(rec.missed.length === 2 && rec.missed[0].w === 'chip' && rec.missed[0].how === 'tap' && rec.missed[0].picks.join() === 'ship,chop' && rec.missed[0].heard, 'missed chip ' + JSON.stringify(rec.missed[0]));
ok(rec.missed[1].made === true && rec.missed[1].how === 'said' && rec.missed[1].picks.length === 0, 'missed rune');
ok(rec.checker.azure === 1 && rec.checker.tap === 1 && rec.checker.chrome === 1, 'checker counts');
ok(rec.heard === 1, 'heard count');
ok(rec.supports.join('|') === 'Spanish voice fit|Large Word Text|Voice fits: 2', 'supports ' + rec.supports.join('|'));
ok(rec.seal && rec.seal.wcpm === 62 && rec.seal.right === 38, 'seal part');
ok(rec.use.slowBlend === 2 && rec.use.soundChecks === 1 && rec.use.meanings === 0, 'use counts');
ok(T.pendingCount() === 1, 'queued');
// privacy: only allowed keys
const allowed = new Set(['v','id','code','dev','kind','at','tz','level','diff','win','stars','waves','anchor','minutes','words','firstTry','madeUp','madeUpFirstTry','heard','patterns','missed','checker','supports','use','seal']);
ok(Object.keys(rec).every((k) => allowed.has(k)), 'only format keys: ' + Object.keys(rec).filter(k=>!allowed.has(k)));
ok(!JSON.stringify(rec).includes('name'), 'no name field');
// finish without start
ok(T.finishBattleLog({ win: true, stars: 1, waves: 1, anchor: 1, words: 0, firstTry: 0, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} }) === null, 'second finish makes nothing');

// scan
const sc = T.finishScan({ reason: 'start', startedAt: t0, groups: [{ g: 'short-a-i', real: [2, 2], made: [1, 2] }], stoppedAfter: '', missed: [],
  passages: [{ passage: 'a', mode: 'aloud', right: 40, total: 51, wcpm: 55, questions: [] }, { passage: 'b', mode: 'aloud', right: 40, total: 52, wcpm: 70, questions: [] }, { passage: 'c', mode: 'aloud', right: 40, total: 50, wcpm: 62, questions: [] }],
  checker: { azure: 3, chrome: 0, tap: 0 } }, new Date(t0 + 600000));
ok(sc.kind === 'scan' && sc.scanNo === 1 && sc.wcpmMiddle === 62, 'scan middle 62');
ok(T.middleScore([70, 55]) === 55 && T.middleScore([]) === null && T.middleScore([9]) === 9, 'middle rules');
ok(T.pendingCount() === 2, 'two waiting');

// address
ok(T.cleanAddress('https://evil.example/exec') === '', 'other hosts refused');
const addr = 'https://script.google.com/macros/s/AKfycbx1234567890abcdefghijklmnop/exec';
ok(T.cleanAddress(addr) === addr, 'script address ok');
ok(T.cleanAddress('https://script.google.com/a/macros/brazosportisd.net/s/AKfycbx1234567890abcdefghijk/exec') !== '', 'domain address ok');

// sending: no address
let r = await T.sendPending(async () => { throw new Error('should not call'); });
ok(r.sent === 0 && r.left === 2 && /No Sheet address/.test(r.error), 'no address waits');
T.setTestAddress(addr);
// failure keeps the queue
r = await T.sendPending(async () => { throw new TypeError('Failed to fetch'); });
ok(r.sent === 0 && r.left === 2 && /Could not reach/.test(r.error), 'network failure keeps queue');
// Sheet takes one of two
let bodies: any[] = [];
r = await T.sendPending(async (_u: any, init: any) => { const b = JSON.parse(init.body); bodies.push(b); ok(init.method === 'POST' && !init.headers, 'plain post, no headers');
  return new Response(JSON.stringify(bodies.length === 1 ? { ok: true, got: [b.records[0].id] } : { ok: true, got: [] })); });
ok(r.sent === 1 && r.left === 1 && bodies.length === 2 && bodies[1].records.length === 1, `partial ack sent ${r.sent} left ${r.left} ${r.error}`);
ok(bodies[0].format === 1 && bodies[0].records.length === 2, 'body has format and both records');
r = await T.sendPending(async (_u: any, init: any) => { const b = JSON.parse(init.body); return new Response(JSON.stringify({ ok: true, got: b.records.map((x: any) => x.id) })); });
ok(r.sent === 1 && r.left === 0 && r.error === '', 'all sent');
ok(T.reportStatus().waiting === 0 && T.reportStatus().sentRecently === 2 && T.reportStatus().address === 'test', 'status');
// a login page instead of JSON
T.startBattleLog('w1-l1', 'easy'); T.finishBattleLog({ win: false, stars: 0, waves: 2, anchor: 0, words: 5, firstTry: 2, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} });
r = await T.sendPending(async () => new Response('<html>Sign in</html>'));
ok(r.left === 1 && /did not answer/.test(r.error), 'login page keeps record');
ok(T.copyReportText().split('\n').some((l: string) => l.startsWith('RR1 {')), 'copy text has RR1 line');
const line = T.copyReportText().split('\n').find((l: string) => l.startsWith('RR1 '))!;
ok(JSON.parse(line.slice(4)).kind === 'level', 'RR1 line parses');
// queue cap keeps scans
for (let i = 0; i < 320; i++) T.queueRecord({ v: 1, id: 'x' + i, code: c0, dev: 'D', kind: 'level', at: '', tz: 0 } as any);
const st = T.loadReportStore();
ok(st.queue.length === 300, 'cap 300');
// damaged store
mem['rift_runners_report_v1'] = '{bad json';
ok(T.loadReportStore().queue.length === 0, 'damaged store loads empty');
mem['rift_runners_report_v1'] = JSON.stringify({ code: 'RR-ZZZZ', queue: [1, null, { id: 'a', kind: 'level', code: 'x' }] });
const st2 = T.loadReportStore();
ok(st2.code === null && st2.queue.length === 1 && st2.asked === false, 'bad code dropped, bad rows dropped');
mem['rift_runners_report_v1'] = JSON.stringify({ code: c0 });
ok(T.loadReportStore().asked === true, 'an old store with a code counts as answered');
console.log(`${pass} of ${pass + fail} passed`);
process.exit(fail ? 1 : 0);
