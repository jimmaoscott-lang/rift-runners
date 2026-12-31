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
