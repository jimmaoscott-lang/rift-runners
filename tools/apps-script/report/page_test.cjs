// Checks the teacher page numbers in Node, with a stand-in Sheet, and saves the page as a file to look at.
//   node tools/apps-script/report/page_test.cjs class.json [page.html]      (class.json: make_class_records.mts)
const fs = require('fs'), vm = require('vm'), path = require('path');
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), src = fs.readFileSync(path.join(__dirname, 'Code.gs'), 'utf8');
let pass = 0, fail = 0; const ok = (c, m, x) => { if (c) pass++; else { fail++; console.log('FAIL', m, x === undefined ? '' : JSON.stringify(x)); } };
let shown = null, wrote = 0;
const sheets = {};
class Sheet { constructor() { this.rows = []; } getLastRow() { return this.rows.length; } getLastColumn() { return Math.max(0, ...this.rows.map((r) => r.length)); } getMaxRows() { return 99999; } getMaxColumns() { return 99; } setFrozenRows() {} hideSheet() {}
  appendRow(r) { wrote++; this.rows.push(r.slice()); }
  getRange(r, c, nr = 1, nc = 1) { const s = this; return { getValues: () => Array.from({ length: nr }, (_, i) => Array.from({ length: nc }, (_, j) => (s.rows[r - 1 + i] || [])[c - 1 + j] ?? '')), setValues(v) { wrote++; v.forEach((row, i) => { const t = (s.rows[r - 1 + i] = s.rows[r - 1 + i] || []); row.forEach((x, j) => { t[c - 1 + j] = x; }); }); }, setValue(v) { wrote++; s.rows[r - 1][c - 1] = v; }, setNumberFormats() {}, clearContent() {} }; } }
const out = (t) => ({ text: t, setMimeType() { return this; } });
const ctx = vm.createContext({ console, SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: (n) => sheets[n] || null, insertSheet: (n) => (sheets[n] = new Sheet()) }), getUi: () => ({ showModalDialog: (h, t) => { shown = [h.html, t]; } }) },
  HtmlService: { createHtmlOutput: (html) => ({ html, setWidth() { return this; }, setHeight() { return this; } }) }, LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock() {} }) }, ContentService: { MimeType: { JSON: 1, JAVASCRIPT: 2 }, createTextOutput: out } });
vm.runInContext(src, ctx);
const model = (roster, recs, now) => JSON.parse(JSON.stringify(ctx.tpModel_({ roster, rows: recs.map((r) => ({ code: r.code, got: 0, r })), unread: 0 }, now)));

// ---- 1. through the real door: post the class, then open the page ----
ctx.setupTabs(); data.codes.forEach((c, i) => sheets.Roster.appendRow([c, i === 5 ? 'my playtest' : '', '']));
const now0 = Date.now; for (let i = 0; i < data.records.length; i += 25) { const r = JSON.parse(ctx.doPost({ postData: { contents: JSON.stringify({ format: 1, records: data.records.slice(i, i + 25) }) } }).text); ok(r.ok && r.got.length === Math.min(25, data.records.length - i), 'posted'); }
for (const n of ['Levels', 'Scans']) sheets[n].rows.slice(1).forEach((r) => { r[0] = new Date(data.now); });
const before = wrote, input = ctx.tpRead_(), M = JSON.parse(JSON.stringify(ctx.tpModel_(input, data.now)));
ctx.openTeacherPage(); ok(shown && shown[1] === 'Rift Runners teacher page' && wrote === before, 'the menu opens the page and writes nothing');
ok(input.unread === 0 && input.rows.length === data.records.length, 'every record is read');
const [A, B, C, D, E, P] = data.codes.map((c) => M.students.find((s) => s.id === c));
ok(M.students.length === 6 && M.waiting.length === 1 && M.waiting[0] === data.codes[6], 'the unused code waits', M.waiting);
ok(A.flags[0] === 'Lost Level 2 four times' && A.level === 'World 1, Level 2', 'lost four times', A.flags); ok(/^May be guessing: \d+% on made-up words$/.test(B.flags[0]), 'guessing', B.flags);
ok(C.flags[0] === 'No play for 9 days' && C.week === 0, 'idle', C.flags); ok(D.flags.length === 0, 'on track', D.flags); ok(E.flags.join() === 'Over the goal in Worlds 6 and 7,All 41 levels in 7 days', 'one week', E.flags);
ok(M.students.map((s) => s.id).join() === [A, B, C, E, D, P].map((s) => s.id).join(), 'flagged first, playtest last');
ok(P.test === 1 && !M.grid.codes.includes(P.id) && M.grid.codes.length === 5, 'the playtest is out of the grid'); ok(P.tries.every((t) => t.past === null && t.towers === null) && /^Not saved yet/.test(P.fix.text) && P.orders === 'Battle Orders are not saved yet.', 'older records say not saved yet');
const l2 = A.tries.find((t) => /Level 2/.test(t.name)); ok(l2.n === 4 && l2.quits === 1 && !l2.won && l2.lostIn === '3, 4, 3, 4' && l2.over, 'tries, quit and waves', l2);
const g = M.grid.diffs[0].rows[0]; ok(M.grid.diffs[0].label === 'Easy' && g.cells.map((c) => c && c[0]).join() === '4,2,1,1,1' && g.avg === '1.8' && g.tried === 5 && g.over === 1, 'grid', g);
// a second count of the plain totals, straight from the records
for (const s of M.students) { const R = data.records.filter((r) => r.code === s.id && r.kind === 'level'), sum = (k) => R.reduce((a, r) => a + r[k], 0);
  ok(s.kpi[0][0] === new Set(R.filter((r) => r.win).map((r) => r.level)).size + ' of 41' && s.kpi[1][0] === sum('words').toLocaleString('en-US') && s.first === Math.round(100 * sum('firstTry') / sum('words')), 'totals ' + s.id, s.kpi);
  ok(s.grow.hab.reduce((a, h) => a + h[3], 0) === sum('words'), 'habits add up ' + s.id); ok(s.pat.every((p) => p.n >= 10 && p.right <= p.n), 'patterns ' + s.id); }
