// S-103 check (first version, stopped Dec 6; the new S-103 uses s103_table.mts and s103b_trial.mts): made-up Azure results for the start-blend lead fix (blank, blink, freng) and dropped-letter misreadings.
// Usage (from the Studio clone): node_modules/.bin/tsx s103_trial.mts BEFORE_SPEECH AFTER_SPEECH
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const o = await import(process.argv[2]); const n = await import(process.argv[3]);
type Ph = [string, number, string?, number?];
const body = (heard: string, phs: Ph[], acc = 92) => ({ ok: true, status: 'Success', heard, score: { accuracy: acc, pron: acc, completeness: 100 },
  word: { w: heard, accuracy: acc, error: 'None', phonemes: phs.map(([p, s, a, as]) => ({ p, score: s, best: a ? [{ p: a, score: as ?? 100 }, { p, score: s }] : [{ p, score: s }] })) } });
const C: [string, string, any, string][] = [
  ['blank, b blurred to l (b 75)', 'blank', body('blank', [['b', 75, 'l'], ['l', 92], ['æ', 100], ['ŋ', 100], ['k', 95]], 94), 'right'],
  ['blank, b blurred to l (b 55)', 'blank', body('blank', [['b', 55, 'l'], ['l', 92], ['æ', 100], ['ŋ', 100], ['k', 95]], 92), 'right'],
  ['blink, b blurred to l (b 70)', 'blink', body('blink', [['b', 70, 'l'], ['l', 90], ['ɪ', 98], ['ŋ', 95], ['k', 95]], 93), 'right'],
  ['freng, f blurred to r (f 65)', 'freng', body('freng', [['f', 65, 'ɹ'], ['ɹ', 90], ['ɛ', 100], ['ŋ', 87]], 90), 'right'],
  ['lack for black (b 15)', 'black', body('lack', [['b', 15, 'l'], ['l', 92], ['æ', 98], ['k', 95]], 70), 'miss'],
  ['lank for blank (b 30)', 'blank', body('lank', [['b', 30, 'l'], ['l', 92], ['æ', 98], ['ŋ', 95], ['k', 95]], 78), 'miss'],
  ['link for blink (b 20)', 'blink', body('link', [['b', 20, 'l'], ['l', 92], ['ɪ', 98], ['ŋ', 95], ['k', 95]], 75), 'miss'],
  ['back for black (l 10)', 'black', body('back', [['b', 95], ['l', 10, 'æ'], ['æ', 98], ['k', 95]], 70), 'miss'],
  ['bank for blank (l 10)', 'blank', body('bank', [['b', 95], ['l', 10, 'æ'], ['æ', 98], ['ŋ', 95], ['k', 95]], 70), 'miss'],
  ['rog for frog (f 20)', 'frog', body('rog', [['f', 20, 'ɹ'], ['ɹ', 92], ['ɑ', 98], ['ɡ', 95]], 72), 'miss'],
  ['black read well', 'black', body('black', [['b', 95], ['l', 92], ['æ', 98], ['k', 95]]), 'right'],
];
for (const [label, t, b, want] of C) {
  const r = (sp: any) => sp.scoreAzureWord(b, t, false, { pattern: t.slice(0, 2), grace: false, profile: null, spanishL1: false }).outcome;
  const a = r(o), c = r(n); const ok = want === 'right' ? c === 'match' : c !== 'match';
  console.log(`${ok ? 'OK ' : 'BAD'} ${label.padEnd(32)} now=${a} fix=${c} want=${want}`);
}
