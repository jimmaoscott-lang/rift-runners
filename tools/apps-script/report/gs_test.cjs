// Runs Code.gs in Node with a stand-in Sheet that behaves like Google Sheets where it matters: a cell that is not plain text turns "true"
// into TRUE and "5/6" into a date, and a range past the last row or column of the grid is an error.
//   node tools/apps-script/report/gs_test.cjs tools/apps-script/report/Code.gs recs.json      (recs.json: studio-code/S-535/make_scan_records.mts)
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync(process.argv[2], 'utf8'), game = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const GRID = { rows: 1000, cols: 26 };
function world() {
  const sheets = {};
  const parse = (v, f) => (typeof v !== 'string' || f === '@') ? v : /^(true|false)$/i.test(v) ? v.toLowerCase() === 'true' : /^\s*\d+\s*\/\s*\d+(\s*\/\s*\d+)?\s*$/.test(v) ? new Date(2026, 4, 6) : v;
  class Sheet {
    constructor(name) { this.name = name; this.rows = []; this.fmt = {}; this.maxR = GRID.rows; this.maxC = GRID.cols; }
    getLastRow() { let n = this.rows.length; while (n && !(this.rows[n - 1] || []).some((x) => x !== '' && x !== undefined)) n--; return n; }
    getLastColumn() { return Math.max(0, ...this.rows.map((r) => { let n = (r || []).length; while (n && (r[n - 1] === '' || r[n - 1] === undefined)) n--; return n; })); }
    getMaxRows() { return this.maxR; } getMaxColumns() { return this.maxC; }
    insertRowsAfter(a, n) { this.maxR += n; } insertColumnsAfter(a, n) { this.maxC += n; }
    setFrozenRows() {} hideSheet() { this.hidden = true; }
    appendRow(r) { const n = this.getLastRow(); if (n + 1 > this.maxR) this.maxR = n + 1; this.rows[n] = r.map((v, j) => parse(v, this.fmt[n + ',' + j])); }
    getRange(r, c, nr = 1, nc = 1) {
      const sh = this;
      if (r + nr - 1 > sh.maxR || c + nc - 1 > sh.maxC) throw new Error('The coordinates of the range are outside the dimensions of the sheet.');
      const each = (f) => { for (let i = 0; i < nr; i++) for (let j = 0; j < nc; j++) f(r - 1 + i, c - 1 + j, i, j); };
      const put = (i, j, v) => { while (sh.rows.length <= i) sh.rows.push([]); sh.rows[i][j] = parse(v, sh.fmt[i + ',' + j]); };
      return {
        getValues() { return Array.from({ length: nr }, (_, i) => Array.from({ length: nc }, (_, j) => (sh.rows[r - 1 + i] || [])[c - 1 + j] ?? '')); },
        setValues(v) { if (v.length !== nr || v.some((x) => x.length !== nc)) throw new Error('size'); each((i, j, a, b) => put(i, j, v[a][b])); },
        setNumberFormats(v) { if (v.length !== nr || v.some((x) => x.length !== nc)) throw new Error('size'); each((i, j, a, b) => { sh.fmt[i + ',' + j] = v[a][b]; }); },
        setValue(v) { put(r - 1, c - 1, v); }, insertCheckboxes() { sh.boxes = sh.boxes || new Set(); each((i, j) => { sh.boxes.add(i + ',' + j); if (typeof (sh.rows[i] || [])[j] !== 'boolean') put(i, j, false); }); }, clearContent() { each((i, j) => { if (sh.rows[i]) sh.rows[i][j] = ''; }); },
      };
    }
  }
  const ctx = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: (n) => sheets[n] || null, insertSheet: (n) => (sheets[n] = new Sheet(n)) }) },
    LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock() {} }) },
    ContentService: { MimeType: { JSON: 'json', JAVASCRIPT: 'js' }, createTextOutput: (t) => ({ text: t, setMimeType() { return this; } }) },
    JSON, Math, String, Number, Array, isFinite, isNaN, Object, Date, console,
  };
  vm.createContext(ctx); vm.runInContext(src, ctx);
  return { ctx, sheets, Sheet, post: (o) => JSON.parse(ctx.doPost({ postData: { contents: typeof o === 'string' ? o : JSON.stringify(o) } }).text) };
}
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const { ctx, sheets, Sheet, post } = world();
const lvl = game.records.find((r) => r.kind === 'level'), [base, late] = game.records.filter((r) => r.kind === 'scan');
const id = (n) => `ABCDEF-${n}-XYZ`;
ctx.setupTabs(); ok(Object.keys(sheets).length === 9, 'nine tabs'); ok(ctx.makeFiveCodes().every((c) => ctx.validCode_(c)) && game.codes.every((c) => ctx.validCode_(c)), 'codes match the game');
ok(JSON.parse(ctx.doGet().text).version === 4, 'the address shows version 4');
sheets.Roster.appendRow([game.code, '', new Date()]);
// ---- records from the game ----
let res = post({ format: 1, records: game.records }); ok(res.ok && res.got.length === game.records.length, 'all records taken ' + JSON.stringify(res));
const L = sheets.Levels.rows, S = sheets.Scans.rows, M = sheets['Missed words'].rows, H = ctx.TABS.scans.head, at = (n) => H.indexOf(n);
ok(L.length === 2 && L[1][5] === 'Win' && L[1][11] === 33 && L[1][2] instanceof Date && L[1][16] === '1 / 1 / 1', 'level row; the checker cell stays text: ' + L[1][16]);
ok(M[1][4] === 'true' && M[1][5] === 'ue', 'the word true stays true: ' + JSON.stringify(M[1].slice(4, 8)));
ok(S.length === 3 && S[1][3] === 'Baseline' && S[2][3] === 'Re-scan', 'baseline and later scan');
ok(S[1][at('Word check')].startsWith('short-a-i 3 of 4; short-o-u-e 4 of 4; ') && !/made-up/.test(S[1][at('Word check')]), 'right of 4: ' + S[1][at('Word check')].slice(0, 60));
ok(S[1][at('Words right')] === '56 of 64 read' && S[2][at('Words right')] === '0 of 8 read', 'words right ' + S[1][at('Words right')]);
ok(S[1][at('Questions right')] === '4 of 8' && S[1][at('Detail right')] === '4 of 4' && S[1][at('Inference right')] === '0 of 4', 'questions stay text');
ok(S[1][at('Middle words a minute')] === 55 && /^scan-trench: 44\/90 words, 31.5 a minute; questions 1 of 2$/.test(S[1][at('Passage 4 (longer)')]), 'story 4 has its own cell: ' + S[1][at('Passage 4 (longer)')]);
ok(S[2][at('Passage 4 (longer)')] === '' && /^scan-ledge/.test(S[2][at('Passage 3')]) && S[2][at('Stopped after')] === 'short-o-u-e', 'an early stop leaves story 4 empty');
ok(JSON.parse(S[1][at('Data')]).pieces.length === 4, 'the full record is in Data');
res = post({ records: game.records }); ok(res.got.length === game.records.length && L.length === 2 && S.length === 3, 'a resend adds nothing');
// ---- Seal tap score ----
const seal = (n, s) => { post({ records: [{ ...lvl, id: id(n), seal: s, missed: [] }] }); return L[L.length - 1][19]; };
ok(seal(1, { mode: 'tap', right: 1, total: 3 }) === 'tap check 1 of 3' && seal(2, { mode: 'tap', right: 0, total: 3 }) === 'tap check 0 of 3' && seal(3, { mode: 'tap', right: 3, total: 3 }) === 'tap check 3 of 3', 'Seal tap score');
ok(seal(4, { mode: 'aloud', right: 80, total: 88, wcpm: 71.2 }) === '80/88 words, 71.2 a minute' && seal(5, null) === '', 'Seal read aloud, and no Seal');
// ---- a scan from the older game ----
post({ records: [{ ...late, id: id(6), groups: [{ g: 'blends', real: [1, 2], made: [2, 2] }] }] });
ok(S[S.length - 1][at('Word check')] === 'blends 1 of 2 (made-up 2 of 2)' && S[S.length - 1][at('Words right')] === '3 of 4 read', 'older record: ' + S[S.length - 1][at('Word check')]);
// ---- an earlier scan sent late becomes the Baseline ----
post({ records: [{ ...base, id: id(7), at: '2026-01-05T15:00:00.000Z' }] }); ok(S[S.length - 1][3] === 'Baseline' && S[1][3] === 'Re-scan', 'earliest scan is the Baseline');
// ---- past 1,000 rows ----
const many = Array.from({ length: 30 }, (_, i) => ({ ...lvl, id: id(100 + i), missed: Array.from({ length: 40 }, () => lvl.missed[0]) }));
res = post({ records: many }); ok(res.ok && res.got.length === 30 && M.length > 1200, 'more than 1,000 missed words ' + M.length);
// ---- the rest, as before ----
res = post({ records: [{ ...lvl, id: id(8), code: ctx.makeCode_() }, { ...lvl, id: id(9), v: 9 }, { id: 'bad' }, { v: 1, kind: 'test', id: id(10), code: 'TEST' }] });
ok(res.got.length === 3 && sheets.Holding.rows.length === 2 && sheets.Checks.rows.length === 2, 'holding, bad records, test record');
ok(!post('nope').ok && !post({}).ok && !post({ records: new Array(51).fill({}) }).ok, 'junk refused'); ok(ctx.cell_('=X()') === "'=X()", 'formula guard');
sheets.Paste.appendRow(['RR1 ' + JSON.stringify({ ...lvl, id: id(11) })]); ok(ctx.addPastedReports() === 1, 'pasted report');
ok(/^cb\(\{"ok":true,"got":\["ABCDEF-12-XYZ"\]\}\);$/.test(ctx.doGet({ parameter: { callback: 'cb', d: JSON.stringify({ records: [{ v: 1, kind: 'test', id: id(12) }] }) } }).text), 'signed-in send');
// ---- his Sheet as it is today: 20 scan columns and an old row ----
const old = world(); const oh = ctx.TABS.scans.head.slice(0, 20); old.sheets.Scans = new old.Sheet('Scans'); old.sheets.Scans.rows = [oh.slice(), oh.map((_, i) => (i === 1 ? game.code : i === 2 ? new Date('2026-12-20') : i === 3 ? 'Baseline' : 'x'))];
old.ctx.setupTabs(); old.sheets.Roster.appendRow([game.code]); old.post({ records: [base] });
const O = old.sheets.Scans.rows; ok(O[0].length === ctx.TABS.scans.head.length && O[0][20] === 'Passage 4 (longer)' && O[1][19] === 'x' && O[1].length === 20 && O[2][3] === 'Re-scan' && /^scan-trench/.test(O[2][20]), 'an older Sheet gets the two new columns at the right end');
// ---- version 3: the Mic on column ----
const mw = world(), ask = (c) => JSON.parse(mw.ctx.doGet({ parameter: { mic: c } }).text), RO = () => mw.sheets.Roster.rows;
mw.sheets.Roster = new mw.Sheet('Roster'); mw.sheets.Roster.rows = [['Code', 'Note (no names)', 'Made on'], [game.code, 'playtest', new Date()]]; // his Sheet today
ok(ask(game.code).mic === 'off', 'before the column is there, every mic is off');
mw.ctx.setupTabs(); ok(RO()[0].length === 4 && /^Mic on/.test(RO()[0][3]) && RO()[1][3] === false && RO()[1][1] === 'playtest', 'Set up the tabs adds the column, every box empty, notes kept: ' + JSON.stringify(RO()[0]));
let mr = ask(game.code); ok(mr.ok && mr.mic === 'off' && mr.code === game.code && mr.version === 4 && Object.keys(mr).sort().join() === 'code,mic,ok,version', 'an empty box is off, and the answer holds nothing else: ' + JSON.stringify(mr));
RO()[1][3] = true; ok(ask(game.code).mic === 'on' && ask(' ' + game.code.toLowerCase() + ' ').mic === 'on', 'a ticked box is on');
mw.ctx.setupTabs(); ok(RO()[1][3] === true && RO()[0].length === 4, 'setting up again keeps the tick and adds no second column');
const five = mw.ctx.makeFiveCodes(); ok(five.length === 5 && RO().length === 7 && RO().slice(2).every((r) => r[3] === false) && five.every((c) => ask(c).mic === 'off') && RO()[1][3] === true, 'five new codes start with the mic off');
ok(mw.sheets.Roster.boxes.size === 6, 'a tick box for each of the 6 codes');
RO()[1][3] = false; ok(ask(game.code).mic === 'off', 'unticking turns it off');
for (const [v, w] of [['yes', 'on'], ['Yes ', 'on'], ['x', 'on'], ['no', 'off'], ['', 'off'], ['not yet', 'off'], [undefined, 'off'], [0, 'off'], [1, 'off']]) { RO()[1][3] = v; ok(ask(game.code).mic === w, 'typed ' + v + ' is ' + w); }
RO()[1][3] = true; RO().push([game.code, '', '', false]); ok(ask(game.code).mic === 'off', 'a code listed twice with one empty box is off'); RO().pop();
ok(ask(mw.ctx.makeCode_()).mic === 'off' && ask('RR-0000').mic === 'off' && ask('').mic === 'off' && ask('<script>').mic === 'off', 'a code not on the Roster and junk are off');
ok(mw.post({ records: [{ ...lvl, id: id(50) }] }).ok && mw.sheets.Levels.rows.length === 2, 'records still arrive for a code with a tick');
ok(/^cb\(\{"ok":true,"code":".*","mic":"on","version":4\}\);$/.test(mw.ctx.doGet({ parameter: { callback: 'cb', mic: game.code } }).text), 'signed-in ask');
const own = world(); own.sheets.Roster = new own.Sheet('Roster'); own.sheets.Roster.rows = [['Code', 'Note (no names)', 'Made on', 'Group'], [game.code, '', '', 'yes']];
own.ctx.setupTabs(); ok(own.sheets.Roster.rows[0][3] === 'Group' && /^Mic on/.test(own.sheets.Roster.rows[0][4]) && own.sheets.Roster.rows[1][4] === false && JSON.parse(own.ctx.doGet({ parameter: { mic: game.code } }).text).mic === 'off', "a teacher's own fourth column is left alone and never read as the mic");
// ---- version 4: the Voice fits tab ----
const fw = world(); fw.ctx.setupTabs(); fw.sheets.Roster.appendRow([game.code, '', new Date(), true]); let fn = 300; const other = fw.ctx.makeCode_();
const fit = (o) => fw.post({ records: [{ v: 1, kind: 'fit', id: id(fn++), code: game.code, dev: 'ABCDEF', at: '2027-01-12T15:00:00.000Z', fit: '\u03b8>t', label: 't for th (thin)', word: 'thin', act: 'save', by: 'student', ...o }] }).got.length;
const FR = () => fw.sheets['Voice fits'].rows.slice(1), st = (k, c = game.code) => JSON.parse(fw.ctx.doGet({ parameter: { mic: c, fits: k } }).text).fits;
ok(fit({}) === 1 && FR().length === 1 && FR()[0][2] === 't for th (thin)' && FR()[0][4] === 'thin' && FR()[0][5] === 'Saved by the student' && FR()[0][6] === false && FR()[0][7] === false, 'a saved fit gets a row by name, both boxes empty: ' + JSON.stringify(FR()[0]));
ok(fw.sheets['Voice fits'].boxes.size === 2, 'two tick boxes'); ok(JSON.stringify(st('\u03b8>t')) === '{"\u03b8>t":"on"}', 'in use');
FR()[0][6] = true; ok(st('\u03b8>t')['\u03b8>t'] === 'off', 'Turn off ticked'); fit({}); ok(FR().length === 1 && FR()[0][6] === true && st('\u03b8>t')['\u03b8>t'] === 'off', 'saving it again adds no row and does not clear the tick');
FR()[0][7] = true; ok(st('\u03b8>t')['\u03b8>t'] === 'off', 'off wins over approved'); FR()[0][6] = false; ok(st('\u03b8>t')['\u03b8>t'] === 'ok', 'approved');
fit({ act: 'remove' }); ok(FR().length === 1 && FR()[0][5] === 'Removed by the student', 'removed by the student shows'); fit({ fit: 'ease>sh', label: 'easier grading for sh', by: 'teacher' }); ok(FR().length === 2 && FR()[1][7] === true && FR()[1][5] === 'Saved by a teacher', 'a teacher save is approved');
for (const bad of ['=X()>t', 'dog>ship', 'a b>c', '', null, 5, 'ease>', '<b>>t']) fit({ fit: bad }); ok(FR().length === 2, 'junk fits are dropped'); fit({ fit: 'v>b', label: '=HYPERLINK("x")' }); ok(FR()[2][2].startsWith("'="), 'formula guard on the name');
ok(JSON.stringify(st('b>v,\u0283>t\u0283')) === '{}' && JSON.stringify(st('\u03b8>t', other)) === '{}' && !('fits' in JSON.parse(fw.ctx.doGet({ parameter: { mic: game.code } }).text)), 'it never lists fits: only the ones named, only for that code');
ok(fw.post({ records: [{ v: 1, kind: 'fit', id: id(fn++), code: other, at: '2027-01-12T15:00:00.000Z', fit: 'v>b', label: 'x', word: 'van', act: 'save', by: 'student' }] }).ok && FR().length === 3 && fw.sheets.Holding.rows.length === 2, 'a code not on the Roster waits on Holding');
console.log(`${pass} of ${pass + fail} passed`); process.exit(fail ? 1 : 0);