ok(E.scan.rows[0][2] !== null && E.scan.days <= 21 && /same test/.test(E.note) && E.grow.by === 'world by world' && E.grow.x.length === 8, 'first and end scan', E.scan); ok(A.scan.rows[0][2] === null && /stopped early/.test(A.scan.rows[0][1]) && A.scan.skills.some((k) => k[1] === null), 'a stopped scan', A.scan.rows);

// ---- 2. small cases with known answers ----
const N = Date.parse('2027-02-01T21:00:00Z'), c1 = data.codes[0], day = 86400000, ro = [{ code: c1, note: '' }]; let id = 0;
const rec = (ago, o = {}) => ({ v: 1, id: 'ABCDEF-' + ++id + '-XYZ', code: c1, kind: 'level', at: new Date(N - ago * day).toISOString(), tz: -360, level: 'w1-l1', diff: 'easy', win: true, waves: 5, minutes: 5, words: 20, firstTry: 18, madeUp: 0, madeUpFirstTry: 0, heard: 0, patterns: {}, missed: [], checker: { azure: 20 }, use: {}, ...o });
const one = (list) => model(ro, list, N).students[0], ids = ctx.NAMES.levels.map((x) => x[0]);
ok(one([1, 2, 3].map((d) => rec(d, { win: false }))).flags.length === 0 && one([1, 2, 3, 4].map((d) => rec(d, { win: false }))).flags[0] === 'Lost Level 1 four times', 'three losses are quiet, four are not');
ok(one([4, 3, 2, 1].map((d) => rec(d, { win: false })).concat(rec(0))).flags.every((f) => !/^Lost/.test(f)), 'a win clears it'); ok(one([rec(4, { win: false }), rec(3, { win: false }), rec(2), rec(1, { win: false })]).tries[0].n === 3, 'tries stop at the first win');
ok(one([rec(6)]).flags.length === 0 && one([rec(7)]).flags[0] === 'No play for 7 days', 'idle at 7 days'); ok(one(ids.map((l) => rec(30, { level: l }))).flags.length === 0, 'a finished student is not idle');
ok(one(ids.slice(0, 9).map((l) => rec(1, { level: l }))).flags.length === 0 && one(ids.slice(0, 10).map((l) => rec(1, { level: l }))).flags[0] === '10 levels in 7 days', 'ten levels in a week');
const hard = (l, n) => Array.from({ length: n }, (_, i) => rec(1 - i / 100, { level: l, win: i === n - 1 }));
ok(one([...hard('w1-l1', 3), ...hard('w1-l2', 3)]).flags.length === 0 && one([...hard('w1-l1', 3), ...hard('w1-l2', 3), ...hard('w1-l3', 1)]).flags[0] === 'Over the goal in World 1' && one([...hard('w1-l1', 3), ...hard('w1-l2', 3), ...hard('w1-l3', 1), ...hard('w1-l4', 1)]).flags.length === 0, 'over the goal needs three levels and more than half');
const gap = (real, made) => one([rec(1, { words: 40, madeUp: 20, firstTry: real + made, madeUpFirstTry: made })]).flags.length; ok(gap(18, 14) === 0 && gap(18, 12) === 1, 'the made-up gap');
let s = one([rec(2, { patterns: { ai: [3, 10], sh: [5, 9] }, missed: [...Array(5).fill({ w: 'praif', p: 'ai', made: true, how: 'said', picks: [] }), { w: 'rain', p: 'ai', how: 'tap', picks: ['ran'] }, { w: 'paid', p: 'ai', how: 'tap', picks: [] }] })]);
ok(s.pat.length === 1 && s.pat[0].pct === 30 && s.pat[0].miss[0].join() === 'praif,1,5' && /^Five of the seven misses are one made-up word, praif\..*mic/.test(s.tips[0][1]) && s.mix[0].join() === 'rain,ran,1' && s.teach === 'ai', 'one word behind a low pattern', [s.pat, s.tips, s.teach]);
s = one([rec(3, { towers: [['archer', 2]], missed: [{ w: 'pin', p: 'i' }, { w: 'mix', p: 'i' }] }), rec(2, { fixed: ['pin'], towers: [['archer', 2]] }), rec(1, { fixed: ['mix'], towers: [['archer', 2]], missed: [{ w: 'pin', p: 'i' }] })]); ok(s.fix.missed === 2 && s.fix.now === 1 && s.fix.such === 'mix', 'a word missed again is not fixed', s.fix);
ok(one([rec(1, { left: [{ level: 'w1-l2', diff: 'easy', n: 2 }] })]).tries[1].quits === 2, 'a level only ever quit still shows'); ok(one([rec(-400)]).kpi[0][0] === '1 of 41', 'a clock set to next year does no harm');
ok(one([rec(200), rec(100), rec(1)]).grow.by === 'month by month' && one([rec(40), rec(1)]).grow.by === 'week by week' && one([rec(2), rec(1)]).grow.by === 'day by day', 'weeks, months, days');
// ---- 3. bad rows, and nothing in a record can act as page code ----
const bad = '<img src=x onerror=alert(1)></script><script>alert(2)</script>';
const junk = model(ro, [rec(1, { missed: [{ w: bad, p: bad, picks: [bad] }, null, 5], patterns: { [bad]: [1, 20], __proto__x: 'x' }, past: [[bad, 3], 4], towers: [[bad, 2]], supports: [bad], fixed: [bad], left: [null, { level: bad, diff: 'easy', n: 1 }], seal: { passage: bad, mode: 'aloud', right: 'a', total: {}, wcpm: 3 }, win: false }), rec(1, { level: 'zz' }), rec(1, { diff: 'constructor' }), { kind: 'level', code: c1 }, rec(1, { words: 'NaN', use: null, checker: null, missed: 'x', tz: 'q' })], N);
const html = ctx.tpHtml_(junk); ok(junk.students.length === 1 && (html.match(/<\/script>/g) || []).length === 1 && !/onerror/.test(html), 'bad rows are safe, and their text never shows');
ok(model([], [], N).students.length === 0 && model([{ code: 'Jayden', note: '' }], [], N).waiting.length === 0, 'an empty Sheet, and a name typed as a code never shows');
sheets.Levels.rows.push(['', c1, '', ...Array(19).fill(''), '{cut']); ok(ctx.tpRead_().unread === 1, 'a damaged row is counted');
// ---- 4. the public address gives nothing back ----
const door = [ctx.doGet().text, ctx.doGet({ parameter: { page: 'class', callback: 'cb' } }).text, ctx.doPost({ postData: { contents: '{"records":[]}' } }).text].join(' '); ok(!data.codes.some((c) => door.includes(c)) && door.length < 260, 'the address shows no student', door);
const open = (src.match(/^function (\w+)/gm) || []).map((x) => x.slice(9)).filter((x) => !x.endsWith('_')); ok(open.join() === 'onOpen,setupTabs,makeFiveCodes,doGet,doPost,openTeacherPage,addPastedReports' || open.sort().join() === ['addPastedReports', 'doGet', 'doPost', 'makeFiveCodes', 'onOpen', 'openTeacherPage', 'setupTabs'].join(), 'no other function can be called from outside', open);
const words = JSON.stringify(M) + src; ok(!/\u2014|\\u2014/.test(words), 'no em dashes');
if (process.argv[3]) { fs.writeFileSync(process.argv[3], ctx.tpHtml_(M)); fs.writeFileSync(process.argv[3].replace('.html', '-junk.html'), html); fs.writeFileSync(process.argv[3].replace('.html', '-empty.html'), ctx.tpHtml_(model(ro, [], N))); }
console.log(`${pass} of ${pass + fail} passed`); process.exit(fail ? 1 : 0);
