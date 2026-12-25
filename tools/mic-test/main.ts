// Rift Runners mic test page (Claude, Nov 30, 2026). Built by build.mjs.
// Uses the Studio game's own speech.ts (mic, Chrome backup, Azure call, pass rules), so results match the game.
import { speech } from '@studio/lib/speech';
import { LEVELS, LEVEL_ORDER } from '@studio/data/level1';
import { PLACEMENT_STAGE_WORDS } from '@studio/data/placement';
import { VOICE_SET } from './voice-set';

declare const GAME_BUILD: string;
const KEY = 'rr-miclab-v1';
const $ = (id: string) => document.getElementById(id) as any;

// Keep a copy of exactly what Azure sends back for each try.
let lastAzure: any = null;
// The game's check is told the word, so it writes "explorer" even for "explainer". The same recording goes to the worker's /hear,
// which is not told the word, for a guess at what was really said (Mr. Scott, Dec 25). It never changes the game's verdict.
let lastHear: Promise<any> | null = null;
async function hearAgain(url: string, body: any) {
  const ask = async () => {
    const r = await realFetch(url.split('/check?')[0] + '/hear', { method: 'POST', headers: { 'Content-Type': 'audio/wav; codecs=audio/pcm; samplerate=16000' }, body, signal: AbortSignal.timeout(9000) });
    return r.json();
  };
  try {
    let j = await ask();
    if (!j.ok) { await new Promise((ok) => setTimeout(ok, 1200)); j = await ask(); } // busy: once more
    return j.ok ? { guess: (j.guesses || [])[0] || '' } : { guess: '', error: j.error };
  } catch (err) { return { guess: '', error: String(err) }; }
}
const realFetch = window.fetch.bind(window);
window.fetch = async (input: any, init?: any) => {
  const url = String(input && input.url ? input.url : input);
  const isCheck = url.includes('/check?ref=');
  try {
    const res = await realFetch(input, init);
    if (isCheck) {
      const ref = decodeURIComponent(url.split('ref=')[1] || '');
      let body: any = null;
      try { body = await res.clone().json(); } catch { body = null; }
      lastAzure = { ref, httpStatus: res.status, body };
      if (res.ok && init?.body) lastHear = hearAgain(url, init.body);
    }
    return res;
  } catch (err) {
    if (isCheck) lastAzure = { error: String(err) };
    throw err;
  }
};

interface Item { id: string; group: string; groupName: string; entry: any; pattern: string; taught: string[]; }
const items: Item[] = [];
// The same list the Forge sends, so the game's Sound checks show here too.
const taughtIn = (lv: any): string[] => [...lv.vowels, ...Object.keys(lv.lockGroups || {})];
const patternOf = (e: any, fallback: string) => e.pattern || (e.w.match(/[aeiou]/) || [fallback])[0];
function addGroup(group: string, groupName: string, entries: any[], fallback: string, taught: string[] = []) {
  for (const entry of entries) {
    const id = `${group}:${entry.kind}:${entry.w}`;
    if (!items.some((x) => x.id === id)) items.push({ id, group, groupName, entry, pattern: patternOf(entry, fallback), taught });
  }
}
// Newest level first, so the page opens on it (Mr. Scott, Dec 25).
for (const lid of [...(LEVEL_ORDER as string[])].reverse()) {
  const lv: any = (LEVELS as any)[lid];
  if (!lv || !lv.realWords?.length) continue;
  const tag = lid.toUpperCase();
  addGroup(lid, `${tag} ${lv.name}`, [...lv.realWords, ...lv.runes], lv.vowels[0], taughtIn(lv));
}
const inLevels = new Set(items.map((i) => i.entry.kind + i.entry.w));
const extra = Object.values(PLACEMENT_STAGE_WORDS as any).flat().filter((e: any) => !inLevels.has(e.kind + e.w));
addGroup('basic', 'Basic Training only', extra as any[], 'a');
// The real-voice set is last in the Level box. Each word uses its own first level's sound rule.
for (const w of VOICE_SET) {
  const lid = (LEVEL_ORDER as string[]).find((l) => [...(LEVELS as any)[l].realWords, ...(LEVELS as any)[l].runes].some((e: any) => e.w === w));
  const lv: any = lid && (LEVELS as any)[lid];
  if (!lv) throw new Error('voice set word not in any level: ' + w);
  addGroup('voice60', 'Real-voice set (60 words)', [[...lv.realWords, ...lv.runes].find((e: any) => e.w === w)], lv.vowels[0], taughtIn(lv));
}

