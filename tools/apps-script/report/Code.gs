/**
 * Rift Runners teacher report: the Sheet script (Claude, Dec 13, 2026). Record format 1.
 * Version 2 (Dec 29, 2026): the Rift Scan as right of 4 with a fourth story, the real Rift Seal tap score, and every
 * text cell kept as text (the word true stays true, and a score never turns into a date).
 * Version 3 (Dec 31, 2026): the Mic on column of the Roster tab. The game asks whether one code may use the microphone.
 * Version 4 (Jan 1, 2027): the Voice fits tab. Each fit a student saves shows by name, with a box to turn it off and a box to approve it.
 * The teacher page (Dec 31, 2026) is in this file too, below the receiving part: menu "Rift Runners", "Open the teacher page".
 * Built by tools/apps-script/report/build.mjs from the src folder. Change the src files, never the built Code.gs.
 * Plan: docs/TEACHER-REPORT.md. Setup steps for the teacher: docs/TEACHER-SHEET-SETUP.md.
 *
 * Paste this whole file into the Sheet's Apps Script editor (Extensions, Apps Script), replacing what is there.
 * Deploy it as a web app: Execute as "Me", Who has access "Anyone".
 *
 * What it does:
 *  - Takes records the game posts and adds rows. No record can be read back through its address. It answers only
 *    whether the mic is on or off for a code (?mic=RR-XXXX), and for voice fits the game names itself, whether the teacher turned
 *    each one off or approved it. It never lists a code's fits.
 *  - Shows the teacher page inside the Sheet, to people who can open the Sheet.
 *  - Keeps only codes listed on the Roster tab. Records for other codes wait on the Holding tab (at most 500 rows),
 *    so a code added to the Roster late can still be recovered by hand.
 *  - Skips a record it already has (the game may send one twice).
 *  - Marks each student's earliest Rift Scan as the Baseline, even when they started over on a new device.
 *  - Menu "Rift Runners": set up the tabs, make student codes, add pasted reports (the "Copy my report" fallback).
 *
 * Privacy: codes only. Never type a student's name, ID or initials anywhere in this Sheet.
 */

var FORMAT = 1;
var VERSION = 4; // the receiving part's own version (the teacher page has PAGE_VERSION); opening the web app address shows it
var TAG = 'RR'; // this teacher's code start. Mr. Scott is RR. Another teacher's copy changes only this line.
var CODE_CHARS = '23456789BCDFGHJKMNPQRTVWXZ';
var WEIGHTS = [1, 3, 5, 7, 9, 11];
var MAX_BODY = 200000;
var MAX_RECORDS = 50;
var HOLDING_MAX = 500;

var TABS = {
  roster: { name: 'Roster', head: ['Code', 'Note (no names)', 'Made on'] },
  records: {
    name: 'Levels',
    head: ['Received', 'Code', 'Played on', 'Level', 'Difficulty', 'Result', 'Stars', 'Waves', 'Minutes', 'Words',
      'First try', 'First try %', 'Made-up words', 'Made-up first try', 'Heard first', 'Patterns (first try / words)',
      'Checker (speech / Chrome / tap)', 'Supports on', 'Support use', 'Seal', 'Device', 'Record id', 'Data']
  },
  missed: { name: 'Missed words', head: ['Received', 'Code', 'Played on', 'Where', 'Word', 'Pattern', 'Made-up', 'How', 'Wrong picks', 'Heard first'] },
  scans: {
    name: 'Scans',
    head: ['Received', 'Code', 'Scanned on', 'Baseline or re-scan', 'Why', 'Middle words a minute', 'Passage 1', 'Passage 2',
      'Passage 3', 'Questions right', 'Detail right', 'Inference right', 'Word check', 'Stopped after', 'Minutes',
      'Checker (speech / Chrome / tap)', 'Scan on this device', 'Device', 'Record id', 'Data', 'Passage 4 (longer)', 'Words right']
  },
  fits: {
    name: 'Voice fits',
    head: ['Received', 'Code', 'Voice fit', 'Saved on', 'Word', 'Status', 'Turn off (tick)', 'Count in Rift Scan (tick)', 'Device', 'Fit', 'Record id']
  },
  holding: { name: 'Holding', head: ['Received', 'Code', 'Kind', 'Record id', 'Data'] },
  checks: { name: 'Checks', head: ['Received', 'What arrived'] },
  paste: { name: 'Paste', head: ['Paste "Copy my report" text in column A below, then use Rift Runners > Add pasted reports'] },
  ids: { name: 'Ids', head: ['Record id'] }
};

// ---------- menu and setup ----------

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Rift Runners')
    .addItem('Open the teacher page', 'openTeacherPage')
    .addSeparator()
    .addItem('Set up the tabs', 'setupTabs')
    .addItem('Make 5 student codes', 'makeFiveCodes')
    .addItem('Add pasted reports', 'addPastedReports')
    .addToUi();
}

function tab_(key) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var t = TABS[key];
  var sh = ss.getSheetByName(t.name);
  if (!sh) {
    sh = ss.insertSheet(t.name);
    sh.getRange(1, 1, 1, t.head.length).setValues([t.head]);
    sh.setFrozenRows(1);
    if (key === 'ids') sh.hideSheet();
  }
  return sh;
}

/** A Sheet made by an older script gets the headings of the new columns (always added at the right end, so old rows still line up). */
function newHeads_(sh, key) {
  var head = TABS[key].head;
  var have = sh.getLastColumn();
  if (have < head.length) {
    addColumns_(sh, head.length);
    sh.getRange(1, have + 1, 1, head.length - have).setValues([head.slice(have)]);
  }
}
function addColumns_(sh, want) {
  var max = sh.getMaxColumns();
  if (max < want) sh.insertColumnsAfter(max, want - max);
}

/**
 * Adds rows under the last one. The cells of a text value are set to plain text first, so Google Sheets keeps them as written:
 * the word true stays true, and 5 / 6 never becomes a date. Numbers and dates stay numbers and dates.
 */
function addRows_(sh, rows) {
  if (!rows.length) return;
  var first = sh.getLastRow() + 1, wide = rows[0].length;
  var max = sh.getMaxRows();
  if (max < first + rows.length - 1) sh.insertRowsAfter(max, first + rows.length - 1 - max);
  addColumns_(sh, wide);
  var range = sh.getRange(first, 1, rows.length, wide);
  range.setNumberFormats(rows.map(function (row) {
    return row.map(function (v) { return typeof v === 'string' ? '@' : v && v.getTime ? 'm/d/yyyy h:mm:ss' : 'General'; });
  }));
  range.setValues(rows);
}

function setupTabs() {
  for (var k in TABS) newHeads_(tab_(k), k);
  micBoxes_();
}

// ---------- the microphone: one tick box for each code on the Roster tab ----------

var MIC_HEAD = 'Mic on (tick after a parent signs)';

/** The column of the Mic on heading, or 0. The heading may stand anywhere, so a teacher's own column is never used by mistake. */
function micColumn_(sh) {
  var wide = sh.getLastColumn();
  if (wide < 1) return 0;
  var head = sh.getRange(1, 1, 1, wide).getValues()[0];
  for (var i = 0; i < head.length; i++) if (/^mic on\b/i.test(String(head[i]).trim())) return i + 1;
  return 0;
}

/** On only for a ticked box, or for yes, on or x typed by hand. Anything else, blank included, is off. */
function micYes_(v) {
  return v === true || /^(true|yes|y|on|x|s\u00ed|si)$/i.test(String(v === null || v === undefined ? '' : v).trim());
}

/** Adds the Mic on column the first time, and a tick box for every code that has none. Ticks already there stay. */
function micBoxes_() {
  var sh = tab_('roster');
  var col = micColumn_(sh);
  if (!col) {
    col = sh.getLastColumn() + 1;
    addColumns_(sh, col);
    sh.getRange(1, col).setValue(MIC_HEAD);
  }
  var n = sh.getLastRow() - 1;
  if (n < 1) return;
  var codes = sh.getRange(2, 1, n, 1).getValues();
  var ticks = sh.getRange(2, col, n, 1).getValues();
  for (var i = 0; i < n; i++) {
    if (!String(codes[i][0] || '').trim()) continue;
    var cell = sh.getRange(i + 2, col);
    var yes = micYes_(ticks[i][0]);
    cell.insertCheckboxes();
    cell.setValue(yes);
  }
}

/** May this code use the mic? A code that is not on the Roster, or stands there twice with one box empty, is off. */
function micOn_(code) {
  if (!validCode_(code)) return false;
  var sh = tab_('roster');
  var col = micColumn_(sh);
  var n = sh.getLastRow() - 1;
  if (!col || n < 1) return false;
  var vals = sh.getRange(2, 1, n, col).getValues();
  var found = false;
  for (var i = 0; i < n; i++) {
    if (String(vals[i][0] || '').trim().toUpperCase() !== code) continue;
    if (!micYes_(vals[i][col - 1])) return false;
    found = true;
  }
  return found;
}

// ---------- codes (the same rule as the game, src/lib/teacherReport.ts) ----------

function checkChar_(s) {
  var sum = 0;
  for (var i = 0; i < s.length; i++) {
    var n = i < 2 ? s.charCodeAt(i) - 65 : CODE_CHARS.indexOf(s.charAt(i));
    sum += WEIGHTS[i] * Math.max(0, n);
  }
  return CODE_CHARS.charAt(sum % CODE_CHARS.length);
}

function makeCode_() {
  var body = '';
  for (var i = 0; i < 3; i++) body += CODE_CHARS.charAt(Math.floor(Math.random() * CODE_CHARS.length));
  return TAG + '-' + body + checkChar_(TAG + body);
}

function validCode_(code) {
  if (typeof code !== 'string' || !/^[A-Z]{2}-[0-9A-Z]{4}$/.test(code)) return false;
  var s = code.replace('-', '');
  for (var i = 2; i < 6; i++) if (CODE_CHARS.indexOf(s.charAt(i)) < 0) return false;
  return checkChar_(s.slice(0, 5)) === s.charAt(5);
}

function rosterCodes_() {
  var sh = tab_('roster');
  var n = sh.getLastRow() - 1;
  var out = {};
  if (n < 1) return out;
  var vals = sh.getRange(2, 1, n, 1).getValues();
  for (var i = 0; i < vals.length; i++) {
    var c = String(vals[i][0] || '').trim().toUpperCase();
    if (c) out[c] = true;
  }
  return out;
}

function makeFiveCodes() {
  var have = rosterCodes_();
  var sh = tab_('roster');
  var made = [];
  while (made.length < 5) {
    var c = makeCode_();
    if (!have[c]) {
      have[c] = true;
      made.push(c);
      sh.appendRow([c, '', new Date()]);
    }
  }
  micBoxes_(); // a new code starts with the mic off
  return made;
}

// ---------- receiving ----------

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/**
 * Opening the address in a browser shows a short "ok" answer (handy to check the deploy).
 * Signed-in send (Dec 13): when the district allows only its own accounts, the game sends through a script tag
 * with the student's district sign-in: ?callback=<name>&d=<{"records":[...]}> and gets <name>({...}) back.
 * The script never reads or stores who is signed in.
 */
function doGet(e) {
  var p = (e && e.parameter) || {};
  var cb = typeof p.callback === 'string' && /^[A-Za-z_$][A-Za-z0-9_$]{0,40}$/.test(p.callback) ? p.callback : '';
  var reply = { ok: true, script: 'rift-runners-report', format: FORMAT, version: VERSION };
  if (cb && typeof p.d === 'string' && p.d) {
    reply = receive_(p.d);
  } else if (typeof p.mic === 'string') {
    var code = p.mic.trim().toUpperCase().slice(0, 10);
    reply = { ok: true, code: code, mic: micOn_(code) ? 'on' : 'off', version: VERSION };
    if (typeof p.fits === 'string' && p.fits) reply.fits = fitStates_(code, p.fits.split(',').slice(0, 40));
  }
  if (!cb) return json_(reply);
  return ContentService.createTextOutput(cb + '(' + JSON.stringify(reply) + ');')
    .setMimeType(ContentService.MimeType.JAVASCRIPT);
}

function doPost(e) {
  var text = e && e.postData && typeof e.postData.contents === 'string' ? e.postData.contents : '';
  return json_(receive_(text));
}

/** Both ways in (POST body, or the signed-in send's d= text) end here. */
function receive_(text) {
  if (!text || text.length > MAX_BODY) return { ok: false, error: 'empty or too big' };
  var body;
  try {
    body = JSON.parse(text);
  } catch (err) {
    return { ok: false, error: 'not JSON' };
  }
  if (!body || !Array.isArray(body.records)) return { ok: false, error: 'no records' };
  if (body.records.length > MAX_RECORDS) return { ok: false, error: 'too many records' };
  var lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return { ok: false, error: 'busy, try again' };
  try {
    return { ok: true, got: addRecords_(body.records) };
  } finally {
    lock.releaseLock();
  }
}

