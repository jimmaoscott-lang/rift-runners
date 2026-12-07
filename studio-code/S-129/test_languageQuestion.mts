// Claude's checks for S-129. Run from a Studio copy that has the S-129 code:
//   node_modules/.bin/tsx <path>/test_languageQuestion.mts <path to Studio src folder>
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const src = process.argv[2];
const M = await import(src + '/lib/metrics.ts');
const Q = await import(src + '/lib/languageQuestion.ts');
let fails = 0;
const eq = (name: string, got: any, want: any) => {
  const ok = JSON.stringify(got) === JSON.stringify(want);
  if (!ok) fails++;
  console.log((ok ? 'PASS ' : 'FAIL ') + name + (ok ? '' : `  got ${JSON.stringify(got)} want ${JSON.stringify(want)}`));
};
const d = { ...M.DEFAULT_SETTINGS };
eq('new device is asked', Q.shouldAskLanguage(d), true);
const yes = Q.applyLanguageAnswer(d, true);
eq('yes: asked saved', yes.languageAsked, true);
eq('yes: five switches on', [yes.spanish, yes.spanishL1Voice, yes.slowBlendAudio, yes.spanishRules, yes.spanishCaptions], [true, true, true, true, true]);
eq('yes: count is 5', M.countActiveEllSupports(yes), 5);
eq('yes: nothing else changes', { ...yes, languageAsked: false, spanish: false, spanishL1Voice: false, slowBlendAudio: false, spanishRules: false, spanishCaptions: false }, d);
const no = Q.applyLanguageAnswer(d, false);
eq('no: asked saved, nothing turned on', [no.languageAsked, M.countActiveEllSupports(no)], [true, 0]);
const teacherOn = { ...d, spanishCaptions: true, spanishL1Voice: true };
eq('no keeps what a teacher turned on', M.countActiveEllSupports(Q.applyLanguageAnswer(teacherOn, false)), 2);
eq('closed keeps settings, not asked again', [Q.applyLanguageAnswer(teacherOn, null).languageAsked, M.countActiveEllSupports(Q.applyLanguageAnswer(teacherOn, null))], [true, 2]);
eq('answered device is not asked', Q.shouldAskLanguage(no), false);
// An older save with no languageAsked field: asked once.
const KEY = 'rift_runners_gemini_w1l1_v1';
store[KEY] = JSON.stringify({ settings: { spanish: true, font: 'dyslexic' } });
const loaded = M.loadProgress();
eq('older save: asked once, its settings kept', [Q.shouldAskLanguage(loaded.settings), loaded.settings.spanish, loaded.settings.font], [true, true, 'dyslexic']);
// The answer survives a save and reload.
if (typeof M.saveProgress === 'function') {
  M.saveProgress({ ...loaded, settings: Q.applyLanguageAnswer(loaded.settings, false) });
  eq('answer saved across reload', Q.shouldAskLanguage(M.loadProgress().settings), false);
}
console.log(fails ? `${fails} FAILED` : 'ALL PASS');
