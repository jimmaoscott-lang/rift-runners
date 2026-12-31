// Made-up students for the teacher page test, played through the game's own record code (no real student, no real play).
//   cd <Studio folder> && TZ=America/Chicago node_modules/.bin/tsx <this file> > class.json
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const NOW = Date.parse('2027-02-01T21:40:00Z'), DAY = 86400000; let T = NOW; Date.now = () => T;
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; Math.random = rnd;
const cwd = process.cwd(), R: any = await import(`${cwd}/src/lib/teacherReport.ts`), Q: any = await import(`${cwd}/src/lib/riftScan.ts`), L: any = await import(`${cwd}/src/data/level1.ts`);
const codes = Array.from({ length: 7 }, () => R.makeStudentCode('RR', rnd)), out: any[] = [];
const KILLERS = ['thornback', 'bramble', 'bat'];
interface Who { real: number; made: number; tap: number; weak?: string[]; weakBy?: number }
const pat = (w: any) => String(w.pattern || (w.w.match(/[aeiou]/) || ['a'])[0]);
function battle(w: Who, lv: string, diff: string, at: number, o: { win: boolean; words?: number; quit?: boolean; wave?: number }) {
  T = at; const lev = L.LEVELS[lv]; R.startBattleLog(lv, diff, T); const n = o.words ?? 50; let first = 0, runes = 0, rf = 0;
  for (let i = 0; i < n; i++) {
    T += 9000; const made = lev.runes.length > 0 && rnd() < 0.3, list = made ? lev.runes : lev.realWords, e = list[Math.floor(rnd() * list.length)], p = pat(e);
    const ok = rnd() < (made ? w.made : w.real) - (w.weak?.includes(p) ? w.weakBy ?? 0.3 : 0), tap = rnd() < w.tap;
    if (!ok && tap) R.logWrongPick(e.w, e.options[Math.floor(rnd() * 2)]); if (rnd() < 0.03) R.logHeardWord(e.w);
    R.logForgedWord({ w: e.w, pattern: p, kind: made ? 'rune' : 'real', firstTry: ok, checker: tap ? 'tap' : 'azure' }); if (ok) first++; if (made) { runes++; if (ok) rf++; }
  }
  if (o.quit) return;
  if (/^w[3-8]-l5$/.test(lv)) R.logSealRead({ passage: `w${lv[1]}-seal-x`, length: 'normal', mode: 'aloud', right: 40 + Number(lv[1]) * 5, total: 48 + Number(lv[1]) * 5, wcpm: 80 + Number(lv[1]) * 3, missed: [], cold: true });
  if (lv >= 'w3-l5') for (let i = 0; i < 2; i++) R.logBattleOrder(rnd() < 0.7 ? 'first' : 'miss');
  if (lv >= 'w6-l2') for (let i = 0; i < 3; i++) R.logScoutCard({ hidden: true, firstRight: rnd() < 0.75 });
  T += 60000;
  R.finishBattleLog({ win: o.win, stars: o.win ? 2 : 0, waves: o.wave ?? 7, anchor: 9, words: n, firstTry: first, runes, runeFirst: rf, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: { slowBlendUsed: w.tap > 0.5 ? 4 : 0, tapChecks: 2, tapCheckRight: 1 },
    leaked: o.win ? {} : { [KILLERS[Math.floor(rnd() * 3)]]: 3 }, towers: { archer: 4, frost: 1, ember: 2 } }, new Date(T));
}
function scan(reason: string, at: number, p: number, right: number, wpm: number) {
  T = at; let s = Q.createScan(reason, T);
  for (let i = 0; i < 300 && s.phase !== 'done'; i++) {
    if (s.phase === 'words') { const ok = rnd() < p - s.wordIndex * 0.008; s = Q.answerWord(s, ok ? { right: true, how: 'said', checker: 'azure' } : { right: false, how: 'tap', checker: 'tap', picked: Q.currentWord(s).entry.options[0] }); }
    else if (s.phase === 'read') s = Q.passageRead(s, { mode: 'aloud', right, total: 51, wcpm: wpm + s.passageIndex * 3 });
    else s = Q.answerQuestion(s, Q.currentQuestion(s).choices[rnd() < 0.8 ? 0 : 1]);
  }
  T += 500000; R.finishScan({ reason, startedAt: at, groups: s.groups, stoppedAfter: s.stoppedAfter, missed: s.missed, passages: s.passages, checker: s.checker }, new Date(T));
}
const day = (ago: number, h = 0) => NOW - ago * DAY + h * 3600000 - 6 * 3600000;
const who = (i: number) => { for (const k in mem) delete mem[k]; R.setStudentCode(codes[i]); };
const take = () => { out.push(...R.loadReportStore().queue); };
const O: string[] = L.LEVEL_ORDER;
// 0: a new reader, stuck on Level 2
who(0); let w: Who = { real: 0.72, made: 0.6, tap: 0.85, weak: ['o', 'u'], weakBy: 0.25 };
[26, 24, 19, 17].forEach((d, i) => battle(w, 'w1-l1', 'easy', day(d), { win: i === 3, wave: 5 })); scan('start', day(16), 0.45, 8, 14);
battle(w, 'w1-l2', 'easy', day(12), { win: false, wave: 3 }); battle(w, 'w1-l2', 'easy', day(10), { win: false, wave: 4 }); battle(w, 'w1-l2', 'easy', day(5), { win: false, wave: 3, quit: true }); battle(w, 'w1-l2', 'easy', day(4), { win: false, wave: 3 }); battle(w, 'w1-l2', 'easy', day(1), { win: false, wave: 4 }); take();
// 1: knows words by sight
who(1); w = { real: 0.88, made: 0.36, tap: 0.2 };
[[2], [4], [5], [4]].forEach(([n], l) => { for (let i = 0; i < n; i++) battle(w, O[l], 'easy', day(25 - l * 6 - i), { win: i === n - 1, wave: 5 }); }); scan('start', day(20), 0.6, 27, 31); battle(w, 'w1-l5', 'easy', day(1), { win: false, wave: 4 }); take();
// 2: stopped nine days ago
who(2); w = { real: 0.85, made: 0.82, tap: 0.1, weak: ['th'], weakBy: 0.3 };
[1, 2, 2, 1, 2, 2].forEach((n, l) => { for (let i = 0; i < n; i++) battle(w, O[l], 'easy', day(27 - l * 3, i), { win: i === n - 1, wave: 6 }); }); battle(w, 'w2-l2', 'easy', day(9), { win: false }); scan('start', day(20), 0.85, 38, 44); take();
// 3: on track, two difficulties
who(3); w = { real: 0.94, made: 0.88, tap: 0.05, weak: ['bl', 'cl'], weakBy: 0.25 };
[1, 2, 1, 2, 2, 2, 1, 2, 2].forEach((n, l) => { for (let i = 0; i < n; i++) battle(w, O[l], 'normal', day(26 - l * 3 + 2, i), { win: i === n - 1, wave: 6 }); }); battle(w, 'w1-l1', 'easy', day(0), { win: true }); scan('start', day(20), 0.97, 45, 61); take();
// 4: the whole game in a week, on Easy
who(4); let b = 0; O.forEach((lv, l) => { const wd = Number(lv[1]), n = wd === 6 || wd === 7 ? 3 : wd === 5 || wd === 8 ? 2 : 1; w = { real: 0.98 - wd * 0.025, made: 0.95 - wd * 0.04, tap: 0.1 }; for (let i = 0; i < n; i++) { battle(w, lv, 'easy', day(6 - Math.floor(b / 13), (b % 13) * 0.4), { win: i === n - 1, wave: 6 }); b++; } if (l === 2) scan('start', T + 60000, 0.9, 44, 92); if (lv === 'w8-l3') scan('end', T + 60000, 0.98, 47, 101); }); take();
// 5: an old playtest on Hard, from before the last four fields were saved
who(5); w = { real: 0.99, made: 0.94, tap: 0.05 }; const from = out.length;
O.forEach((lv, l) => { const n = l % 9 === 4 ? 2 : 1; for (let i = 0; i < n; i++) battle(w, lv, 'hard', day(35 - Math.floor(l / 11), (l % 11) * 0.5 + i * 0.2), { win: i === n - 1, wave: 7 }); }); take();
for (const r of out.slice(from)) for (const k of ['left', 'past', 'towers', 'fixed', 'orders']) delete r[k];
console.log(JSON.stringify({ now: NOW, codes, records: out }));
