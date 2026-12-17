// S-265 unit check: the Rift Seal part of a level record keeps the first (cold) read, counts reads, keeps the best
// words a minute, the missed words of the first read aloud, and whether it was the first read of that passage ever.
// Run from a Studio copy: NEW=<studio copy> node_modules/.bin/tsx s265.test.mts
const NEW = process.env.NEW || '.';
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => (k in mem ? mem[k] : null), setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const T = await import(`${NEW}/src/lib/teacherReport.ts`);
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
T.setStudentCode('RR-BCRH');
const end = () => { T.finishBattleLog({ win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 0, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} });
  const q = T.loadReportStore().queue; return q[q.length - 1]; };
// 1. first read aloud, then two re-reads: the first stays, reads 3, best is the fastest
T.startBattleLog('w3-l6', 'normal', Date.now() - 60000);
T.logSealRead({ passage: 'p1', length: 'full', mode: 'aloud', right: 50, total: 70, wcpm: 48, missed: ['ledge', 'thick'], cold: true });
T.logSealRead({ passage: 'p1', length: 'full', mode: 'aloud', right: 66, total: 70, wcpm: 71, missed: [], cold: false });
T.logSealRead({ passage: 'p1', length: 'full', mode: 'aloud', right: 64, total: 70, wcpm: 65, missed: ['ledge'], cold: false });
let r = end();
ok(r.seal.right === 50 && r.seal.total === 70 && r.seal.wcpm === 48, 'first read kept (50 of 70, 48 a minute)');
ok(r.seal.reads === 3 && r.seal.bestWcpm === 71, 'reads 3, best 71');
ok(JSON.stringify(r.seal.missed) === '["ledge","thick"]' && r.seal.cold === true, 'missed words of the first read, cold');
// 2. tap first, then aloud: the aloud read becomes the main one
T.startBattleLog('w4-l5', 'easy', Date.now() - 60000);
T.logSealRead({ passage: 'p2', length: 'short', mode: 'tap', right: 1, total: 1, wcpm: null });
T.logSealRead({ passage: 'p2', length: 'short', mode: 'aloud', right: 30, total: 40, wcpm: 40, missed: ['x'], cold: false });
r = end();
ok(r.seal.mode === 'aloud' && r.seal.wcpm === 40 && r.seal.reads === 2 && r.seal.cold === false, 'tap then aloud: aloud kept, reads 2');
// 3. tap only
T.startBattleLog('w4-l5', 'easy', Date.now() - 60000);
T.logSealRead({ passage: 'p2', length: 'short', mode: 'tap', right: 0, total: 1, wcpm: 55 });
r = end();
ok(r.seal.mode === 'tap' && r.seal.wcpm === null && r.seal.bestWcpm === null && r.seal.missed.length === 0 && r.seal.reads === 1, 'tap only: no words a minute');
// 4. long missed list is cut, no seal stays null
T.startBattleLog('w3-l6', 'hard', Date.now() - 60000);
T.logSealRead({ passage: 'p1', length: 'full', mode: 'aloud', right: 10, total: 70, wcpm: 12, missed: Array.from({ length: 50 }, (_, i) => 'w' + i), cold: true });
r = end();
ok(r.seal.missed.length === 30, 'missed list cut at 30');
T.startBattleLog('w1-l2', 'easy', Date.now() - 60000);
r = end();
ok(r.seal === null, 'a level with no Seal: seal null');
console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exit(1);
