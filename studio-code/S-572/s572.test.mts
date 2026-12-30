// S-572 unit check: battle minutes leave out hidden and sleeping time. Run from a Studio copy with the edits in:
//   NEW=$PWD node_modules/.bin/tsx s572.test.mts
const store: Record<string, string> = {}; const ls: any = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
const g: any = globalThis; let vis: () => void = () => {}; let tick: () => void = () => {}; let T = 1_800_000_000_000; const real = Date.now; Date.now = () => T;
g.localStorage = ls; g.document = { hidden: false, addEventListener: (e: string, f: () => void) => { if (e === 'visibilitychange') vis = f; } };
g.window = g; g.location = { hostname: 'localhost', search: '', href: 'http://localhost/' }; g.setInterval = (f: () => void, ms: number) => { if (ms === 10_000) tick = f; return 1; };
const M = await import(`${process.env.NEW}/src/lib/teacherReport.ts`);
let ok = 0, bad = 0; const ck = (m: string, c: boolean, x?: unknown) => { c ? ok++ : (bad++, console.log('FAIL', m, x)); };
ck('a code is set', Boolean(M.setStudentCode('RR-2345') ?? M.setStudentCode('RR-6JXG')));
const end = { win: true, stars: 3, waves: 5, anchor: 20, words: 40, firstTry: 40, runes: 5, runeFirst: 5 } as any;
const play = (min: number) => { for (let i = 0; i < min * 6; i++) { T += 10_000; tick(); } };
const hide = (min: number, looks = true) => { g.document.hidden = true; vis(); for (let i = 0; i < min; i++) { T += 60_000; if (looks) tick(); } g.document.hidden = false; vis(); };
const run = (f: () => void) => { M.startBattleLog('w1-l1', 'hard'); f(); return M.finishBattleLog(end, new Date(T))?.minutes; };
let m = run(() => play(6)); ck('plain play: 6 minutes', m === 6, m);
m = run(() => { play(4); hide(175); play(2); }); ck('hidden for 175 minutes in the middle: 6 minutes', m === 6, m);
m = run(() => { play(4); hide(30, false); play(2); }); ck('hidden with the timer asleep: 6 minutes', m === 6, m);
m = run(() => { play(3); T += 90 * 60_000; tick(); play(3); }); ck('lid shut for 90 minutes with no hidden event: 6.2 at most', m >= 6 && m <= 6.2, m);
m = run(() => { play(5); hide(20); }); ck('finishes right after coming back: 5 minutes', m === 5, m);
m = run(() => { g.document.hidden = true; vis(); T += 600_000; g.document.hidden = false; vis(); play(1); }); ck('hidden from the start: 1 minute', m === 1, m);
m = run(() => play(2)); ck('the next battle starts at zero: 2 minutes', m === 2, m);
Date.now = real; console.log(`${ok} of ${ok + bad}`); process.exit(bad ? 1 : 0);
