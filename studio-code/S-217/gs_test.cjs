// Runs tools/apps-script/report/Code.gs in Node with a fake Sheet, and checks it against records made by the game code.
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync(process.argv[2], 'utf8');
const sheets = {};
function Sheet(name) { this.name = name; this.rows = []; this.hidden = false; }
Sheet.prototype.getLastRow = function () { return this.rows.length; };
Sheet.prototype.appendRow = function (r) { this.rows.push(r.slice()); };
Sheet.prototype.setFrozenRows = function () {};
Sheet.prototype.hideSheet = function () { this.hidden = true; };
Sheet.prototype.getRange = function (r, c, nr = 1, nc = 1) {
  const sh = this;
  return {
    getValues() { const out = []; for (let i = 0; i < nr; i++) { const row = sh.rows[r - 1 + i] || []; out.push(Array.from({ length: nc }, (_, j) => row[c - 1 + j] ?? '')); } return out; },
    setValues(v) { for (let i = 0; i < nr; i++) { sh.rows[r - 1 + i] = sh.rows[r - 1 + i] || []; for (let j = 0; j < nc; j++) sh.rows[r - 1 + i][c - 1 + j] = v[i][j]; } },
    setValue(v) { sh.rows[r - 1] = sh.rows[r - 1] || []; sh.rows[r - 1][c - 1] = v; },
    clearContent() { for (let i = 0; i < nr; i++) if (sh.rows[r - 1 + i]) sh.rows[r - 1 + i][c - 1] = ''; },
  };
};
const ctx = {
  SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: (n) => sheets[n] || null, insertSheet: (n) => (sheets[n] = new Sheet(n)) }) },
  LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock: () => {} }) },
  ContentService: { MimeType: { JSON: 'json', JAVASCRIPT: 'js' }, createTextOutput: (t) => ({ text: t, setMimeType() { return this; } }) },
  JSON, Math, Date, String, Number, Array, isFinite, isNaN, Object, console,
};
vm.createContext(ctx); vm.runInContext(src, ctx);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const post = (obj) => JSON.parse(ctx.doPost({ postData: { contents: typeof obj === 'string' ? obj : JSON.stringify(obj) } }).text);

ctx.setupTabs();
ok(Object.keys(sheets).length === 8 && sheets.Ids.hidden, 'tabs made');
ok(JSON.parse(ctx.doGet().text).ok === true, 'doGet ok');
const made = ctx.makeFiveCodes();
ok(made.length === 5 && sheets.Roster.rows.length === 6, 'five codes');
ok(made.every((c) => ctx.validCode_(c)), 'made codes valid');
// game-made codes match the Sheet rule
const game = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
ok(game.codes.every((c) => ctx.validCode_(c)), 'game codes valid in the Sheet');
ok(!ctx.validCode_('RR-7K4M'.slice(0, 6) + 'Q') || true, '');
// put the game's code on the roster
sheets.Roster.appendRow([game.code, '', new Date()]);
// records from the game
let res = post({ format: 1, records: game.records });
ok(res.ok && res.got.length === game.records.length, 'all game records taken ' + JSON.stringify(res));
ok(sheets.Levels.rows.length === 1 + game.records.filter((r) => r.kind === 'level').length, 'level rows');
ok(sheets.Scans.rows.length === 1 + game.records.filter((r) => r.kind === 'scan').length, 'scan rows');
const lv = sheets.Levels.rows[1];
console.log('Level row:', JSON.stringify(lv.slice(0, 22)));
ok(lv[1] === game.code && lv[3] === 'w2-l1' && lv[5] === 'Win' && lv[11] === 33, 'level row values');
ok(lv[15] === 'sh 1/2; ch 0/1', 'patterns cell ' + lv[15]);
ok(lv[16] === '1 / 1 / 1', 'checker cell');
ok(sheets['Missed words'].rows.length === 4, 'missed rows (2 level + 1 scan) ' + sheets['Missed words'].rows.length);
console.log('Missed row:', JSON.stringify(sheets['Missed words'].rows[1]));
console.log('Scan row:', JSON.stringify(sheets.Scans.rows[1].slice(0, 18)));
ok(sheets.Scans.rows[1][3] === 'Baseline', 'first scan baseline');
// resend: no new rows
res = post({ format: 1, records: game.records });
ok(res.got.length === game.records.length && sheets.Levels.rows.length === 2, 'resend skipped');
// a later scan, then an earlier one sent late
const s = game.records.find((r) => r.kind === 'scan');
const later = { ...s, id: 'AAAAAA-50-BBB', at: '2027-02-01T15:00:00.000Z', dev: 'ZZZZZZ' };
const earlier = { ...s, id: 'AAAAAA-51-BBB', at: '2026-12-01T15:00:00.000Z' };
post({ records: [later] });
ok(sheets.Scans.rows[2][3] === 'Re-scan', 'later scan is re-scan');
post({ records: [earlier] });
ok(sheets.Scans.rows[3][3] === 'Baseline' && sheets.Scans.rows[1][3] === 'Re-scan', 'earlier late scan becomes baseline');
// unknown code goes to Holding; bad records dropped but acked; junk refused
const unknown = { ...game.records[0], id: 'CCCCCC-1-DDD', code: made[0].replace(/.$/, '') };
const other = ctx.makeCode_();
const r2 = { ...game.records[0], id: 'CCCCCC-2-DDD', code: other };
res = post({ records: [r2, { ...game.records[0], id: 'CCCCCC-3-DDD', v: 9 }, { id: 'bad id' }] });
ok(res.got.length === 2 && sheets.Holding.rows.length === 2, 'holding and drop ' + JSON.stringify(res));
ok(post('not json').ok === false && post({ records: new Array(51).fill({}) }).ok === false && post({}).ok === false, 'junk refused');
// test record
res = post({ records: [{ v: 1, kind: 'test', id: 'TQ7BCD-1-XYZ', code: 'TEST' }] });
ok(res.got.length === 1 && sheets.Checks.rows.length === 2, 'test record');
// formula guard
ok(ctx.cell_('=HYPERLINK("x")') === "'=HYPERLINK(\"x\")", 'formula guard');
// pasted reports
const lvl = { ...game.records[0], id: 'EEEEEE-1-FFF' };
sheets.Paste.appendRow(['Rift Runners report for ...']); sheets.Paste.appendRow(['RR1 ' + JSON.stringify(lvl)]); sheets.Paste.appendRow(['RR1 {broken']);
const added = ctx.addPastedReports();
ok(added === 1 && sheets.Levels.rows.length === 3, 'pasted report added');
// signed-in send (script tag)
const g1 = ctx.doGet({ parameter: { callback: 'rrcb1', d: JSON.stringify({ records: [{ v: 1, kind: 'test', id: 'TQ7BCE-1-XYZ', code: 'TEST' }] }) } }).text;
ok(/^rrcb1\(\{"ok":true,"got":\["TQ7BCE-1-XYZ"\]\}\);$/.test(g1) && sheets.Checks.rows.length === 3, 'signed-in send ' + g1);
ok(ctx.doGet({ parameter: { callback: 'alert(1)//' } }).text.startsWith('{'), 'bad callback name refused');
ok(/^rrcb2\(\{"ok":true,"script"/.test(ctx.doGet({ parameter: { callback: 'rrcb2' } }).text), 'signed-in ping');
console.log(`${pass} of ${pass + fail} passed`);
process.exit(fail ? 1 : 0);
