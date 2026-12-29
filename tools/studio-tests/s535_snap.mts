const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = v; }, removeItem: (k: string) => { delete mem[k]; } };
const T: any = await import(process.cwd() + '/src/lib/teacherReport.ts'); const R: any = await import(process.cwd() + '/src/lib/riftScan.ts');
T.setStudentCode('RR-BCRH'); const wins: any = {}, out: any[] = [];
for (const [k, id] of ['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4'].entries()) {
  out.push({ ...mem }); wins[id] = { easy: 1 };
  let s = R.createScanFor('start', Date.now() - 200000);
  while (s.phase !== 'done') s = s.phase === 'words' ? R.answerWord(s, { right: true, how: 'tap', checker: 'tap' }) : s.phase === 'read' ? R.passageRead(s, { mode: 'tap' }) : R.answerQuestion(s, R.currentQuestion(s).choices[0]);
  R.finishRiftScan(s, wins, new Date(), k + 1);
}
out.push({ ...mem }); console.log(JSON.stringify({ stores: out, words: R.SCAN_WORDS.map((w: any) => w.entry.w), text: R.SCAN_TEXT, story: R.SCAN_PASSAGES[3] }));
