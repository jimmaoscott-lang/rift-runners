// New S-103 check (Dec 6, second version): made-up Azure results for the start-blend first-letter rule.
// Correct readings from AI Studio's table must pass; dropped and swapped first letters must miss, in plain, grace and Spanish modes.
// Usage (from the Studio clone): node_modules/.bin/tsx s103b_trial.mts BEFORE_SPEECH AFTER_SPEECH
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const o = await import(process.argv[2]); const n = await import(process.argv[3]);
type Ph = [string, number, string?];
const body = (heard: string, phs: Ph[], acc = 95) => ({ ok: true, status: 'Success', heard, score: { accuracy: acc, pron: acc, completeness: 100 },
  word: { w: heard, accuracy: acc, error: 'None', phonemes: phs.map(([p, s, a]) => ({ p, score: s, best: a ? [{ p: a, score: 100 }, { p, score: s }] : [{ p, score: s }] })) } });
const C: [string, string, any, string][] = [
  ['blank, b 94 heard as l', 'blank', body('blank', [['b', 94, 'l'], ['l', 90], ['æ', 100], ['ŋ', 100], ['k', 100]], 98), 'right'],
  ['blank, b 92 heard as l', 'blank', body('blank', [['b', 92, 'l'], ['l', 90], ['æ', 100], ['ŋ', 100], ['k', 100]], 98), 'right'],
  ['blink, b 80 heard as u', 'blink', body('blink', [['b', 80, 'u'], ['l', 99], ['ɪ', 100], ['ŋ', 100], ['k', 100]], 99), 'right'],
  ['frog, f 77 heard as sh', 'frog', body('frog', [['f', 77, 'ʃ'], ['ɹ', 100], ['ɑ', 100], ['g', 100]], 98), 'right'],
  ['freng, f 78 heard as t', 'freng', body('freng', [['f', 78, 't'], ['ɹ', 95], ['ɛ', 100], ['ŋ', 100]], 92), 'right'],
  ['frung, f 89 heard as t', 'frung', body('frung', [['f', 89, 't'], ['ɹ', 100], ['ʌ', 100], ['ŋ', 100]], 98), 'right'],
  ['black read well', 'black', body('black', [['b', 100], ['l', 100], ['æ', 100], ['k', 100]], 100), 'right'],
  ['lack for black, b 88 heard as l', 'black', body('black', [['b', 88, 'l'], ['l', 100], ['æ', 100], ['k', 100]], 99), 'miss'],
  ['lack for black, b 91 heard as l', 'black', body('black', [['b', 91, 'l'], ['l', 100], ['æ', 100], ['k', 100]], 99), 'miss'],
  ['lack for black, heard "lack", b 95', 'black', body('lack', [['b', 95, 'l'], ['l', 100], ['æ', 100], ['k', 100]], 95), 'miss'],
  ['lack for black, b 78 heard as g, l 92', 'black', body('black', [['b', 78, 'g'], ['l', 92], ['æ', 100], ['k', 100]], 98), 'miss'],
  ['lock for block, b 80 heard as l', 'block', body('block', [['b', 80, 'l'], ['l', 99], ['ɑ', 100], ['k', 100]], 99), 'miss'],
  ['link for blink, b 58 heard as l', 'blink', body('blink', [['b', 58, 'l'], ['l', 64], ['ɪ', 100], ['ŋ', 100], ['k', 100]], 94), 'miss'],
  ['plack for black, b 85 heard as p', 'black', body('black', [['b', 85, 'p'], ['l', 100], ['æ', 100], ['k', 100]], 96), 'swap'],
  ['dlack for black, b 85 heard as d', 'black', body('black', [['b', 85, 'd'], ['l', 100], ['æ', 100], ['k', 100]], 96), 'swap'],
  ['vrog for frog, f 85 heard as v', 'frog', body('frog', [['f', 85, 'v'], ['ɹ', 100], ['ɑ', 100], ['g', 100]], 96), 'swap'],
  ['glap for clap, k 85 heard as g', 'clap', body('clap', [['k', 85, 'g'], ['l', 100], ['æ', 100], ['p', 100]], 96), 'swap'],
  ['frog, f 80 heard as sh, r only 94', 'frog', body('frog', [['f', 80, 'ʃ'], ['ɹ', 94], ['ɑ', 100], ['g', 100]], 98), 'miss'],
  ['frog, f 70 heard as sh', 'frog', body('frog', [['f', 70, 'ʃ'], ['ɹ', 100], ['ɑ', 100], ['g', 100]], 97), 'miss'],
  ['back for black, l 10', 'black', body('back', [['b', 95], ['l', 10, 'æ'], ['æ', 98], ['k', 95]], 70), 'miss'],
  ['rog for frog, f 20 heard as r', 'frog', body('rog', [['f', 20, 'ɹ'], ['ɹ', 92], ['ɑ', 98], ['g', 95]], 72), 'miss'],
];
let bad = 0;
for (const mode of ['plain', 'grace', 'spanish']) {
  console.log(`== ${mode}`);
  for (const [label, t, b, want] of C) {
    const r = (sp: any) => sp.scoreAzureWord(b, t, ['freng', 'frung'].includes(t), { pattern: t.slice(0, 2), grace: mode === 'grace', profile: null, spanishL1: mode === 'spanish' }).outcome;
    const a = r(o), c = r(n);
    // Grace mode lets a swapped first letter pass at 84 or more (older rule, not S-103): there a swap only has to stay the same.
    const ok = want === 'right' ? c === 'match' : want === 'swap' && mode === 'grace' ? c === a : c !== 'match';
    if (!ok) bad++;
    console.log(`${ok ? 'OK ' : 'BAD'} ${label.padEnd(40)} before=${a.padEnd(5)} after=${c.padEnd(5)} want=${want}`);
  }
}
console.log(`${bad} problem(s)`);
