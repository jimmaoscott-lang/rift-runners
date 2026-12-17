// A level record with an S-265 Seal part, for the Sheet script check:
//   NEW=<studio copy> tsx make_seal_record.mts > r.json; node ../S-217/gs_test.cjs ../../tools/apps-script/report/Code.gs r.json
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = v; }, removeItem: (k: string) => { delete mem[k]; } };
const T = await import(`${process.env.NEW}/src/lib/teacherReport.ts`);
const R = await import(`${process.env.NEW}/src/lib/riftScan.ts`);
const codes = Array.from({ length: 300 }, () => T.makeStudentCode('RR'));
const code = codes[0];
T.setStudentCode(code);
T.startBattleLog('w2-l1', 'normal', Date.now() - 500000);
T.logForgedWord({ w: 'ship', pattern: 'sh', kind: 'real', firstTry: true, checker: 'azure' });
T.logWrongPick('chip', 'ship'); T.logHeardWord('chip');
T.logForgedWord({ w: 'chip', pattern: 'ch', kind: 'real', firstTry: false, checker: 'tap' });
T.logForgedWord({ w: 'shab', pattern: 'sh', kind: 'rune', firstTry: false, checker: 'chrome' });
T.logSealRead({ passage: 'w3-seal', length: 'full', mode: 'aloud', right: 50, total: 70, wcpm: 48, missed: ['ledge', 'thick'], cold: true });
T.logSealRead({ passage: 'w3-seal', length: 'full', mode: 'aloud', right: 66, total: 70, wcpm: 71, missed: [], cold: false });
T.finishBattleLog({ win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 1, runeFirst: 0, supports: { ellSupports: ['Spanish voice fit'], readingSupports: [], voiceAdaptations: [] }, use: { slowBlendUsed: 1 } });
let s = R.createScan('teacher', Date.now() - 600000);
for (let i = 0; i < 48; i++) { if (i === 3) s = R.markHeard(s); s = R.answerWord(s, { right: true, how: 'said', checker: 'azure' }); }
for (let k = 0; k < 3; k++) { s = R.passageRead(s, { mode: 'aloud', right: 50, total: 52, wcpm: 55 + k * 10 }); s = R.answerQuestion(R.answerQuestion(s, 'x'), 'y'); }
R.finishRiftScan(s, {});
console.log(JSON.stringify({ code, codes, records: T.loadReportStore().queue }));
