// S-261: same as S-219's maker, but the scan is a baseline read in three parts (the record carries pieces).
// Makes records with the game code (S-217 level record plus a Rift Scan) for the Sheet script check:
//   NEW=<studio copy> node_modules/.bin/tsx make_scan_records.mts > recs.json
//   node ../S-217/gs_test.cjs ../../tools/apps-script/report/Code.gs recs.json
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
T.finishBattleLog({ win: true, stars: 2, waves: 7, anchor: 80, words: 3, firstTry: 1, runes: 1, runeFirst: 0, supports: { ellSupports: ['Spanish voice fit'], readingSupports: [], voiceAdaptations: [] }, use: { slowBlendUsed: 1 } });
const W = (...ids: string[]) => Object.fromEntries(ids.map((id) => [id, { easy: 1 }]));
const wins = [W('w1-l1'), W('w1-l1', 'w1-l2'), W('w1-l1', 'w1-l2', 'w1-l3')];
for (let part = 0; part < 3; part++) {
  let s = R.createScanFor('start', Date.now() - 240000);
  for (let i = 0; i < 16 && s.phase === 'words'; i++) {
    if (part === 0 && i === 3) s = R.markHeard(s);
    s = R.answerWord(s, { right: true, how: 'said', checker: 'azure' });
  }
  s = R.passageRead(s, { mode: 'aloud', right: 44 + part, total: 52, wcpm: 48 + part * 7 });
  s = R.answerQuestion(R.answerQuestion(s, 'a lamp'), 'It was a gift.');
  R.finishRiftScan(s, wins[part], new Date(), part + 1);
}
const st = T.loadReportStore();
console.log(JSON.stringify({ code, codes, records: st.queue }));