let tries: any[] = [];
try { tries = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch { tries = []; }
function save() {
  try { localStorage.setItem(KEY, JSON.stringify(tries)); $('saveWarn').textContent = ''; }
  catch { $('saveWarn').textContent = 'This computer could not save. Download your data now.'; }
}

let view: Item[] = [];
let pos = 0;
let listening = false;
const triesFor = (id: string) => tries.filter((t) => t.id === id);
const lastTry = (id: string) => triesFor(id).slice(-1)[0];

function applyFilter(keepId?: string) {
  const g = $('level').value, show = $('show').value;
  const find = $('find').value.toLowerCase().replace(/[^a-z]/g, '');
  $('level').disabled = $('show').disabled = Boolean(find);
  if (find) {
    // Every level is searched. A word that is in more than one level shows once, from its newest level. Closest match first.
    const seen = new Set<string>();
    const rank = (w: string) => (w === find ? 0 : w.startsWith(find) ? 1 : 2);
    view = items.filter((i) => i.entry.w.includes(find) && !seen.has(i.entry.w) && seen.add(i.entry.w))
      .sort((a, b) => rank(a.entry.w) - rank(b.entry.w));
    pos = 0; draw(); return;
  }
  view = items.filter((i) => {
    if (g !== 'all' && i.group !== g) return false;
    const t = lastTry(i.id);
    if (show === 'untested') return !t;
    if (show === 'wrong') return triesFor(i.id).some((x) => x.mark === 'wrong');
    if (show === 'rejected') return Boolean(t) && t.outcome !== 'match';
    if (show === 'runes') return i.entry.kind === 'rune';
    return true;
  });
  const found = view.findIndex((i) => i.id === keepId);
  pos = found >= 0 ? found : 0;
  draw();
}

const el = (tag: string, text = '', cls = '') => {
  const n = document.createElement(tag); n.textContent = text; if (cls) n.className = cls; return n;
};
const verdictText = (t: any) =>
  t.outcome === 'match' ? 'ACCEPTED' : t.outcome === 'tapcheck' ? 'SOUND CHECK (not a miss)' : t.outcome === 'miss' ? 'NOT ACCEPTED' :
  t.outcome === 'nothing' ? 'HEARD NOTHING' : t.outcome === 'again' ? 'TRY AGAIN (no score)' : 'MIC NOT AVAILABLE';
const soundsText = (t: any) => (t.azure?.body?.word?.phonemes || [])
  .map((p: any) => `${p.p} ${Math.round(p.score)} [${(p.best || []).map((b: any) => `${b.p} ${Math.round(b.score)}`).join(', ')}]`).join(' | ');

function draw() {
  const item = view[pos];
  $('word').textContent = item ? item.entry.w : 'No words here';
  $('meta').textContent = item
    ? `${item.groupName} | ${item.entry.kind === 'rune' ? 'rune (made-up word)' : 'real word'}${item.entry.noSpeak ? ' | TAP ONLY in the game' : ''} | ${pos + 1} of ${view.length}`
    : $('find').value ? 'No word in the game has those letters.' : 'Change the Level or Show boxes.';
  $('say').disabled = !item;
  const t = item ? lastTry(item.id) : null;
  $('result').hidden = !t;
  if (t) {
    $('verdict').textContent = verdictText(t);
    $('verdict').className = t.outcome === 'match' ? 'yes' : t.outcome === 'miss' ? 'no' : 'meh';
    $('detail').textContent = `Try ${triesFor(item.id).length} | checked by ${t.engine} | heard: "${t.heard || ''}" | ${t.note}`;
    const body = $('sounds'); body.textContent = '';
    for (const p of t.azure?.body?.word?.phonemes || []) {
      const tr = el('tr');
      tr.append(el('td', p.p), el('td', String(Math.round(p.score))),
        el('td', (p.best || []).map((b: any) => `${b.p} ${Math.round(b.score)}`).join(',  ')));
      body.append(tr);
    }
    $('soundTable').hidden = !body.children.length;
    $('raw').textContent = JSON.stringify(t.azure, null, 1);
    $('right').classList.toggle('on', t.mark === 'right');
    $('bad').classList.toggle('on', t.mark === 'wrong');
    $('note').value = t.myNote || '';
    $('saidOther').value = '';
    drawSaid();
  }
  const grid = $('grid'); grid.textContent = '';
  view.forEach((i, n) => {
    const last = lastTry(i.id);
    const b = el('button', i.entry.w, 'chip' + (n === pos ? ' now' : '') +
      (last ? (last.outcome === 'match' ? ' yes' : last.outcome === 'miss' ? ' no' : ' meh') : '') +
      (triesFor(i.id).some((x) => x.mark === 'wrong') ? ' flag' : ''));
    b.onclick = () => { if (!listening) { pos = n; draw(); } };
    grid.append(b);
  });
  const tested = new Set(tries.map((x) => x.id)).size;
  $('count').textContent = `${tested} of ${items.length} words tried | ${tries.length} tries | ${tries.filter((x) => x.mark === 'wrong').length} marked game wrong`;
}

// What was said: the page's guess, one-tap choices, or a typed word. The answer sets the mark, and either mark button changes it.
const plain = (w: string) => w.toLowerCase().replace(/[^a-z' -]/g, '').trim();
const sameWord = (item: Item, said: string) => [item.entry.w, ...(item.entry.sayAlso || [])].includes(said); // sayAlso: blue for blew
function setSaid(said: string, by: string) {
  const item = view[pos]; const t = item && lastTry(item.id);
  if (!t || listening || !said) return;
  const right = sameWord(item, said);
  t.said = said; t.saidBy = by;
  t.mark = t.outcome === 'match' ? (right ? 'right' : 'wrong') : t.outcome === 'miss' ? (right ? 'wrong' : 'right') : t.outcome === 'tapcheck' && !right ? 'right' : '';
  save(); draw();
}
function drawSaid() {
  const item = view[pos]; const t = item && lastTry(item.id);
  if (!t) return;
  const guess = t.hear && t.hear !== 'wait' ? t.hear.guess : '';
  const line = $('heardLine'), box = $('saidChips');
  box.textContent = '';
  line.textContent = t.hear === 'wait' ? 'Working out what you said...' : guess ? `I think you said: "${guess}"` : 'I could not tell what you said. Pick or type it.';
  if (guess && item.entry.kind === 'rune') line.textContent += ' (a made-up word often comes back as a real one)';
  const add = (text: string, said: string, by: string) => {
    const b = el('button', text, 'said' + (t.said === said ? ' on' : '')) as HTMLButtonElement;
    b.onclick = () => setSaid(said, by); box.append(b);
  };
  if (guess) add(`Yes, I said "${guess}" (Y)`, guess, 'guess');
  if (guess !== item.entry.w) add(`${guess ? 'No, ' : ''}I said "${item.entry.w}"`, item.entry.w, 'word');
  for (const o of item.entry.options || []) if (o !== guess && o !== item.entry.w) add(`"${o}"`, o, 'choice');
  if (t.said && t.saidBy === 'typed') add(`"${t.said}"`, t.said, 'typed');
  $('saidLine').textContent = !t.said ? '' : t.mark
    ? `Saved: you said "${t.said}", so the game got it ${t.mark.toUpperCase()}. Press Next, or change it below.`
    : `Saved: you said "${t.said}". Now mark the game below.`;
}

async function say() {
  const item = view[pos];
  if (!item) return;
  if (listening) { speech.submitNow(); return; }
  listening = true; lastAzure = null; lastHear = null;
  $('result').hidden = true;
  $('say').textContent = 'Opening mic... wait';
  let peak = 0;
  let res: any;
  try {
    res = await speech.listen({ ...item.entry, pattern: item.pattern }, {
      taughtPatterns: item.taught,
      onReady: () => { $('say').textContent = 'SPEAK NOW (press again to send)'; $('say').classList.add('live'); },
      onLevel: (v: number) => { peak = Math.max(peak, v); $('meter').style.width = `${Math.round(v * 100)}%`; },
    });
  } catch (err) {
    res = { outcome: 'down', engine: 'off', heard: '', note: String(err) };
  }
  listening = false;
  $('say').textContent = 'SAY IT'; $('say').classList.remove('live'); $('meter').style.width = '0';
  if (res.note === 'cancelled') { draw(); return; }
  const hearing: Promise<any> | null = lastHear;
  const t: any = {
    time: new Date().toISOString(), id: item.id, level: item.groupName, word: item.entry.w, kind: item.entry.kind,
    pattern: item.pattern, tapOnly: Boolean(item.entry.noSpeak), outcome: res.outcome, engine: res.engine,
    heard: res.heard, note: res.note, reason: res.reason, diagnostic: res.diagnostic, azure: lastAzure,
    micPeak: Math.round(peak * 100) / 100, savedVoiceSettingsUsed: $('useSaved').checked, gameBuild: GAME_BUILD, mark: '', myNote: '',
    hear: hearing ? 'wait' : null, said: '', saidBy: '',
  };
  tries.push(t);
  save(); draw();
  if (hearing) { t.hear = await hearing; save(); if (!listening) drawSaid(); }
}

function mark(value: 'right' | 'wrong') {
  const item = view[pos]; const t = item && lastTry(item.id);
  if (!t || listening) return;
  t.mark = value; save();
  if ($('auto').checked && pos < view.length - 1) pos++;
  draw();
}
const step = (d: number) => { if (!listening && view.length) { pos = (pos + d + view.length) % view.length; draw(); } };

function report(onlyWrong: boolean) {
  const list = onlyWrong ? tries.filter((t) => t.mark === 'wrong') : tries;
  const head = [`Rift Runners mic test | game build ${GAME_BUILD} | ${list.length} tries${onlyWrong ? ' (game got it wrong only)' : ''}`,
    'level | word | kind | game said | I really said | page guessed | my mark | checked by | heard | game note | my note | Azure sounds: sound score [top guesses]'];
  return head.concat(list.map((t) => [t.level.split(' ')[0], t.word, t.kind + (t.tapOnly ? ' tap-only' : ''), verdictText(t),
    t.said || 'not given', t.hear?.guess || '',
    t.mark ? `game ${t.mark.toUpperCase()}` : 'not marked', t.engine + (t.savedVoiceSettingsUsed ? ' +saved voice settings' : ''),
    t.heard || '', t.note, t.myNote || '', soundsText(t)].join(' | '))).join('\n');
}
async function copy(onlyWrong: boolean) {
  const text = report(onlyWrong);
  $('out').hidden = false; $('out').value = text;
  try { await navigator.clipboard.writeText(text); $('copied').textContent = 'Copied. Paste it to Claude.'; }
  catch { $('out').select(); $('copied').textContent = 'Press Ctrl+C to copy the selected text.'; }
}
function download() {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify({ gameBuild: GAME_BUILD, tries }, null, 1)], { type: 'application/json' }));
  a.download = `rift-mic-test-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
}

const sel = $('level');
for (const g of Array.from(new Set(items.map((i) => i.group)))) {
  const o = el('option', items.find((i) => i.group === g)!.groupName) as HTMLOptionElement; o.value = g; sel.append(o);
}
const all = el('option', 'All levels') as HTMLOptionElement; all.value = 'all'; sel.append(all);
sel.onchange = () => applyFilter();
$('show').onchange = () => applyFilter();
$('find').oninput = () => applyFilter();
$('find').onkeydown = (e: any) => { if (e.key === 'Enter') $('find').blur(); }; // then the space bar is SAY IT again
$('findClear').onclick = () => { const w = view[pos]?.id; $('find').value = ''; if (view[pos]) $('level').value = view[pos].group; applyFilter(w); };
$('say').onclick = say;
$('prev').onclick = () => step(-1);
$('next').onclick = () => step(1);
$('right').onclick = () => mark('right');
$('bad').onclick = () => mark('wrong');
$('note').oninput = () => { const t = view[pos] && lastTry(view[pos].id); if (t) { t.myNote = $('note').value; save(); } };
$('copyAll').onclick = () => copy(false);
$('copyWrong').onclick = () => copy(true);
$('saidOther').onkeydown = (e: any) => { if (e.key === 'Enter') { setSaid(plain($('saidOther').value), 'typed'); $('saidOther').blur(); } };
$('saidSave').onclick = () => setSaid(plain($('saidOther').value), 'typed');
$('download').onclick = download;
let armed = 0;
$('clear').onclick = () => {
  if (Date.now() - armed > 4000) { armed = Date.now(); $('clear').textContent = 'Press again to erase all results'; setTimeout(() => ($('clear').textContent = 'Erase results'), 4000); return; }
  tries = []; save(); $('clear').textContent = 'Erase results'; applyFilter();
};
$('useSaved').checked = new URLSearchParams(location.search).get('saved') === '1';
$('useSaved').onchange = () => { location.search = $('useSaved').checked ? '?saved=1' : ''; };
document.addEventListener('keydown', (e) => {
  if (/INPUT|TEXTAREA|SELECT/.test((e.target as any).tagName)) return;
  if (e.code === 'Space') { e.preventDefault(); if (!$('say').disabled) say(); }
  else if (e.key === 'y') { const t = view[pos] && lastTry(view[pos].id); if (t?.hear?.guess && !$('result').hidden) setSaid(t.hear.guess, 'guess'); }
  else if (e.key === 'r') mark('right');
  else if (e.key === 'w') mark('wrong');
  else if (e.key === 'ArrowRight') step(1);
  else if (e.key === 'ArrowLeft') step(-1);
});
document.addEventListener('click', (e) => { const b = (e.target as any).closest?.('button'); if (b) b.blur(); });
applyFilter();
// Since S-121 the speech object starts in Tap only mode until the game reads its saved setting. This page always tests the mic.
if (typeof (speech as any).setTapOnly === 'function') (speech as any).setTapOnly(false);
speech.initAzure().then((ok) => {
  $('status').textContent = ok ? 'Azure is connected.' : 'Azure is NOT connected. Results would come from Chrome only. Reload the page to try again.';
  $('status').className = ok ? 'good' : 'warn';
});