/** Adds records and returns the ids the device may forget (added now, already here, or not usable at all). */
function addRecords_(records) {
  var got = [];
  var known = knownIds_();
  var roster = rosterCodes_();
  var now = new Date();
  for (var i = 0; i < records.length; i++) {
    var r = records[i];
    if (!r || typeof r !== 'object' || typeof r.id !== 'string' || !/^[0-9A-Z]{6}-\d{1,7}-[0-9A-Z]{3}$/.test(r.id)) continue;
    if (known[r.id]) {
      got.push(r.id);
      continue;
    }
    if (r.kind === 'test') {
      tab_('checks').appendRow([now, 'Test record ' + r.id + ' arrived']);
    } else if (r.v !== FORMAT || (r.kind !== 'level' && r.kind !== 'scan' && r.kind !== 'fit') || !validCode_(r.code)) {
      // not usable: drop it so the device does not resend it forever
    } else if (!roster[r.code]) {
      holdRecord_(r, now);
    } else if (r.kind === 'level') {
      addLevel_(r, now);
    } else if (r.kind === 'fit') {
      addFit_(r, now);
    } else {
      addScan_(r, now);
    }
    known[r.id] = true;
    tab_('ids').appendRow([r.id]);
    got.push(r.id);
  }
  return got;
}

function knownIds_() {
  var sh = tab_('ids');
  var n = sh.getLastRow() - 1;
  var out = {};
  if (n < 1) return out;
  var vals = sh.getRange(2, 1, n, 1).getValues();
  for (var i = 0; i < vals.length; i++) out[String(vals[i][0])] = true;
  return out;
}

// ---------- rows ----------

/** Cell text: short, and never read as a formula. */
function cell_(v, max) {
  var s = v === null || v === undefined ? '' : String(v);
  s = s.slice(0, max || 200);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}
function num_(v) {
  var n = Number(v);
  return isFinite(n) && n >= 0 ? Math.round(n * 10) / 10 : '';
}
function day_(iso) {
  var d = new Date(String(iso || ''));
  return isNaN(d.getTime()) ? '' : d;
}
function data_(r) {
  var s = JSON.stringify(r);
  return cell_(s.length > 45000 ? s.slice(0, 45000) : s, 45000);
}
function checker_(c) {
  c = c || {};
  return num_(c.azure || 0) + ' / ' + num_(c.chrome || 0) + ' / ' + num_(c.tap || 0);
}

function addLevel_(r, now) {
  var words = Number(r.words) || 0;
  var first = Number(r.firstTry) || 0;
  var pats = [];
  var p = r.patterns && typeof r.patterns === 'object' ? r.patterns : {};
  for (var k in p) if (Array.isArray(p[k])) pats.push(cell_(k, 12) + ' ' + num_(p[k][0]) + '/' + num_(p[k][1]));
  var u = r.use || {};
  var use = [];
  if (u.slowBlend) use.push('Slow Blend ' + num_(u.slowBlend));
  if (u.meanings) use.push('Spanish meanings ' + num_(u.meanings));
  if (u.voiceFit) use.push('Voice fit ' + num_(u.voiceFit) + (u.spanishFit ? ' (Spanish ' + num_(u.spanishFit) + ')' : ''));
  if (u.soundChecks) use.push('Sound checks ' + num_(u.soundChecksRight) + ' of ' + num_(u.soundChecks));
  var seal = '';
  if (r.seal && typeof r.seal === 'object') {
    seal = r.seal.mode === 'tap'
      ? 'tap check ' + num_(r.seal.right) + ' of ' + num_(r.seal.total || 1)
      : num_(r.seal.right) + '/' + num_(r.seal.total) + ' words, ' + num_(r.seal.wcpm) + ' a minute';
  }
  addRows_(tab_('records'), [[
    now, r.code, day_(r.at), cell_(r.level, 12), cell_(r.diff, 10), r.win ? 'Win' : 'Try', num_(r.stars), num_(r.waves),
    num_(r.minutes), num_(words), num_(first), words > 0 ? Math.round((100 * first) / words) : '', num_(r.madeUp),
    num_(r.madeUpFirstTry), num_(r.heard), pats.join('; '), checker_(r.checker),
    cell_((Array.isArray(r.supports) ? r.supports : []).join(', '), 400), use.join(', '), seal, cell_(r.dev, 8),
    r.id, data_(r)
  ]]);
  addMissed_(r, now, cell_(r.level, 12));
}

function addMissed_(r, now, where) {
  var list = Array.isArray(r.missed) ? r.missed.slice(0, 60) : [];
  if (list.length === 0) return;
  var rows = [];
  for (var i = 0; i < list.length; i++) {
    var m = list[i] || {};
    rows.push([now, r.code, day_(r.at), where, cell_(m.w, 20), cell_(m.p || m.g, 16), m.made ? 'yes' : '',
      m.how === 'tap' ? 'tap' : 'said', cell_((Array.isArray(m.picks) ? m.picks : []).join(', '), 60), m.heard ? 'yes' : '']);
  }
  addRows_(tab_('missed'), rows);
}

function addScan_(r, now) {
  var ps = Array.isArray(r.passages) ? r.passages : [];
  var pcell = function (i) {
    var x = ps[i];
    if (!x) return '';
    var q = Array.isArray(x.questions) ? x.questions : [];
    var qr = 0;
    for (var j = 0; j < q.length; j++) if (q[j] && q[j].right) qr++;
    var read = x.mode === 'tap' ? 'read silently (tap)' : num_(x.right) + '/' + num_(x.total) + ' words, ' + num_(x.wcpm) + ' a minute';
    return cell_(x.passage, 20) + ': ' + read + '; questions ' + qr + ' of ' + q.length;
  };
  // Stories 1 to 3 by place; the longer story by its name, because a student who stopped early never reads it.
  var LONG = 'scan-trench', long4 = -1;
  for (var l = 0; l < ps.length; l++) if (ps[l] && ps[l].passage === LONG) long4 = l;
  var short_ = function (i) { return i === long4 ? '' : pcell(i); };
  var qRight = 0, qAll = 0, dR = 0, dA = 0, iR = 0, iA = 0;
  for (var i = 0; i < ps.length; i++) {
    var qs = Array.isArray(ps[i].questions) ? ps[i].questions : [];
    for (var j = 0; j < qs.length; j++) {
      var q = qs[j] || {};
      qAll++; if (q.right) qRight++;
      if (q.type === 'detail') { dA++; if (q.right) dR++; }
      if (q.type === 'inference') { iA++; if (q.right) iR++; }
    }
  }
  var gs = Array.isArray(r.groups) ? r.groups : [];
  var gtext = [], wRight = 0, wAll = 0;
  for (var g = 0; g < gs.length; g++) {
    var x = gs[g] || {};
    var real = Array.isArray(x.real) ? x.real : [0, 0];
    var made = Array.isArray(x.made) ? x.made : [0, 0];
    wRight += (Number(real[0]) || 0) + (Number(made[0]) || 0);
    wAll += (Number(real[1]) || 0) + (Number(made[1]) || 0);
    // Real words only since Dec 29, 2026: right of 4. A record from the older scan still shows its made-up words apart.
    gtext.push(cell_(x.g, 20) + ' ' + num_(real[0]) + ' of ' + num_(real[1]) + (Number(made[1]) ? ' (made-up ' + num_(made[0]) + ' of ' + num_(made[1]) + ')' : ''));
  }
  var sh = tab_('scans');
  newHeads_(sh, 'scans');
  var label = scanLabel_(sh, r.code, day_(r.at));
  addRows_(sh, [[
    now, r.code, day_(r.at), label, cell_(r.reason, 30), r.wcpmMiddle === null || r.wcpmMiddle === undefined ? 'tap only' : num_(r.wcpmMiddle),
    short_(0), short_(1), short_(2), qRight + ' of ' + qAll, dR + ' of ' + dA, iR + ' of ' + iA, gtext.join('; '), cell_(r.stoppedAfter, 20),
    num_(r.minutes), checker_(r.checker), num_(r.scanNo), cell_(r.dev, 8), r.id, data_(r),
    long4 < 0 ? '' : pcell(long4), wRight + ' of ' + wAll + ' read'
  ]]);
  addMissed_(r, now, 'Rift Scan');
}

/**
 * The earliest scan for a code is the Baseline. If this scan is older than the current Baseline (it was
 * sent late from an offline device), it becomes the Baseline and the other one becomes a Re-scan.
 */
function scanLabel_(sh, code, when) {
  var n = sh.getLastRow() - 1;
  if (n < 1) return 'Baseline';
  var vals = sh.getRange(2, 1, n, 4).getValues();
  var baseRow = -1;
  for (var i = 0; i < vals.length; i++) {
    if (vals[i][1] === code && vals[i][3] === 'Baseline') baseRow = i;
  }
  if (baseRow < 0) return 'Baseline';
  var baseWhen = vals[baseRow][2];
  if (when && baseWhen && when.getTime && baseWhen.getTime && when.getTime() < baseWhen.getTime()) {
    sh.getRange(baseRow + 2, 4).setValue('Re-scan');
    return 'Baseline';
  }
  return 'Re-scan';
}

// ---------- voice fits: one row for each code and fit ----------

/** 't for th' is saved as \u03b8>t, easier grading as ease>sh. Anything else is not a fit. */
function fitOk_(f) {
  return typeof f === 'string' && /^(ease>[a-z0-9_]{1,14}|[a-z\u00f0\u014b\u0250-\u02af\u03b8]{1,3}>[a-z\u00f0\u014b\u0250-\u02af\u03b8]{1,3})$/.test(f);
}

function fitRow_(vals, code, fit) {
  for (var i = 0; i < vals.length; i++) if (String(vals[i][1]) === code && String(vals[i][9]) === fit) return i;
  return -1;
}

/** A fit saved again, or removed, changes only the date and the status of its row. The teacher's ticks stay as they are. */
function addFit_(r, now) {
  if (!fitOk_(r.fit)) return;
  var sh = tab_('fits');
  var n = sh.getLastRow() - 1;
  var vals = n < 1 ? [] : sh.getRange(2, 1, n, TABS.fits.head.length).getValues();
  var teacher = r.by === 'teacher';
  var status = r.act === 'remove' ? (teacher ? 'Removed by a teacher' : 'Removed by the student') : (teacher ? 'Saved by a teacher' : 'Saved by the student');
  var at = fitRow_(vals, r.code, r.fit);
  if (at >= 0) {
    sh.getRange(at + 2, 4).setValue(day_(r.at));
    sh.getRange(at + 2, 6).setValue(status);
    return;
  }
  addRows_(sh, [[now, r.code, cell_(r.label, 40), day_(r.at), cell_(r.word, 20), status, false, teacher && r.act !== 'remove', cell_(r.dev, 8), cell_(r.fit, 20), r.id]]);
  sh.getRange(sh.getLastRow(), 7, 1, 2).insertCheckboxes();
}

/** For the fits the game names: 'off' when Turn off is ticked, 'ok' when Count in Rift Scan is ticked, else 'on'. Off wins. */
function fitStates_(code, fits) {
  var out = {};
  if (!validCode_(code)) return out;
  var sh = tab_('fits');
  var n = sh.getLastRow() - 1;
  var vals = n < 1 ? [] : sh.getRange(2, 1, n, TABS.fits.head.length).getValues();
  for (var i = 0; i < fits.length; i++) {
    if (!fitOk_(fits[i])) continue;
    var at = fitRow_(vals, code, fits[i]);
    if (at >= 0) out[fits[i]] = micYes_(vals[at][6]) ? 'off' : micYes_(vals[at][7]) ? 'ok' : 'on';
  }
  return out;
}

function holdRecord_(r, now) {
  var sh = tab_('holding');
  if (sh.getLastRow() - 1 >= HOLDING_MAX) return;
  addRows_(sh, [[now, cell_(r.code, 10), cell_(r.kind, 8), r.id, data_(r)]]);
}

// ---------- "Copy my report" fallback ----------

function addPastedReports() {
  var sh = tab_('paste');
  var n = sh.getLastRow() - 1;
  if (n < 1) return 0;
  var vals = sh.getRange(2, 1, n, 1).getValues();
  var recs = [];
  for (var i = 0; i < vals.length; i++) {
    var line = String(vals[i][0] || '').trim();
    if (line.indexOf('RR1 ') !== 0) continue;
    try {
      recs.push(JSON.parse(line.slice(4)));
    } catch (err) {
      // a damaged line is skipped
    }
  }
  var added = 0;
  for (var s = 0; s < recs.length; s += MAX_RECORDS) added += addRecords_(recs.slice(s, s + MAX_RECORDS)).length;
  sh.getRange(2, 1, n, 1).clearContent();
  return added;
}

