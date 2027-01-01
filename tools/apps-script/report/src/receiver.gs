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
