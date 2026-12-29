// Makes records with the game's own code for the Sheet script check (tools/apps-script/report/gs_test.cjs).
// From a Studio copy with S-535 in: npx tsx make_scan_records.mts > recs.json
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = v; }, removeItem: (k: string) => { delete mem[k]; } };
const T: any = await import(`${process.cwd()}/src/lib/teacherReport.ts`);
const R: any = await import(`${process.cwd()}/src/lib/riftScan.ts`);
const codes = Array.from({ length: 100 }, () => T.makeStudentCode('RR'));
T.setStudentCode(codes[0]);
T.startBattleLog('w4-l4', 'normal', Date.now() - 500000);
T.logForgedWord({ w: 'moon', pattern: 'oo', kind: 'real', firstTry: true, checker: 'azure' });
T.logForgedWord({ w: 'true', pattern: 'ue', kind: 'real', firstTry: false, checker: 'tap' });
T.logForgedWord({ w: 'snew', pattern: 'ew', kind: 'rune', firstTry: false, checker: 'chrome' });
T.finishBattleLog({ win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 1, runeFirst: 0, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: { slowBlendUsed: 1 } });
const answer = (s: any, right: (i: number) => boolean) => {
  for (let i = 0; i < 200 && s.phase !== 'done'; i++) {
    if (s.phase === 'words') s = R.answerWord(s, right(s.wordIndex) ? { right: true, how: 'said', checker: 'azure' } : { right: false, how: 'tap', checker: 'tap', picked: R.currentWord(s).entry.options[0] });
    else if (s.phase === 'read') s = R.passageRead(s, { mode: 'aloud', right: 44, total: s.passageIndex === 3 ? 90 : 52, wcpm: s.passageIndex === 3 ? 31.5 : 48 + s.passageIndex * 7 });
    else s = R.answerQuestion(s, R.currentQuestion(s).choices[s.questionIndex]); // detail right, inference wrong
  }
  return s;
};
const wins: any = {};
['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4'].forEach((id, k) => { wins[id] = { easy: 1 }; R.finishRiftScan(answer(R.createScanFor('start', Date.now() - 240000), (i) => i % 8 !== 3), wins, new Date(), k + 1); });
R.finishRiftScan(answer(R.createScan('teacher', Date.now() - 600000), () => false), wins, new Date(Date.now() + 86400000), 9); // stops early: stories 1 to 3 only
console.log(JSON.stringify({ code: codes[0], codes, records: T.loadReportStore().queue }));