// ---------- the teacher page (Dec 31, 2026) ----------
// Menu "Rift Runners", "Open the teacher page". It opens inside the Sheet, so only a person who can open the Sheet can open it.
// The web app address above never shows it: doGet and doPost only take records in.
// Every number comes from the Data column of the Levels and Scans tabs. Plan: docs/TEACHER-REPORT.md, "The teacher page".

var PAGE_VERSION = 1;
var DAY = 86400000;

// The numbers behind the flags and the lists. Change them here; the page's own words follow them.
var RULES = {
  lost: 4,          // the same level lost this many times and not won yet
  idle: 7,          // days without a battle
  fast: 10,         // levels won for the first time in the last 7 days
  gap: 20,          // made-up words this many points below real words...
  gapMade: 70,      // ...and under this percent...
  gapWords: 20,     // ...with at least this many of each kind
  worldLevels: 3,   // levels of one world played before "Over the goal" can show
  worldDays: 14,    // a world's flag goes away this many days after its last battle
  gridStudents: 3,  // students on one level before the level itself can be flagged
  recent: 28,       // days of play the patterns, the gap and "teach next" look at
  patWords: 10,     // words of a pattern before it is listed
  solid: 90,        // a pattern at this percent or better needs no lesson
  bucketWords: 5    // words of one kind before the chart shows a percent
};
var DIFFS = {
  easy: { label: 'Easy', goal: [1, 2] }, normal: { label: 'Normal', goal: [2, 3] },
  hard: { label: 'Hard', goal: [3, 5] }, expert: { label: 'Expert', goal: [8, 12] }
};
var DIFF_ORDER = ['easy', 'normal', 'hard', 'expert'];
var SCAN_SKILLS = [['short-a-i', 'Short a and i'], ['short-o-u-e', 'Short o, u and e'], ['digraphs', 'sh, ch, th, wh'], ['blends', 'Blends'],
  ['ng-nk-tch-floss', 'ng, nk, tch, ss'], ['silent-e-a-i', 'Silent e: a and i'], ['silent-e-o-u', 'Silent e: o and u'],
  ['soft-c-g-3-blends', 'Soft c and g, 3-letter blends'], ['ee-ea-ai-ay', 'ee, ea, ai'], ['igh-oa-ow-ou', 'igh, oa, ou'],
  ['oi-oy-aw-au', 'oi, aw, au'], ['oo-ew-ue', 'oo, ew']];
var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

function openTeacherPage() {
  var ui = SpreadsheetApp.getUi();
  var html = HtmlService.createHtmlOutput(tpHtml_(tpModel_(tpRead_(), new Date().getTime()))).setWidth(1180).setHeight(640);
  ui.showModalDialog(html, 'Rift Runners teacher page');
}

/** The numbers go into the page as text, with < > & turned into codes, so nothing in a record can act as page code. */
function tpHtml_(model) {
  var json = JSON.stringify(model).replace(/[<>&\u2028\u2029]/g, function (c) { return '\\u' + ('0000' + c.charCodeAt(0).toString(16)).slice(-4); });
  return PAGE_HTML.split('"%DATA%"').join(json);
}

/** Reads the Roster and the Data column of both tabs. It never writes. */
function tpRead_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var out = { roster: [], rows: [], unread: 0 };
  var ro = ss.getSheetByName(TABS.roster.name);
  var n = ro ? ro.getLastRow() - 1 : 0;
  var vals = n > 0 ? ro.getRange(2, 1, n, 2).getValues() : [];
  for (var i = 0; i < vals.length; i++) out.roster.push({ code: String(vals[i][0] || '').trim().toUpperCase(), note: String(vals[i][1] || '') });
  var keys = ['records', 'scans'];
  for (var k = 0; k < 2; k++) {
    var sh = ss.getSheetByName(TABS[keys[k]].name);
    var rows = sh ? sh.getLastRow() - 1 : 0;
    if (rows < 1) continue;
    var at = TABS[keys[k]].head.indexOf('Data') + 1;
    var lead = sh.getRange(2, 1, rows, 2).getValues();
    var data = sh.getRange(2, at, rows, 1).getValues();
    for (var j = 0; j < rows; j++) {
      if (!lead[j][1] && !data[j][0]) continue;
      var r = null;
      try { r = JSON.parse(String(data[j][0])); } catch (err) { r = null; }
      if (!r || typeof r !== 'object') out.unread++;
      else out.rows.push({ code: String(lead[j][1] || r.code || '').trim().toUpperCase(), got: lead[j][0] && lead[j][0].getTime ? lead[j][0].getTime() : 0, r: r });
    }
  }
  return out;
}

// ---------- small helpers ----------

