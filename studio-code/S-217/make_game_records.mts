// Makes real records with the game code for the Sheet test.
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = v; }, removeItem: (k: string) => { delete mem[k]; } };
const T = await import(`${process.env.NEW}/src/lib/teacherReport.ts`);
const codes = Array.from({ length: 300 }, () => T.makeStudentCode('RR'));
const code = codes[0];
T.setStudentCode(code);
T.startBattleLog('w2-l1', 'normal', Date.now() - 500000);
T.logForgedWord({ w: 'ship', pattern: 'sh', kind: 'real', firstTry: true, checker: 'azure' });
T.logWrongPick('chip', 'ship'); T.logHeardWord('chip');
T.logForgedWord({ w: 'chip', pattern: 'ch', kind: 'real', firstTry: false, checker: 'tap' });
T.logForgedWord({ w: 'shab', pattern: 'sh', kind: 'rune', firstTry: false, checker: 'chrome' });
T.finishBattleLog({ win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 1, runeFirst: 0, supports: { ellSupports: ['Spanish voice fit'], readingSupports: [], voiceAdaptations: [] }, use: { slowBlendUsed: 1 } });
T.finishScan({ reason: 'start', startedAt: Date.now() - 600000, groups: [{ g: 'short-a-i', real: [2, 2], made: [1, 2] }], stoppedAfter: '', missed: [{ w: 'kib', p: 'short-a-i', made: true, how: 'said', picks: [], heard: false }],
  passages: [{ passage: 'scan-dock', mode: 'aloud', right: 44, total: 51, wcpm: 48, questions: [{ type: 'detail', right: true }, { type: 'inference', right: false }] }], checker: { azure: 5, chrome: 0, tap: 0 } });
const st = T.loadReportStore();
console.log(JSON.stringify({ code, codes, records: st.queue }));