function tpN_(v) { var n = Number(v); return isFinite(n) && n > 0 ? n : 0; }
function tpArr_(v) { return Array.isArray(v) ? v : []; }
function tpHas_(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
function tpPct_(a, b) { return b > 0 ? Math.round(100 * Math.min(a, b) / b) : null; }
function tpNum_(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, ','); }
function tpWord_(n) { return ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][n] || String(n); }
function tpS_(n, one, many) { return tpNum_(n) + ' ' + (n === 1 ? one : many || one + 's'); }
function tpAnd_(list) { return list.length < 2 ? list.join('') : list.slice(0, -1).join(', ') + ' and ' + list[list.length - 1]; }
function tpCap_(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
function tpDate_(day, year) { var d = new Date(day * DAY); return MONTHS[d.getUTCMonth()] + ' ' + d.getUTCDate() + (year ? ', ' + d.getUTCFullYear() : ''); }
/** A word from the game's lists: letters, an apostrophe or a dash. Anything else in a record is left out. */
function tpGame_(v) { return typeof v === 'string' && /^[A-Za-z][A-Za-z' -]{0,39}$/.test(v) ? v : ''; }
function tpText_(v) { return String(v === null || v === undefined ? '' : v).slice(0, 40); }
function tpLevel_(id, withName) {
  for (var i = 0; i < NAMES.levels.length; i++) if (NAMES.levels[i][0] === id) return 'World ' + id.charAt(1) + ', Level ' + id.charAt(4) + (withName ? ': ' + NAMES.levels[i][1] : '');
  return '';
}
function tpPattern_(k, i) { return tpHas_(NAMES.patterns, k) ? NAMES.patterns[k][i] : tpText_(k); }
function tpTop_(counts, max) {
  return Object.keys(counts).map(function (k) { return [k, counts[k]]; }).sort(function (a, b) { return b[1] - a[1] || (a[0] < b[0] ? -1 : 1); }).slice(0, max);
}

// ---------- the numbers ----------

function tpModel_(input, now) {
  var by = {}, order = [], i;
  for (i = 0; i < input.roster.length; i++) {
    var c = input.roster[i].code;
    if (!validCode_(c) || by[c]) continue;
    by[c] = { code: c, test: /test|teacher/i.test(input.roster[i].note), battles: [], scans: [] };
    order.push(c);
  }
  for (i = 0; i < input.rows.length; i++) {
    var row = input.rows[i], r = row.r, s = by[row.code];
    if (!s) continue;
    var t = Date.parse(String(r.at || ''));
    // A device with a wrong clock can say next year: then the day the Sheet got the record is used.
    var got = row.got || now;
    if (isNaN(t) || t > got + DAY) t = got;
    var tz = Math.abs(Number(r.tz)) <= 900 ? Number(r.tz) : 0;
    var e = { t: t, tz: tz, day: Math.floor((t + tz * 60000) / DAY), r: r };
    if (r.kind === 'scan') s.scans.push(e);
    else if (r.kind === 'level' && tpLevel_(r.level) && tpHas_(DIFFS, String(r.diff))) s.battles.push(e);
  }
  var students = [], waiting = [];
  for (i = 0; i < order.length; i++) {
    var st = by[order[i]];
    if (st.battles.length) students.push(tpStudent_(st, now)); else if (!st.test) waiting.push(st.code);
  }
  students.sort(function (a, b) { return a.test - b.test || a.rank - b.rank || (a.id < b.id ? -1 : 1); });
  var cls = students.filter(function (x) { return !x.test; });
  var last = input.rows.reduce(function (m, x) { return x.r && x.r.at && Date.parse(x.r.at) > m.t ? { t: Date.parse(x.r.at), tz: Math.abs(Number(x.r.tz)) <= 900 ? Number(x.r.tz) : 0 } : m; }, { t: 0, tz: 0 });
  var d = new Date(now + last.tz * 60000), h = d.getUTCHours();
  var grid = tpGrid_(cls);
  students.forEach(function (x) { delete x._tries; });
  return {
    made: tpDate_(Math.floor(d.getTime() / DAY)) + ', ' + (h % 12 || 12) + ':' + ('0' + d.getUTCMinutes()).slice(-2) + (h < 12 ? ' AM' : ' PM'),
    rules: RULES, students: students, waiting: waiting, unread: input.unread, grid: grid
  };
}

function tpStudent_(s, now) {
  var B = s.battles.sort(function (a, b) { return a.t - b.t; }), lastB = B[B.length - 1], firstB = B[0];
  var today = Math.floor((now + lastB.tz * 60000) / DAY);
  var i, j, k, e, r;
  var tot = { words: 0, first: 0, min: 0, heard: 0, slow: 0, mean: 0, fit: 0, vfit: 0, chk: 0, chkR: 0, az: 0, ch: 0, tap: 0, week: 0, sc: 0, scR: 0, ord: 0, ordR: 0 };
  var tries = {}, tryOrder = [], won = {}, wonDay = {}, lost = {}, worldLast = {}, mix = {}, missedNew = {}, fixed = {}, isNew = false;
  var pats = {}, patMiss = {}, rec = { real: 0, realF: 0, made: 0, madeF: 0 };
  var entry = function (lv, df) {
    var key = lv + '|' + df;
    if (!tries[key]) { tries[key] = { level: lv, diff: df, n: 0, won: false, lostIn: [], quits: 0, words: 0, first: 0, past: {}, towers: null, saved: false }; tryOrder.push(key); }
    return tries[key];
  };
  for (i = 0; i < B.length; i++) {
    e = B[i]; r = e.r;
    var words = tpN_(r.words), first = Math.min(words, tpN_(r.firstTry)), made = Math.min(words, tpN_(r.madeUp)), madeF = Math.min(made, first, tpN_(r.madeUpFirstTry));
    e.real = words - made; e.realF = Math.min(e.real, first - madeF); e.made = made; e.madeF = madeF; e.words = words; e.min = Math.min(180, tpN_(r.minutes)); e.world = Number(r.level.charAt(1));
    tot.words += words; tot.first += first; tot.min += e.min; tot.heard += tpN_(r.heard);
    if (e.day > today - 7) tot.week += words;
    var u = r.use || {}, c = r.checker || {}, sc = r.scout || {}, od = r.orders || {};
    tot.slow += tpN_(u.slowBlend); tot.mean += tpN_(u.meanings); tot.fit += tpN_(u.spanishFit); tot.vfit += tpN_(u.voiceFit); tot.chk += tpN_(u.soundChecks); tot.chkR += tpN_(u.soundChecksRight);
    tot.az += tpN_(c.azure); tot.ch += tpN_(c.chrome); tot.tap += tpN_(c.tap); tot.sc += tpN_(sc.hidden); tot.scR += tpN_(sc.hiddenRight); tot.ord += tpN_(od.n); tot.ordR += tpN_(od.first);
    // Battles left before the end come with the next finished one. They count until the level is won.
    var left = tpArr_(r.left);
    for (j = 0; j < left.length; j++) {
      if (!left[j] || !tpLevel_(left[j].level) || !tpHas_(DIFFS, String(left[j].diff))) continue;
      var q = entry(left[j].level, left[j].diff);
      if (!q.won) { q.quits += tpN_(left[j].n); q.saved = true; }
    }
    var saved = Boolean(r.towers || r.past || r.left || r.fixed || r.orders);
    if (saved) isNew = true;
    var T = entry(r.level, r.diff);
    if (!T.won) {
      T.n++; T.words += words; T.first += first;
      if (saved) { T.saved = true; if (tpArr_(r.towers).length) T.towers = r.towers; }
      if (r.win) T.won = true; else T.lostIn.push(tpN_(r.waves));
      var past = tpArr_(r.past);
      for (j = 0; j < past.length; j++) if (tpArr_(past[j]).length === 2 && tpHas_(NAMES.creatures, past[j][0])) T.past[tpText_(past[j][0])] = tpN_(T.past[tpText_(past[j][0])]) + tpN_(past[j][1]);
    }
    if (r.win && !won[r.level]) { won[r.level] = true; wonDay[r.level] = e.day; }
    if (!r.win && !won[r.level]) lost[r.level] = tpN_(lost[r.level]) + 1;
    worldLast[e.world] = e.day;
    var recent = e.day > lastB.day - RULES.recent;
    if (recent) {
      rec.real += e.real; rec.realF += e.realF; rec.made += e.made; rec.madeF += e.madeF;
      var P = r.patterns && typeof r.patterns === 'object' ? r.patterns : {};
      for (k in P) if (Array.isArray(P[k]) && tpHas_(NAMES.patterns, k)) { var pr = pats['$' + k] = pats['$' + k] || [0, 0]; pr[1] += tpN_(P[k][1]); pr[0] += Math.min(tpN_(P[k][0]), tpN_(P[k][1])); }
    }
    var fx = tpArr_(r.fixed);
    for (j = 0; j < fx.length; j++) if (tpGame_(fx[j])) fixed['$' + tpText_(fx[j])] = true;
    var M = tpArr_(r.missed);
    for (j = 0; j < M.length; j++) {
      var m = M[j]; if (!m || !tpGame_(m.w)) continue;
      var w = tpText_(m.w);
      if (isNew) { missedNew['$' + w] = true; delete fixed['$' + w]; }
      if (recent) {
        var pm = patMiss['$' + m.p] = patMiss['$' + m.p] || {}, it = pm['$' + w] = pm['$' + w] || { w: w, made: Boolean(m.made), n: 0, said: 0 };
        it.n++; if (m.how !== 'tap') it.said++;
      }
      var picks = tpArr_(m.picks);
      for (k = 0; k < picks.length; k++) if (tpGame_(picks[k])) { var mk = w + '|' + tpText_(picks[k]); mix[mk] = tpN_(mix[mk]) + 1; }
    }
  }

  // ----- patterns -----
  var pat = Object.keys(pats).filter(function (x) { return pats[x][1] >= RULES.patWords && x.length > 1; })
    .map(function (x) {
      var list = Object.keys(patMiss[x] || {}).map(function (y) { return patMiss[x][y]; }).sort(function (a, b) { return b.n - a.n || (a.w < b.w ? -1 : 1); });
      return { k: x.slice(1), name: tpPattern_(x.slice(1), 0), short: tpPattern_(x.slice(1), 1), right: pats[x][0], n: pats[x][1], pct: tpPct_(pats[x][0], pats[x][1]), miss: list };
    }).sort(function (a, b) { return a.right / a.n - b.right / b.n || b.n - a.n; });
  var weak = pat.filter(function (p) { return p.pct < RULES.solid; });
  var teach2 = tpAnd_(weak.slice(0, 2).map(function (p) { return p.short; }));
  var shown = pat.slice(0, Math.max(4, Math.min(6, weak.length)));

  // ----- where the student is -----
  var ids = NAMES.levels.map(function (x) { return x[0]; }), wonN = Object.keys(won).length, all = wonN === ids.length;
  var at = lastB.r.level;
  if (!all && won[at]) {
    var from = ids.indexOf(at);
    for (i = 1; i <= ids.length; i++) if (!won[ids[(from + i) % ids.length]]) { at = ids[(from + i) % ids.length]; break; }
  }

  // ----- flags, most urgent first -----
  var flags = [], rank = 9, add = function (n, text) { flags.push(text); rank = Math.min(rank, n); };
  var pReal = tpPct_(rec.realF, rec.real), pMade = tpPct_(rec.madeF, rec.made);
  var stuck = Object.keys(lost).filter(function (x) { return !won[x] && lost[x] >= RULES.lost; }).sort(function (a, b) { return lost[b] - lost[a]; })[0];
  if (stuck) add(1, 'Lost ' + (stuck === at ? tpLevel_(stuck).split(', ')[1] : tpLevel_(stuck)) + ' ' + tpWord_(lost[stuck]) + ' times');
  var guess = rec.real >= RULES.gapWords && rec.made >= RULES.gapWords && pReal - pMade >= RULES.gap && pMade < RULES.gapMade;
  if (guess) add(2, 'May be guessing: ' + pMade + '% on made-up words');
  var idle = today - lastB.day;
  if (idle >= RULES.idle && !all) add(3, 'No play for ' + idle + ' days'); else idle = 0;
  var list = tryOrder.map(function (x) { return tries[x]; });
  var worlds = tpWorldsOver_(list, worldLast, today);
  if (worlds.length) add(4, 'Over the goal in World' + (worlds.length > 1 ? 's ' : ' ') + tpAnd_(worlds));
  var fast = Object.keys(wonDay).filter(function (x) { return wonDay[x] > today - 7; }).length;
  if (fast >= RULES.fast) add(5, (fast === ids.length ? 'All ' + fast : fast) + ' levels in 7 days'); else fast = 0;

  // ----- the headline and the tips -----
  var pAll = tpPct_(tot.first, tot.words) || 0, wText = 'World' + (worlds.length > 1 ? 's ' : ' ') + tpAnd_(worlds), head, tips = [];
  var stuckRead = stuck ? list.filter(function (x) { return x.level === stuck; }).reduce(function (a, x) { return [a[0] + x.first, a[1] + x.words]; }, [0, 0]) : [0, 0];
  var stuckPct = tpPct_(stuckRead[0], stuckRead[1]);
  if (stuck && (stuckPct >= 85 || !weak.length)) head = 'Stuck on ' + tpLevel_(stuck) + '. Look at the battle plan.';
  else if (stuck) head = 'Go back to ' + teach2 + '.';
  else if (guess) head = 'May be guessing new words. Work on sounding out.';
  else if (idle) head = (pAll >= 75 ? 'Doing well, then stopped.' : 'Stopped playing.') + ' Get back in.';
  else if (worlds.length) head = (fast ? 'Moving fast, but ' : '') + wText + ' took more tries than the goal.';
  else if (all) head = 'All 41 levels won. ' + (weak.length ? 'Check ' + teach2 + ', then move on.' : 'No pattern needs a lesson.');
  else if (fast) head = 'Moving fast. ' + (weak.length ? 'Check ' + teach2 + '.' : 'Ready for harder words.');
  else if (weak.length) head = (pAll >= 75 ? 'On track. ' : '') + 'Work on ' + teach2 + '.';
  else head = pat.length ? 'On track. Ready for harder words.' : 'Just started. Check back after a few more battles.';

  if (stuck && stuckPct >= 85) tips.push(['Look at the battle plan.', 'Reading on this level is strong, ' + stuckPct + '% right the first time. Watch one battle with the student, or let them win it on an easier difficulty first.']);
  else if (stuck && weak.length) tips.push(['Try this first.', 'Two short lessons on ' + teach2 + ', then ' + tpLevel_(stuck) + ' again.']);
  if (guess) tips.push(['Look at the gap.', 'Real words are at ' + pReal + '% and made-up words at ' + pMade + '%. That usually means the student remembers whole words and guesses new ones. Use made-up words for practice.']);
  for (i = 0; i < weak.length && i < 3; i++) {
    var misses = weak[i].miss.reduce(function (a, x) { return a + x.n; }, 0), top = weak[i].miss[0];
    if (top && top.n >= 3 && top.n * 2 > misses) {
      tips.push(['Listen before you reteach ' + weak[i].short + '.', tpCap_(tpWord_(top.n)) + ' of the ' + tpWord_(misses) + ' misses are one ' + (top.made ? 'made-up ' : '') + 'word, ' + top.w + '. Have the student read it to you.' + (top.said * 2 > top.n ? ' If it sounds right, the mic was refusing it.' : '')]);
      break;
    }
  }
  if (idle) tips.push(['Ask about the gap.', lastB.r.win ? 'The last battle was a win, so nothing in the game shows why the student stopped.' : 'The last battle was a loss in wave ' + tpN_(lastB.r.waves) + ' of ' + tpLevel_(lastB.r.level) + '.']);
  if (fast && tips.length < 2) tips.push([tpCap_(tpWord_(fast)) + ' levels in a week is fast.', 'Check that the student is reading each word, and ask them to read a few of the missed words to you.']);
  if (!tips.length) tips.push(weak.length ? ['Teach this next.', 'One short lesson on ' + weak[0].short + '. The missed words beside it make a ready practice list.'] : pat.length ? ['No reteaching needed.', 'Every pattern with at least ' + RULES.patWords + ' words is at ' + RULES.solid + '% or better.'] : ['Too early to say.', 'No pattern has ' + RULES.patWords + ' words yet.']);

  // ----- growth and habits -----
  var g = tpBuckets_(B, today);

  // ----- scans -----
  var scan = tpScan_(s.scans);

  // ----- words fixed since -----
  var missN = Object.keys(missedNew).length, fixList = Object.keys(fixed).map(function (x) { return x.slice(1); });
  var fix = !isNew ? { text: 'Not saved yet. It fills in with the next battles.' } : !missN && !fixList.length ? { text: 'No missed words yet.' }
    : { missed: Math.max(missN, fixList.length), now: fixList.length, such: fixList.slice(-3).join(', ') };

  // ----- reading aloud -----
  var seals = {}, sealOrder = [];
  for (i = 0; i < B.length; i++) {
    var se = B[i].r.seal; if (!se || typeof se !== 'object') continue;
    var id = '$' + tpText_(se.passage);
    if (!seals[id]) sealOrder.push(id);
    if (!seals[id] || (seals[id].tap && se.mode === 'aloud')) {
      seals[id] = { name: /^w\d-seal/.test(String(se.passage)) ? 'World ' + String(se.passage).charAt(1) + ' Seal' : tpLevel_(B[i].r.level), tap: se.mode !== 'aloud', right: tpN_(se.right), total: tpN_(se.total), wcpm: tpN_(se.wcpm) };
    }
  }
  var aloud = sealOrder.map(function (x) { var y = seals[x]; return y.tap ? [y.name, 'read silently', ''] : [y.name, y.right + ' of ' + y.total, y.wcpm || '']; }).slice(-12);

  // ----- supports -----
  var mic = tot.az + tot.ch, times = function (n) { return n ? tpS_(n, 'time') : 'Not used'; };
  var span = [];
  if (tot.mean) span.push('Word meanings, ' + tpS_(tot.mean, 'time'));
  if (tot.fit) span.push('Spanish voice fit, ' + tpS_(tot.fit, 'word'));
  var sup = [['Heard the word first', times(tot.heard)], ['Slow Blend', times(tot.slow)]];
  if (tot.chk) sup.push(['Sound checks right', tpNum_(tot.chkR) + ' of ' + tpNum_(tot.chk)]);
  sup.push(['Spanish help', span.length ? span.join('; ') : 'Not used']);
  if (tot.vfit) sup.push(['Voice fit used', tpS_(tot.vfit, 'word')]);
  sup.push(['Mic or tap', mic >= tot.tap ? 'Mic: ' + tpNum_(mic) + ' of ' + tpNum_(mic + tot.tap) : 'Mostly tap: ' + tpNum_(tot.tap) + ' of ' + tpNum_(mic + tot.tap)]);
  if (tot.ch) sup.push(["Scored by Chrome's looser checker", tpS_(tot.ch, 'word')]);
  var on = tpArr_(lastB.r.supports).map(tpText_).filter(function (x) { return x; });
  if (on.length) sup.push(['On in the last battle', on.join(', ')]);

  var reached = function (lv) { for (var z in tries) if (ids.indexOf(tries[z].level) >= ids.indexOf(lv)) return true; return false; };
  var und = tot.sc ? tot.scR + ' of ' + tot.sc + ' scout report questions right on the first pick, with the report hidden.' + (tot.sc >= 9 && tot.scR / tot.sc < 0.45 ? ' One in three is what guessing gives.' : '')
    : reached('w6-l2') ? 'No scout report questions answered with the report hidden yet.' : 'Scout report questions start to count in World 6, Level 2.';
  var orders = tot.ord ? 'Battle Orders: ' + tot.ordR + ' of ' + tot.ord + ' right on the first pick.' : !reached('w3-l5') ? 'Battle Orders start in World 3, Level 5.' : isNew ? 'No Battle Orders answered yet.' : 'Battle Orders are not saved yet.';

  // ----- the note -----
  var lastDay = lastB.day, note = (firstB.day === lastDay ? 'In one day, ' + tpDate_(lastDay, true) + ', ' : 'From ' + tpDate_(firstB.day, new Date(firstB.day * DAY).getUTCFullYear() !== new Date(lastDay * DAY).getUTCFullYear()) + ' to ' + tpDate_(lastDay, true) + ', ') +
    'the student practiced ' + tpS_(tot.words, 'word') + ' in ' + tpS_(B.length, 'round') + ' of a decoding game and read ' + pAll + '% right on the first try.';
  var ends = function (a) { var f = a.map(function (v, z) { return [v, z]; }).filter(function (x) { return x[0] !== null; }); return f.length > 1 ? [f[0], f[f.length - 1]] : null; };
  var ga = ends(g.a), gb = ends(g.b), when = function (z) { return g.by === 'world by world' ? g.x[z].replace('W', 'World ') : g.x[z].replace('Week', 'week'); };
  if (ga) note += ' First-try accuracy on real words was ' + ga[0][0] + '% in ' + when(ga[0][1]) + ' and ' + ga[1][0] + '% in ' + when(ga[1][1]) + (gb && gb[0][1] === ga[0][1] && gb[1][1] === ga[1][1] ? ' (made-up words ' + gb[0][0] + '% and ' + gb[1][0] + '%)' : '') + '.';
  if (scan.note) note += ' ' + scan.note;
  note += weak.length ? ' Teach next: ' + teach2 + '.' : '';
  note += " These are the game's own numbers and are not a benchmark score.";

  // ----- tries on each level -----
  var diffsUsed = DIFF_ORDER.filter(function (x) { return list.some(function (y) { return y.diff === x; }); });
  list.sort(function (a, b) { return ids.indexOf(a.level) - ids.indexOf(b.level) || DIFF_ORDER.indexOf(a.diff) - DIFF_ORDER.indexOf(b.diff); });
  var goalText = function (x) { return DIFFS[x].goal[0] + (x === 'easy' || x === 'normal' ? ' or ' : ' to ') + DIFFS[x].goal[1]; };
  var tryRows = list.map(function (x) {
    var up = tpTop_(x.past, 1)[0], tw = tpArr_(x.towers).filter(function (y) { return tpArr_(y).length === 2 && tpHas_(NAMES.towers, y[0]); });
    return {
      name: tpLevel_(x.level, true) + (diffsUsed.length > 1 ? ', ' + DIFFS[x.diff].label : ''), n: x.n, quits: x.quits, won: x.won, over: x.n > DIFFS[x.diff].goal[1], lostIn: x.lostIn.join(', '), pct: tpPct_(x.first, x.words),
      past: up ? (tpHas_(NAMES.creatures, up[0]) ? NAMES.creatures[up[0]] : up[0]) + ' (' + up[1] + ')' : x.saved ? 'Nothing' : null,
      towers: tw.length ? tw.slice(0, 4).map(function (y) { return (tpHas_(NAMES.towers, y[0]) ? NAMES.towers[y[0]] : tpText_(y[0])) + ' ' + tpN_(y[1]); }).join(', ') + (tw.length > 4 ? ' and ' + (tw.length - 4) + ' more' : '') : x.saved ? 'None' : null
    };
  });

  return {
    id: s.code, test: s.test ? 1 : 0, rank: rank, flags: flags, level: all ? 'All 41 levels won' : tpLevel_(at), done: all, week: tot.week, first: pAll,
    teach: guess ? 'Made-up words' + (weak.length ? ', ' + weak[0].short : '') : weak.length ? (/^[a-z]{4}/.test(teach2) ? tpCap_(teach2) : teach2) : pat.length ? 'Nothing below ' + RULES.solid + '%' : 'Too few words yet', head: head,
    kpi: [[wonN + ' of ' + ids.length, 'levels won'], [tpNum_(tot.words), 'words counted in ' + tpS_(B.length, 'battle')], [pAll + '%', 'right the first time'],
      [tot.min < 60 ? Math.round(tot.min) + ' min' : (tot.min / 60).toFixed(1) + ' hours', 'of play since ' + tpDate_(firstB.day)]],
    pat: shown.map(function (p) { return { name: p.name, right: p.right, n: p.n, pct: p.pct, miss: p.miss.slice(0, 4).map(function (x) { return [x.w, x.made ? 1 : 0, x.n]; }) }; }),
    tips: tips.slice(0, 2), mix: tpTop_(mix, 5).map(function (x) { return x[0].split('|').concat(x[1]); }), fix: fix, tries: tryRows, goal: 'The goal is ' + tpAnd_(diffsUsed.map(function (x) { return goalText(x) + ' tries on ' + DIFFS[x].label; })) + '.',
    grow: g, scan: scan, sup: sup, aloud: aloud, und: und, orders: orders, note: note, _tries: list
  };
}

/** Worlds where more than half of the levels played took more tries than the goal (at least 3 played, one of them lately). */
function tpWorldsOver_(list, worldLast, today) {
  var out = [], w;
  for (w = 1; w <= 8; w++) {
    if (!tpHas_(worldLast, w) || worldLast[w] <= today - RULES.worldDays) continue;
    var lv = {};
    list.forEach(function (x) {
      if (Number(x.level.charAt(1)) !== w || !x.n) return;
      // A level played on two difficulties counts once: over only if no difficulty stayed on its goal.
      var over = x.n > DIFFS[x.diff].goal[1], on = x.won && !over;
      var y = lv[x.level] = lv[x.level] || { over: false, on: false };
      y.over = y.over || over; y.on = y.on || on;
    });
    var ks = Object.keys(lv), bad = ks.filter(function (k) { return lv[k].over && !lv[k].on; }).length;
    if (ks.length >= RULES.worldLevels && bad * 2 > ks.length) out.push(w);
  }
  return out;
}

/** The chart and the habits table: day by day for a short run of play, then week by week, then month by month. */
function tpBuckets_(B, today) {
  var d0 = B[0].day, span = B[B.length - 1].day - d0, i, keys = [], names = {}, days = {}, H = {}, G = {};
  var cell = function () { return { real: 0, realF: 0, made: 0, madeF: 0, words: 0, min: 0, days: {} }; };
  var worldsN = {}; B.forEach(function (e) { worldsN[e.world] = 1; });
  var until = Math.min(today, B[B.length - 1].day + 14); // weeks without play show, up to two of them after the last battle
  var mode = span <= 10 ? 'day' : Math.floor((until - d0) / 7) < 12 ? 'week' : 'month';
  var byWorld = mode === 'day' && Object.keys(worldsN).length > 1;
  var key = function (day) { if (mode === 'day') return day; if (mode === 'week') return Math.floor((day - d0) / 7); var d = new Date(day * DAY); return d.getUTCFullYear() * 12 + d.getUTCMonth(); };
  if (mode === 'day') B.forEach(function (e) { if (keys.indexOf(e.day) < 0) keys.push(e.day); }); else for (i = key(d0); i <= key(Math.max(until, B[B.length - 1].day)); i++) keys.push(i);
  if (mode === 'month') keys = keys.slice(-12);
  keys.forEach(function (k) { H[k] = cell(); names[k] = mode === 'day' ? tpDate_(k) : mode === 'week' ? 'Week ' + (k + 1) : MONTHS[k % 12]; });
  if (byWorld) for (i = 1; i <= 8; i++) if (worldsN[i]) G[i] = cell();
  B.forEach(function (e) {
    var to = [H[key(e.day)]]; if (byWorld) to.push(G[e.world]);
    to.forEach(function (c) { if (!c) return; c.real += e.real; c.realF += e.realF; c.made += e.made; c.madeF += e.madeF; c.words += e.words; c.min += e.min; c.days[e.day] = 1; });
  });
  var src = byWorld ? G : H, gk = byWorld ? Object.keys(G) : keys;
  var pc = function (a, b) { return b >= RULES.bucketWords ? tpPct_(a, b) : null; };
  return {
    by: byWorld ? 'world by world' : mode === 'day' ? 'day by day' : mode === 'week' ? 'week by week' : 'month by month',
    x: gk.map(function (k) { return byWorld ? 'W' + k : names[k]; }), played: gk.map(function (k) { return src[k].words > 0; }),
    a: gk.map(function (k) { return pc(src[k].realF, src[k].real); }), b: gk.map(function (k) { return pc(src[k].madeF, src[k].made); }),
    showDays: mode !== 'day', hab: keys.map(function (k) { return [names[k], Object.keys(H[k].days).length, Math.round(H[k].min), H[k].words]; })
  };
}

/** The first scan and the end scan (or, for a student who will not reach World 8, the last scan the teacher ran). */
function tpScan_(scans) {
  var list = scans.sort(function (a, b) { return a.t - b.t; }), i, first = list[0] || null, end = null;
  for (i = 1; i < list.length; i++) if (list[i].r.reason === 'end') end = list[i];
  if (!end) for (i = 1; i < list.length; i++) if (list[i].r.reason === 'teacher') end = list[i];
  if (!first) return { rows: [], skills: [], days: null, note: '' };
  var read = function (e) {
    if (!e) return null;
    var r = e.r, o = { w: [0, 0], s: [0, 0], q: [0, 0], g: {}, tap: false, stop: Boolean(r.stoppedAfter) }, ps = tpArr_(r.passages);
    tpArr_(r.groups).forEach(function (x) { if (!x) return; var a = tpArr_(x.real), b = tpArr_(x.made), y = [tpN_(a[0]) + tpN_(b[0]), tpN_(a[1]) + tpN_(b[1])]; o.g['$' + x.g] = y; o.w[0] += y[0]; o.w[1] += y[1]; });
    ps.forEach(function (p) { if (!p) return; if (p.mode === 'aloud') { o.s[0] += tpN_(p.right); o.s[1] += tpN_(p.total); } else o.tap = true; tpArr_(p.questions).forEach(function (q) { o.q[1]++; if (q && q.right) o.q[0]++; }); });
    o.wpm = r.wcpmMiddle === null || r.wcpmMiddle === undefined ? null : tpN_(r.wcpmMiddle); o.short = ps.length < 3;
    return o;
  };
  var a = read(first), b = read(end), of = function (v) { return v[0] + ' of ' + v[1]; };
  var row = function (name, f) { return [name, f(a), b ? f(b) : null]; };
  var rows = [
    row('Words read right', function (o) { return of(o.w) + (o.stop ? ', stopped early' : ''); }),
    row('Story words read right', function (o) { return o.s[1] ? of(o.s) + (o.short ? ', stopped early' : '') : 'read silently'; }),
    row('Words a minute' + (a.short ? '' : ', middle story'), function (o) { return o.wpm === null ? 'read silently' : String(Math.round(o.wpm)); }),
    row('Story questions right', function (o) { return of(o.q); })
  ];
  var skills = SCAN_SKILLS.map(function (k) { var x = a.g['$' + k[0]], y = b ? b.g['$' + k[0]] : null; return [k[1], x ? of(x) : null, b ? (y ? of(y) : 'not reached') : null]; });
  var days = end ? end.day - first.day : null, note = '';
  if (b) note = "On the game's own scan, words read right went from " + of(a.w) + ' to ' + of(b.w) + (a.wpm && b.wpm ? ', and the middle story went from ' + Math.round(a.wpm) + ' to ' + Math.round(b.wpm) + ' words a minute' : '') + '.' + (days <= 21 ? ' The two scans are ' + tpS_(days, 'day') + ' apart and use the same test, so part of any gain is knowing the test.' : '');
  return { rows: rows, skills: skills, days: days, on: [tpDate_(first.day), end ? tpDate_(end.day) : ''], note: note };
}

/** Which levels are too hard: tries for the first win, one difficulty at a time. Only the class, never the playtest code. */
function tpGrid_(cls) {
  var out = [], best = 0, pick = 0;
  DIFF_ORDER.forEach(function (d) {
    var goal = DIFFS[d].goal, rows = [], total = 0;
    NAMES.levels.forEach(function (lv) {
      var sum = 0, n = 0, over = 0, pct = [], cells = cls.map(function (s) {
        var x = s._tries.filter(function (y) { return y.level === lv[0] && y.diff === d; })[0];
        if (!x) return null;
        if (x.n) { n++; sum += x.n; if (x.n > goal[1]) over++; if (x.words) pct.push(100 * x.first / x.words); }
        return [x.n, x.won ? 1 : 0, x.quits, x.n > goal[1] ? 1 : 0];
      });
      if (!cells.some(function (c) { return c; })) return;
      total += n;
      rows.push({ name: tpLevel_(lv[0]), full: tpLevel_(lv[0], true), cells: cells, avg: n ? (sum / n).toFixed(1) : '', first: pct.length ? Math.round(pct.reduce(function (a, b) { return a + b; }, 0) / pct.length) : null, over: over, tried: n });
    });
    if (rows.length) { if (total > best) { best = total; pick = out.length; } out.push({ label: DIFFS[d].label, goal: goal[0] + (goal[1] - goal[0] > 1 ? ' to ' : ' or ') + goal[1], rows: rows }); }
  });
  return { diffs: out, pick: pick, codes: cls.map(function (s) { return s.id; }) };
}

// The game's own names, made by names.mts.
var NAMES = {"levels":[["w1-l1","Thornwood Edge"],["w1-l2","Bramble Crossing"],["w1-l3","Hollow Bridge"],["w1-l4","Sunless Ruins"],["w1-l5","Thornking's Heart"],["w2-l1","Ashgate Outpost"],["w2-l2","Smelter Causeway"],["w2-l3","Ironrift Crossing"],["w2-l4","Crucible Bastion"],["w2-l5","The Furnace Core"],["w3-l1","Dawnbreak Terrace"],["w3-l2","Stonewatch Pass"],["w3-l3","Skyreach Bridge"],["w3-l4","Mistveil Gorge"],["w3-l5","The Silver Crown"],["w3-l6","Stormspire Keep"],["w4-l1","Saltglass Shore"],["w4-l2","The Mirror Shoals"],["w4-l3","Siren Reef"],["w4-l4","Barnacle Wreck"],["w4-l5","The Leviathan Deep"],["w5-l1","Cinder Gate"],["w5-l2","Lava Steps"],["w5-l3","Obsidian Hall"],["w5-l4","Charger Ridge"],["w5-l5","Titan Forge"],["w6-l1","Skyport Docks"],["w6-l2","Hangar Nine"],["w6-l3","Cloud Deck"],["w6-l4","Storm Gantry"],["w6-l5","Overlord Spire"],["w7-l1","Vault Gate"],["w7-l2","Rune Hall"],["w7-l3","Gilded Crypt"],["w7-l4","Shifting Sands"],["w7-l5","Keeper Throne"],["w8-l1","Rift Edge"],["w8-l2","Null Field"],["w8-l3","Hydra Pools"],["w8-l4","Blackout Hollow"],["w8-l5","Heart of the Rift"]],"patterns":{"a":["short a","short a"],"e":["short e","short e"],"i":["short i","short i"],"o":["short o","short o"],"u":["short u","short u"],"sh":["sh as in ship","sh"],"ch":["ch as in chip","ch"],"th":["th as in thin","th"],"wh":["wh as in whip","wh"],"ck":["ck as in lock","ck"],"bl":["bl as in black","bl"],"cl":["cl as in clap","cl"],"fr":["fr as in frog","fr"],"gr":["gr as in grab","gr"],"sp":["sp as in spin","sp"],"st":["st as in stop","st"],"nd":["nd as in hand","nd"],"mp":["mp as in camp","mp"],"a_e":["a_e as in cake","a_e"],"i_e":["i_e as in bike","i_e"],"o_e":["o_e as in home","o_e"],"u_e":["u_e as in cube","u_e"],"u_e_oo":["u_e as in rule","u_e as in rule"],"e_e":["e_e as in these","e_e"],"ng":["ng as in sing","ng"],"nk":["nk as in think","nk"],"tch":["tch as in match","tch"],"floss":["ff, ll, ss as in hill","ff/ll/ss"],"ff":["ff as in cliff","ff"],"ll":["ll as in hill","ll"],"ss":["ss as in moss","ss"],"lp":["lp as in help","lp"],"ft":["ft as in gift","ft"],"xt":["xt as in next","xt"],"sk_end":["-sk as in desk","ending -sk"],"st_end":["-st as in mist","ending -st"],"soft_c":["soft c as in ice","soft c"],"soft_g":["soft g and dge as in page","soft g"],"blend3":["three-letter blends as in strike","three-letter blends"],"long_closed":["long i and o as in kind","long i and o"],"ee":["ee as in tree","ee"],"ea":["ea as in sea","ea"],"ai":["ai as in rain","ai"],"ay":["ay as in day","ay"],"igh":["igh as in night","igh"],"oa":["oa as in boat","oa"],"ow":["ow as in snow","ow"],"ou":["ou as in out","ou"],"oi":["oi as in coin","oi"],"oy":["oy as in boy","oy"],"aw":["aw as in saw","aw"],"au":["au as in haul","au"],"kn_wr":["silent k and w as in knot","silent k and w"],"oo":["oo as in moon","oo"],"ew":["ew as in new","ew"],"ue":["ue as in true","ue"],"ea_short":["ea as in head","ea as in head"],"ar":["ar as in car","ar"],"or":["or as in corn","or"],"er":["er as in her","er"],"ir":["ir as in bird","ir"],"ur":["ur as in turn","ur"],"ore":["ore as in more","ore"],"oar":["oar as in roar","oar"],"w_rule":["the w rule as in war","the w rule"],"air":["air as in chair","air"],"are":["are as in care","are"],"ear":["ear as in near","ear"],"eer":["eer as in deer","eer"],"compound":["compound words as in sunset","compound words"],"vccv":["two consonants in the middle as in basket","two consonants in the middle"],"open":["open syllables as in robot","open syllables"],"flex":["flex the split as in cabin","flex the split"],"y_i":["y as in fly","y as in fly"],"y_e":["y as in happy","y as in happy"],"cle":["consonant-le as in candle","consonant-le"],"vcccv":["three consonants in the middle as in hundred","three consonants in the middle"],"multi3":["long words as in fantastic","long words"],"v_v":["two vowels that split as in lion","two vowels that split"],"s_es":["-s and -es endings as in boxes","-s and -es endings"],"ed":["-ed ending as in jumped","-ed ending"],"ing":["-ing ending as in jumping","-ing ending"],"dbl":["double the last letter as in stopped","double the last letter"],"drop_e":["drop the silent e as in hoping","drop the silent e"],"tele_auto":["tele- and auto- as in telescope","tele- and auto-"],"photo_micro":["photo- and micro- as in photograph","photo- and micro-"],"bio_geo":["bio- and geo- as in biomass","bio- and geo-"],"graph_meter":["graph and -meter as in centimeter","graph and -meter"],"ology":["-ology as in ecology","-ology"],"ph_f":["ph says f as in photo","ph says f"],"strong_beat":["the strong beat moves as in photography","the strong beat moves"],"ch_k":["ch can say k as in technology","ch can say k"],"con_com":["con- and com- as in connect","con- and com-"],"in_im":["in- and im- as in inhale","in- and im-"],"im_not":["in- and im- for not as in inactive","in- and im- for not"],"n_to_m":["n turns to m as in combine","n turns to m"],"ex_sub":["ex- and sub- as in export","ex- and sub-"],"inter_trans":["inter- and trans- as in transport","inter- and trans-"],"tion_sion":["-tion and -sion as in action","-tion and -sion"],"ture":["-ture ending as in picture","-ture ending"],"able":["-able and -ible as in readable","-able and -ible"],"roots":["roots as in report","roots"],"port_struct":["roots port and struct as in report","roots port and struct"],"ject_rupt":["roots ject and rupt as in reject","roots ject and rupt"],"spect_dict":["roots spect and dict as in inspect","roots spect and dict"],"tract_form":["roots tract and form as in subtract","roots tract and form"],"prefix":["what a prefix is as in prefix","what a prefix is"],"un":["un- prefix as in unlock","un- prefix"],"re":["re- prefix as in restart","re- prefix"],"pre":["pre- prefix as in prepaid","pre- prefix"],"dis_mis":["dis- and mis- prefixes as in disagree","dis- and mis- prefixes"],"er_est":["-er and -est endings as in faster","-er and -est endings"],"ly":["-ly as in quickly","-ly"],"ful_less":["-ful and -less endings as in careful","-ful and -less endings"],"ness_ment":["-ness and -ment endings as in darkness","-ness and -ment endings"],"dbl_er":["double the last letter as in bigger","double the last letter"],"drop_e_er":["drop the silent e as in safer","drop the silent e"],"y_to_i":["change y to i as in happier","change y to i"],"br":["br as in brave","br"],"cr":["cr as in crab","cr"],"dr":["dr as in drip","dr"],"tr":["tr as in trip","tr"],"pr":["pr as in print","pr"],"gl":["gl as in glad","gl"],"pl":["pl as in plan","pl"],"sl":["sl as in slip","sl"],"sm":["sm as in smell","sm"],"sn":["sn as in snap","sn"],"sw":["sw as in swim","sw"],"sk":["sk as in skip","sk"],"sc":["sc as in scan","sc"],"fl":["fl as in flag","fl"],"tw":["tw as in twin","tw"]},"towers":{"archer":"Archer","spike":"Spikes","golem":"Golem","frost":"Frost","ember":"Ember","tesla":"Tesla","rail":"Rail","gravity":"Gravity","acid":"Acid","foam":"Crystal","lens":"Sentinel","flak":"Flak","flame":"Flame","harpoon":"Harpoon","laser":"Laser","mortar":"Mortar","fog":"Fog","net":"Net","cryo":"Cryo","rocket":"Rocket","prism":"Prism","shocktrap":"Shock","plasma":"Plasma","drone":"Drone","sonic":"Sonic","radar":"Radar","missile":"Missile","orbital":"Orbital","chrono":"Chrono","arclance":"Arc","gammaray":"Gamma","ion":"Ion","phasesniper":"Sniper","photon":"Photon","photonspire":"Spire","starfall":"Starfall","nova":"Nova","fortress":"Fortress"},"creatures":{"wisp":"Rift Wisp","bat":"Rift Bat","thornback":"Thornback","bramble":"Bramble Stalker","splitter":"Rift Splitter","brute":"Ironbark Brute","thornking":"The Thornking","cinderimp":"Cinder Imp","shieldbearer":"Shieldbearer","shrieker":"Rift Shrieker","weaver":"Forge Weaver","ironwarden":"The Iron Warden","galewraith":"Gale Wraith","cragtroll":"Crag Troll","shellback":"Granite Shellback","rimehound":"Rime Hound","wyvern":"Spire Wyvern","miststalker":"Mist Stalker","avalancheram":"Avalanche Ram","stormhawk":"Storm Hawk","icegargoyle":"Ice Gargoyle","frostwitch":"Frost Witch","frostwyrm":"The Frostfang Wyrm","reefcrab":"Reef Crab","gullswarm":"Gull Swarm","mirrorcrab":"Mirror Crab","deeplurker":"Deep Lurker","siren":"Siren","tiderunner":"Tide Runner","barnaclebrute":"Barnacle Brute","jellydrifter":"Jelly Drifter","eelstrike":"Eel Strike","piratewraith":"Pirate Wraith","leviathan":"The Leviathan","magmaslug":"Magma Slug","ashimp":"Ash Imp","lavadrake":"Lava Drake","cinderswarm":"Spark Mite","obsidianknight":"Obsidian Knight","smokephantom":"Smoke Shade","rockcharger":"Rock Charger","emberhound":"Ember Hound","fireelemental":"Fire Elemental","ashtitan":"The Ashfall Titan","skyglider":"Sky Glider","hoverbot":"Hover Bot","jettrooper":"Jet Trooper","riotmech":"Riot Mech","cloudray":"Cloud Ray","stormmech":"Storm Mech","airship":"Airship","gundrone":"Hornet Drone","gunship":"Escort Gunship","overlord":"The Skyport Overlord","vaultguardian":"Vault Guardian","tombswarm":"Tomb Swarm","runegolem":"Rune Golem","glyphwisp":"Glyph Wisp","gildedbeetle":"Gilded Beetle","crystalspider":"Crystal Spider","sandwraith":"Sand Wraith","shadowtwin":"Shadow Twin","vaultdrake":"Vault Drake","vaultkeeper":"The Vault Keeper","riftwraith":"Rift Wraith","voidhulk":"Void Hulk","nullswarm":"Null Swarm","mirrorknight":"Mirror Knight","rifthydra":"Rift Hydra","shadelord":"Shade Lord","gloommoth":"Gloom Moth","prismdrake":"Prism Drake","riftchampion":"Rift Champion","heartrift":"The Heart of the Rift"}};

// The page itself, made from src/page.html.
var PAGE_HTML = [
  "<!DOCTYPE html>",
  "<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
  "<title>Rift Runners teacher page</title>",
  "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap\">",
  "<style>",
  ":root{color-scheme:light dark;--bg:light-dark(#fff,#0e1116);--ink:light-dark(#14171c,#eef1f5);--mute:light-dark(#59616d,#a5aebb);--line:light-dark(#d9dee5,#2b323c);--soft:light-dark(#f2f5f9,#181d25);--a:light-dark(#257de0,#338ced);--b:light-dark(#f47230,#e76624);--track:light-dark(#dfe9f6,#1f2c3d);--head:light-dark(#0b3a78,#0d2c57);--warn:light-dark(#fff0d6,#3a2a0c);--link:light-dark(#1a66bd,#6fb0f7)}",
  "*{box-sizing:border-box;min-width:0}",
  "body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Figtree,system-ui,sans-serif;overflow-x:clip}",
  "header,main,footer{padding-inline:max(16px,calc((100vw - 1120px)/2))}",
  "header{background:var(--head);color:#fff;padding-block:20px 24px}",
  "header p{margin:0;color:#cfe0f7}h1{font-size:clamp(28px,4.6vw,42px);line-height:1.08;margin:14px 0 8px;font-weight:800;max-width:24ch;text-wrap:balance}",
  "button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--b);outline-offset:2px}",
  ".top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 20px;font-size:15px}",
  "main{padding-block:26px 40px}section{padding-block:26px;border-top:1px solid var(--line)}section:first-child{border:0;padding-top:0}",
  "h2{font-size:23px;line-height:1.2;margin:0 0 4px;font-weight:800}h3{font-size:18px;margin:24px 0 2px}.sub{color:var(--mute);margin:0 0 16px;max-width:68ch}",
  ".kpi{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px 26px}.kpi b{display:block;font-size:34px;line-height:1.1;font-weight:800}.kpi span{color:var(--mute);font-size:15px}",
  ".two{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:36px}",
  "table{border-collapse:collapse;width:100%}th{text-align:start;font-weight:600;color:var(--mute);font-size:14px}th,td{padding:9px 12px 9px 0;border-bottom:1px solid var(--line);vertical-align:top}td.n,th.n{text-align:end;font-variant-numeric:tabular-nums}td.n+td:not(.n),th.n+th:not(.n){padding-inline-start:26px}td b{font-weight:800}",
  ".mute{color:var(--mute)}",
  ".row{display:grid;grid-template-columns:190px minmax(0,1fr) 118px;gap:4px 14px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line)}.row small{grid-column:2/4;color:var(--mute);font-size:14px}.row em{font-style:normal;font-variant-numeric:tabular-nums;text-align:end}.row.line{grid-template-columns:110px minmax(0,1fr)}",
  ".bar{height:12px;border-radius:0 4px 4px 0;background:var(--track);overflow:hidden}.bar i{display:block;height:100%;background:var(--a);border-radius:0 4px 4px 0}",
  ".tip{background:var(--warn);border-radius:8px;padding:12px 14px;margin:0 0 12px}",
  "svg{display:block;width:100%;height:270px;overflow:visible}svg text{fill:var(--mute);font:14px Figtree,system-ui,sans-serif}svg .v{fill:var(--ink);font-weight:600}",
  ".key{display:flex;gap:20px;margin:0 0 6px;font-size:15px}.key i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-inline-end:7px}",
  ".plot{position:relative}.hover{position:absolute;top:0;pointer-events:none;background:var(--ink);color:var(--bg);border-radius:6px;padding:6px 10px;font-size:14px;line-height:1.35;white-space:nowrap}",
  "#note{width:100%;min-height:170px;font:16px/1.5 Figtree,system-ui,sans-serif;padding:14px;border:1px solid var(--line);border-radius:8px;background:var(--soft);color:var(--ink);resize:vertical}",
  ".go{font:600 16px Figtree,system-ui,sans-serif;min-height:46px;padding:0 22px;border:0;border-radius:8px;background:var(--head);color:#fff;cursor:pointer;margin-top:10px}",
  ".flag{display:inline-block;background:var(--warn);border-radius:6px;padding:2px 9px;font-size:14px;font-weight:600;margin:2px 0}.link{background:none;border:0;color:var(--link);font:600 16px Figtree,system-ui,sans-serif;padding:0;min-height:44px;text-decoration:underline;cursor:pointer}",
  "footer{padding-block:18px 36px;color:var(--mute);font-size:15px;border-top:1px solid var(--line)}",
  "[hidden]{display:none!important}",
  ".pick{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:18px}.pick button,.pick select{font:600 16px Figtree,system-ui,sans-serif;min-height:46px;border-radius:8px;border:1px solid #6f97cf;background:transparent;color:#fff;padding:0 16px;cursor:pointer}.pick select option{color:#14171c;background:#fff}.pick button:hover{background:#ffffff1f}",
  ".diff{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.diff button{font:600 16px Figtree,system-ui,sans-serif;min-height:44px;padding:0 18px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);cursor:pointer}.diff button[aria-pressed=true]{background:var(--head);color:#fff;border-color:var(--head)}",
  ".hot{background:var(--warn);font-weight:800}.scroll{overflow-x:auto}#lev td,#lev th{padding-inline:10px;white-space:nowrap}#lev th:first-child,#lev .name{padding-inline-start:0;position:sticky;left:0;background:var(--bg)}",
  ".mx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) 40px;gap:10px;padding:7px 0;border-bottom:1px solid var(--line)}.mx em{font-style:normal;text-align:end}",
  ".stu{cursor:pointer}.stu:hover{background:var(--soft)}.new{margin:14px 0 0;color:var(--mute);max-width:72ch}#cls td{padding-block:6px;vertical-align:middle}#cls .link{white-space:nowrap;text-align:start}",
  "summary{cursor:pointer;min-height:44px;display:flex;align-items:center;color:var(--link);font-weight:600}",
  "@media(max-width:760px){.two{grid-template-columns:minmax(0,1fr);gap:26px}.kpi{grid-template-columns:repeat(2,minmax(0,1fr))}.row{grid-template-columns:120px minmax(0,1fr) 92px}}",
  "@media(max-width:600px){.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em!important;text-align:start!important}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;color:var(--mute)}.stack td:empty{display:none}}",
  "</style></head><body>",
  "<header><div class=\"top\"><p>Rift Runners teacher page</p><p id=\"made\"></p></div><h1 id=\"title\"></h1><p id=\"lead\"></p>",
  "<div class=\"pick\" id=\"pick\" hidden><button id=\"back\">Back to my class</button><button id=\"prev\" aria-label=\"Previous student\">Previous</button><select id=\"who\" aria-label=\"Student\"></select><button id=\"next\" aria-label=\"Next student\">Next</button></div></header>",
  "<main id=\"class\"></main><main id=\"student\" hidden></main><footer id=\"foot\"></footer>",
  "<script>{",
  "const M=\"%DATA%\",S=M.students,C=S.filter(s=>!s.test),$=i=>document.getElementById(i);",
  "const esc=v=>String(v==null?'':v).replace(/[&<>\"']/g,c=>'&#'+c.charCodeAt(0)+';'),num=n=>Number(n).toLocaleString('en-US'),mute=t=>`<span class=\"mute\">${t}</span>`;",
  "const WORDS=['No','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten'],word=n=>WORDS[n]||String(n);",
  "let cur=null,ro,diff=M.grid.pick;",
  "const label=r=>{for(const c of r.querySelectorAll('.stack td'))c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex].textContent};",
  "",
  "// ----- the class page -----",
  "const grid=()=>{const G=M.grid.diffs[diff];if(!G)return'';const R=M.rules;",
  "return `<p class=\"sub\">Tries each student needed on ${G.label}. The goal on ${G.label} is ${G.goal}. Shaded cells are over the goal.</p>",
  "${M.grid.diffs.length>1?`<div class=\"diff\" role=\"group\" aria-label=\"Difficulty\">${M.grid.diffs.map((d,i)=>`<button data-d=\"${i}\" aria-pressed=\"${i===diff}\">${d.label}</button>`).join('')}</div>`:''}",
  "<div class=\"scroll\" tabindex=\"0\" role=\"region\" aria-label=\"Tries by level and student\"><table id=\"lev\"><thead><tr><th>Level</th>${M.grid.codes.map(c=>`<th class=\"n\">${esc(c.slice(3))}</th>`).join('')}<th class=\"n\">Average</th><th class=\"n\">First try</th><th>Look at</th></tr></thead><tbody>${G.rows.map(v=>`<tr><td class=\"name\" title=\"${esc(v.full)}\">${v.name}</td>${v.cells.map(c=>!c?'<td class=\"n\"></td>':`<td class=\"n${c[3]?' hot':''}\" title=\"${c[1]?'Won':'Still trying'}${c[2]?', '+c[2]+' quit':''}\">${c[0]?c[0]+(c[1]?'':'+'):'quit'}</td>`).join('')}<td class=\"n\"><b>${v.avg}</b></td><td class=\"n\">${v.first==null?'':v.first+'%'}</td><td>${v.tried<R.gridStudents?mute('Too few students yet'):v.over*2>v.tried?`<span class=\"flag\">${v.over} of ${v.tried} over the goal</span>`:''}</td></tr>`).join('')}</tbody></table></div>`};",
  "const drawGrid=()=>{$('grid').innerHTML=grid();for(const b of $('grid').querySelectorAll('[data-d]'))b.onclick=()=>{diff=+b.dataset.d;drawGrid();$('grid').querySelector(`[data-d=\"${diff}\"]`).focus()}};",
  "$('class').innerHTML=C.length?`<section><h2>Who needs me first?</h2><p class=\"sub\">Pick a student to open that student's page.</p>",
  "<table class=\"stack\"><thead><tr><th>Student</th><th>Look at</th><th>Working on</th><th class=\"n\">Words this week</th><th class=\"n\">First try</th><th>Teach next</th></tr></thead><tbody id=\"cls\">${C.map(s=>`<tr class=\"stu\" data-s=\"${s.id}\"><td><button class=\"link\">${s.id}</button></td><td>${s.flags.length?s.flags.map(f=>`<span class=\"flag\">${esc(f)}</span>`).join(' '):'On track'}</td><td>${s.level}</td><td class=\"n\">${num(s.week)}</td><td class=\"n\">${s.first}%</td><td>${esc(s.teach)}</td></tr>`).join('')}</tbody></table>",
  "<p class=\"new\"><b>What raises a flag:</b> the same level lost ${word(M.rules.lost).toLowerCase()} times or more, made-up words far below real words, no play for ${M.rules.idle} days, tries over the goal on more than half the levels of a world, and ${M.rules.fast} or more levels won in 7 days.</p><p class=\"new\">Each student is measured against their own first scan, so a new reader is never ranked against a stronger one. The page shows no reading level or grade level, because neither is ever stored.</p>${M.waiting.length?`<p class=\"new\"><b>Codes with no battles yet:</b> ${M.waiting.join(', ')}.</p>`:''}</section>",
  "<section><h2>Which levels are too hard?</h2><div id=\"grid\"></div>",
  "<p class=\"new\"><b>How to use it.</b> One student over the goal is about that student. Most students over the goal with good first-try reading points at the level. Most students over the goal with weak reading points at the words. A plus means still trying.</p></section>",
  "<section><h2>This week, one line each</h2><p class=\"sub\">For planning on Monday morning.</p><div>${C.map(s=>`<div class=\"row line\"><b>${s.id}</b><span>${esc(s.head)}</span></div>`).join('')}</div></section>`",
  ":`<section><h2>No student battles yet</h2><p>Give each student a code from the Roster tab. The first battle a student finishes shows up here.</p>${M.waiting.length?`<p class=\"new\"><b>Codes with no battles yet:</b> ${M.waiting.join(', ')}.</p>`:''}</section>`;",
  "if(C.length)drawGrid();",
  "document.querySelectorAll('.stu').forEach(r=>r.onclick=()=>show(r.dataset.s));label($('class'));",
  "$('who').innerHTML=S.map(s=>`<option value=\"${s.id}\">${s.id}${s.test?' (playtest)':''}</option>`).join('');$('made').textContent='Made '+M.made;",
  "",
  "// ----- the chart -----",
  "const draw=(box,s)=>{const svg=box.querySelector('svg'),W=svg.clientWidth,g=s.grow;if(!W)return;const all=[...g.a,...g.b].filter(v=>v!=null);if(!all.length){svg.innerHTML='<text x=\"0\" y=\"40\">Too few words for a chart yet.</text>';return}",
  "const lo=Math.max(0,Math.min(80,Math.floor(Math.min(...all)/10)*10-10)),H=270,l=46,r=16,t=22,b=34,k=g.x.length-1,x=i=>k?l+30+(W-l-r-60)*i/k:l+(W-l-r)/2,y=v=>t+(H-t-b)*(100-v)/(100-lo),st=(100-lo)>40?20:10;let o='';",
  "for(let v=100;v>=lo;v-=st)o+=`<line x1=\"${l}\" x2=\"${W-r}\" y1=\"${y(v)}\" y2=\"${y(v)}\" stroke=\"var(--line)\"/><text x=\"${l-8}\" y=\"${y(v)+5}\" text-anchor=\"end\">${v}%</text>`;",
  "const wide=Math.max(...g.x.map(w=>w.length))*8+10,skip=Math.max(1,Math.ceil(wide*(k+1)/(W-l-r)));",
  "g.x.forEach((w,i)=>{if(i%skip===0)o+=`<text x=\"${x(i)}\" y=\"${H-8}\" text-anchor=\"middle\">${w}</text>`});",
  "const up=i=>g.b[i]!=null&&g.a[i]!=null&&g.b[i]>g.a[i];",
  "for(const[q,c,first]of[[g.a,'--a',1],[g.b,'--b',0]]){const p=q.map((v,i)=>[v,i]).filter(e=>e[0]!=null);if(!p.length)continue;o+=`<path d=\"${p.map(([v,i],n)=>(n?'L':'M')+x(i)+' '+y(v)).join('')}\" fill=\"none\" stroke=\"var(${c})\" stroke-width=\"2\"/>`;p.forEach(([v,i])=>o+=`<circle cx=\"${x(i)}\" cy=\"${y(v)}\" r=\"5\" fill=\"var(${c})\" stroke=\"var(--bg)\" stroke-width=\"2\"/>`);",
  "for(const e of p.length>1?[p[0],p[p.length-1]]:p)o+=`<text class=\"v\" x=\"${x(e[1])}\" y=\"${y(e[0])+((first?!up(e[1]):up(e[1]))?-10:22)}\" text-anchor=\"middle\">${e[0]}%</text>`}",
  "svg.innerHTML=o;const h=box.querySelector('.hover');",
  "svg.onpointermove=e=>{const px=e.clientX-svg.getBoundingClientRect().left;let i=0;g.x.forEach((_,j)=>{if(Math.abs(x(j)-px)<Math.abs(x(i)-px))i=j});h.innerHTML=`<b>${g.x[i]}</b><br>${g.played[i]?`Real ${g.a[i]==null?'too few':g.a[i]+'%'}<br>Made-up ${g.b[i]==null?'too few':g.b[i]+'%'}`:'No play'}`;h.hidden=false;h.style.left=Math.max(0,Math.min(W-h.offsetWidth,x(i)-h.offsetWidth/2))+'px'};",
  "svg.onpointerleave=()=>{h.hidden=true}};",
  "",
  "// ----- one student -----",
  "const cell=(g,q,i)=>g.played[i]?(q[i]==null?mute('too few'):q[i]+'%'):mute('no play');",
  "const view=s=>{const g=s.grow,sc=s.scan,old=s.tries.some(t=>t.past==null);return `<section class=\"kpi\">${s.kpi.map(k=>`<div><b>${k[0]}</b><span>${k[1]}</span></div>`).join('')}</section>",
  "<section><h2>What should I teach next?</h2><p class=\"sub\">Lowest first-try patterns in the last four weeks of play, with at least ${M.rules.patWords} words read. The missed words sit under each one.</p><div class=\"two\"><div>${s.pat.length?s.pat.map(p=>`<div class=\"row\"><b>${esc(p.name)}</b><div class=\"bar\" title=\"${p.right} of ${p.n} right the first time\"><i style=\"width:${p.pct}%\"></i></div><em>${p.pct}% ${mute(p.right+'/'+p.n)}</em><small>${p.miss.map(m=>esc(m[0])+(m[1]?' (made-up)':'')+(m[2]>1?' \\u00d7'+m[2]:'')).join(', ')||'No misses'}</small></div>`).join(''):`<p>No pattern has ${M.rules.patWords} words yet.</p>`}</div><div>${s.tips.map(t=>`<div class=\"tip\"><b>${esc(t[0])}</b> ${esc(t[1])}</div>`).join('')}<h3>Sound mix-ups</h3><p class=\"sub\">The word, then the wrong choice they tapped.</p>${s.mix.length?s.mix.map(m=>`<div class=\"mx\"><b>${esc(m[0])}</b><span>as ${esc(m[1])}</span><em>${m[2]}\\u00d7</em></div>`).join(''):'<p>None. Mix-ups come only from tapped words.</p>'}<h3>Fixed since</h3><p>${s.fix.text||`Missed ${s.fix.missed} different ${s.fix.missed===1?'word':'words'} so far. <b>Now reads ${s.fix.now} of them right</b>${s.fix.such?', such as '+esc(s.fix.such):''}.`}</p></div></div></section>",
  "<section><h2>Tries on each level</h2><p class=\"sub\">Tries up to the first win. ${s.goal}</p><table class=\"stack\"><thead><tr><th>Level</th><th class=\"n\">Tries</th><th>Result</th><th>Lost in wave</th><th class=\"n\">First try on words</th><th>Got past most</th><th>Towers built</th></tr></thead><tbody>${s.tries.map(t=>`<tr><td>${esc(t.name)}</td><td class=\"n${t.over?' hot':''}\"><b>${t.n}</b>${t.quits?` (${t.quits} quit)`:''}</td><td>${t.won?'Won':'Still trying'}</td><td>${t.lostIn||'None'}</td><td class=\"n\">${t.pct==null?mute('none'):t.pct+'%'}</td><td>${t.past==null?mute('not saved yet'):esc(t.past)}</td><td>${t.towers==null?mute('not saved yet'):esc(t.towers)}</td></tr>`).join('')}</tbody></table>${old?'<p class=\"new\">Quit battles, what got past and towers built are saved from December 31, 2026 on. Earlier battles show \"not saved yet\".</p>':''}</section>",
  "<section class=\"two\"><div><h2>Is the reading growing?</h2><p class=\"sub\">First-try percent, ${g.by}. Made-up words show decoding, because nobody can know them by sight.${g.by==='world by world'?' Words get harder in each world.':''}</p><div class=\"key\"><span><i style=\"background:var(--a)\"></i>Real words</span><span><i style=\"background:var(--b)\"></i>Made-up words</span></div><div class=\"plot\" id=\"chart\"><svg role=\"img\" aria-label=\"First-try percent for real and made-up words. The numbers are in the table below.\"></svg><div class=\"hover\" hidden></div></div>",
  "<details><summary>Show the numbers</summary><table><thead><tr><th>When</th><th class=\"n\">Real</th><th class=\"n\">Made-up</th></tr></thead><tbody>${g.x.map((w,i)=>`<tr><td>${w}</td><td class=\"n\">${cell(g,g.a,i)}</td><td class=\"n\">${cell(g,g.b,i)}</td></tr>`).join('')}</tbody></table></details></div>",
  "<div><h2>First scan and end scan</h2><p class=\"sub\">The game's own measure. It is not a benchmark score.</p>${sc.rows.length?`<table class=\"stack\"><thead><tr><th>Scan</th><th class=\"n\">First</th><th class=\"n\">End</th></tr></thead><tbody>${sc.rows.map(r=>`<tr><td>${r[0]}</td><td class=\"n\">${r[1]}</td><td class=\"n\">${r[2]==null?mute('World 8'):`<b>${r[2]}</b>`}</td></tr>`).join('')}</tbody></table><p class=\"new\">First scan ${sc.on[0]}${sc.on[1]?', end scan '+sc.on[1]:''}.</p>${sc.days!=null&&sc.days<=21?`<p class=\"new\"><b>Read this gain with care.</b> The two scans are ${sc.days===1?'1 day':sc.days+' days'} apart and use the same test, so part of the gain is knowing the test. A fluency check at school a few weeks later tells you more.</p>`:''}`:'<p>No scan has arrived yet. The first one is sent after World 1, Level 3.</p>'}</div></section>",
  "<section class=\"two\"><div><h2>Skill by skill</h2><p class=\"sub\">Each skill in the scan has four words, two real and two made up.</p>${sc.skills.length?`<table><thead><tr><th>Skill</th><th class=\"n\">First</th><th class=\"n\">End</th></tr></thead><tbody>${sc.skills.map(k=>`<tr><td>${k[0]}</td><td class=\"n\">${k[1]==null?mute('not reached'):k[1]}</td><td class=\"n\">${k[2]==null?'':`<b>${k[2]}</b>`}</td></tr>`).join('')}</tbody></table>`:'<p>No scan yet.</p>'}</div>",
  "<div><h2>Practice habits</h2><p class=\"sub\">${g.showDays?'Days, minutes and words.':'Minutes and words, day by day.'}</p><table><thead><tr><th>When</th>${g.showDays?'<th class=\"n\">Days</th>':''}<th class=\"n\">Minutes</th><th class=\"n\">Words</th></tr></thead><tbody>${g.hab.map(h=>`<tr><td>${h[0]}</td>${g.showDays?`<td class=\"n\">${h[1]}</td>`:''}<td class=\"n\">${h[2]}</td><td class=\"n\">${num(h[3])}</td></tr>`).join('')}</tbody></table>",
  "<h2 style=\"margin-top:28px\">Supports used</h2><table><tbody>${s.sup.map(u=>`<tr><td>${esc(u[0])}</td><td class=\"n\">${esc(u[1])}</td></tr>`).join('')}</tbody></table></div></section>",
  "<section class=\"two\"><div><h2>Reading aloud</h2>${s.aloud.length?`<p class=\"sub\">First read of each passage.</p><table><thead><tr><th>Passage</th><th class=\"n\">Right</th><th class=\"n\">A minute</th></tr></thead><tbody>${s.aloud.map(r=>`<tr><td>${esc(r[0])}</td><td class=\"n\">${r[1]}</td><td class=\"n\">${r[2]}</td></tr>`).join('')}</tbody></table>`:'<p>The first passage comes at the end of World 3.</p>'}</div><div><h2>Understanding</h2><p>${s.und}</p><p>${s.orders}</p></div></section>",
  "<section><h2>Note for a file or a meeting</h2><p class=\"sub\">Written from the numbers above. Add the name yourself, after you paste it.</p><textarea id=\"note\" aria-label=\"Progress note\">${esc(s.note)}</textarea><button class=\"go\" id=\"copy\">Copy the note</button></section>`};",
  "",
  "const show=id=>{const s=S.find(x=>x.id===id);cur=s||null;if(ro)ro.disconnect();$('class').hidden=!!s;$('student').hidden=!s;$('pick').hidden=!s;scrollTo(0,0);",
  "if(!s){const n=C.filter(x=>x.flags.length).length,w=C.reduce((a,x)=>a+x.week,0),p=C.filter(x=>x.week).length;",
  "$('title').textContent=!C.length?'Waiting for the first student.':n?`${word(n)} of your ${word(C.length).toLowerCase()} ${C.length===1?'students needs':n===1?'students needs':'students need'} you this week.`:'Everyone is on track this week.';",
  "$('lead').textContent=C.length?`Last 7 days: ${p} of ${C.length} played, ${num(w)} words read.`:'';",
  "const T=S.filter(x=>x.test);$('foot').innerHTML='Codes only, never names. Numbers come from the Levels and Scans tabs. Close this page and open it again for new ones.'+(M.unread?` ${M.unread} ${M.unread===1?'row':'rows'} could not be read.`:'')+T.map(x=>` <button class=\"link\" data-t=\"${x.id}\">Open the playtest page ${x.id}</button>`).join('');",
  "for(const b of $('foot').querySelectorAll('[data-t]'))b.onclick=()=>show(b.dataset.t);return}",
  "$('title').textContent=s.head;$('lead').textContent='Student '+s.id+', '+(s.done?'all 41 levels won':'working on '+s.level)+'.'+(s.test?' This is a playtest code. It is left out of the class page.':'')+(s.flags.length?' '+s.flags.join('. ')+'.':'');$('who').value=s.id;$('student').innerHTML=view(s);label($('student'));",
  "$('foot').textContent='Codes only, never names. The game is designed to supplement reading instruction. Its numbers are its own.';",
  "const g=$('chart');ro=new ResizeObserver(()=>draw(g,s));ro.observe(g);",
  "$('copy').onclick=async()=>{const n=$('note');n.focus();n.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}if(!ok)try{await navigator.clipboard.writeText(n.value);ok=true}catch(e){}$('copy').textContent=ok?'Copied':'Selected. Press Ctrl C';setTimeout(()=>{if($('copy'))$('copy').textContent='Copy the note'},2500)}};",
  "const go=n=>show(S[(S.indexOf(cur)+n+S.length)%S.length].id);$('back').onclick=()=>show(null);$('prev').onclick=()=>go(-1);$('next').onclick=()=>go(1);$('who').onchange=e=>show(e.target.value);",
  "show(null);",
  "// As big as this screen allows, inside the Sheet's own window.",
  "try{google.script.host.setWidth(Math.min(1180,screen.availWidth-60));google.script.host.setHeight(Math.max(420,Math.min(860,screen.availHeight-210)))}catch(e){}",
  "}</script></body></html>"
].join('\n');
