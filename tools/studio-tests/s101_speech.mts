// S-101 check: made-up Azure results for ng, nk, tch, double letters and end blends,
// through the speech.ts before S-101 (OLD) and after (NEW). Also checks inferWordPatterns
// on the new words and on every word that existed before S-101, and getPatternRule.
// Usage (from the Studio clone): node_modules/.bin/tsx s101_speech.mts OLD_SPEECH NEW_SPEECH NEW_LEVEL1 OLD_LEVEL1
const [, , oldPath, newPath, levelPath, oldLevelPath] = process.argv;
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const oldSp = await import(oldPath);
const newSp = await import(newPath);

type Ph = [string, number, string?, number?]; // phoneme, score, best alt, alt score
function body(heard: string, phs: Ph[], acc = 90) {
  return {
    ok: true, status: 'Success', heard,
    score: { accuracy: acc, pron: acc, completeness: 100 },
    word: {
      w: heard, accuracy: acc, error: 'None',
      phonemes: phs.map(([p, s, alt, as]) => ({
        p, score: s,
        best: alt ? [{ p: alt, score: as ?? 100 }, { p, score: s }] : [{ p, score: s }],
      })),
    },
  };
}

// [label, target, pattern, isRune, body, want: right | miss | same]
const cases: [string, string, string, boolean, any, string][] = [
  ['sing read well', 'sing', 'ng', false, body('sing', [['s', 95], ['ɪ', 92], ['ŋ', 92]]), 'right'],
  ['sin for sing', 'sing', 'ng', false, body('sin', [['s', 95], ['ɪ', 92], ['ŋ', 40, 'n', 100]], 75), 'miss'],
  ['sin for sing, ng 60', 'sing', 'ng', false, body('sin', [['s', 95], ['ɪ', 92], ['ŋ', 60, 'n', 100]], 80), 'miss'],
  ['thin for thing', 'thing', 'ng', false, body('thin', [['θ', 95], ['ɪ', 92], ['ŋ', 40, 'n', 100]], 75), 'miss'],
  ['length read well', 'length', 'ng', false, body('length', [['l', 95], ['ɛ', 92], ['ŋ', 90], ['θ', 90]]), 'right'],
  ['lenth for length', 'length', 'ng', false, body('lenth', [['l', 95], ['ɛ', 92], ['ŋ', 40, 'n', 100], ['θ', 90]], 75), 'miss'],
  ['think read well', 'think', 'nk', false, body('think', [['θ', 95], ['ɪ', 92], ['ŋ', 90], ['k', 92]]), 'right'],
  ['thin for think', 'think', 'nk', false, body('thin', [['θ', 95], ['ɪ', 92], ['ŋ', 40, 'n', 100], ['k', 5]], 60), 'miss'],
  ['thing for think', 'think', 'nk', false, body('thing', [['θ', 95], ['ɪ', 92], ['ŋ', 92], ['k', 10]], 70), 'miss'],
  ['sing for sink', 'sink', 'nk', false, body('sing', [['s', 95], ['ɪ', 92], ['ŋ', 92], ['k', 10]], 70), 'miss'],
  ['bank read well', 'bank', 'nk', false, body('bank', [['b', 95], ['æ', 92], ['ŋ', 90], ['k', 92]]), 'right'],
  ['match read well', 'match', 'tch', false, body('match', [['m', 95], ['æ', 92], ['tʃ', 92]]), 'right'],
  ['mash for match', 'match', 'tch', false, body('mash', [['m', 95], ['æ', 92], ['tʃ', 40, 'ʃ', 100]], 75), 'miss'],
  ['hash for hatch', 'hatch', 'tch', false, body('hash', [['h', 95], ['æ', 92], ['tʃ', 40, 'ʃ', 100]], 75), 'miss'],
  ['hill read well', 'hill', 'floss', false, body('hill', [['h', 95], ['ɪ', 92], ['l', 92]]), 'right'],
  ['moss read well', 'moss', 'floss', false, body('moss', [['m', 95], ['ɑ', 92], ['s', 92]]), 'right'],
  ['help read well', 'help', 'lp', false, body('help', [['h', 95], ['ɛ', 92], ['l', 90], ['p', 92]]), 'right'],
  ['held for help', 'help', 'lp', false, body('held', [['h', 95], ['ɛ', 92], ['l', 90], ['p', 10, 'd', 100]], 70), 'miss'],
  ['next read well', 'next', 'xt', false, body('next', [['n', 95], ['ɛ', 92], ['k', 90], ['s', 92], ['t', 90]]), 'right'],
  ['net for next', 'next', 'xt', false, body('net', [['n', 95], ['ɛ', 92], ['k', 5], ['s', 5], ['t', 90]], 60), 'miss'],
  ['desk read well', 'desk', 'sk_end', false, body('desk', [['d', 95], ['ɛ', 92], ['s', 90], ['k', 92]]), 'right'],
  ['mist read well', 'mist', 'st_end', false, body('mist', [['m', 95], ['ɪ', 92], ['s', 90], ['t', 92]]), 'right'],
  ['freng rune read', 'freng', 'ng', true, body('freng', [['f', 95], ['ɹ', 92], ['ɛ', 92], ['ŋ', 90]]), 'right'],
  ['fren for freng', 'freng', 'ng', true, body('fren', [['f', 95], ['ɹ', 92], ['ɛ', 92], ['ŋ', 40, 'n', 100]], 75), 'miss'],
  // Words that existed before S-101: read well, they must still pass
  ['king read well (old word)', 'king', 'k', false, body('king', [['k', 95], ['ɪ', 92], ['ŋ', 90]]), 'right'],
  ['long read well (old word)', 'long', 'o', false, body('long', [['l', 95], ['ɔ', 92], ['ŋ', 90]]), 'right'],
  ['blink read well (old word)', 'blink', 'bl', false, body('blink', [['b', 95], ['l', 92], ['ɪ', 92], ['ŋ', 90], ['k', 92]]), 'right'],
  ['chill read well (old word)', 'chill', 'ch', false, body('chill', [['tʃ', 95], ['ɪ', 92], ['l', 92]]), 'same'],
  ['catch read well (old word)', 'catch', 'a', false, body('catch', [['k', 95], ['æ', 92], ['tʃ', 92]]), 'same'],
  ['shop read well (old word)', 'shop', 'sh', false, body('shop', [['ʃ', 95], ['ɑ', 92], ['p', 92]]), 'same'],
  ['sop for shop (old word)', 'shop', 'sh', false, body('sop', [['ʃ', 40, 's', 100], ['ɑ', 92], ['p', 92]], 70), 'same'],
  ['hand read well (old word)', 'hand', 'nd', false, body('hand', [['h', 95], ['æ', 92], ['n', 92], ['d', 92]]), 'same'],
];

let bad = 0;
for (const [label, target, pattern, rune, b, want] of cases) {
  const o = oldSp.scoreAzureWord(b, target, rune, { pattern, grace: false, profile: null, spanishL1: false }).outcome;
  const n = newSp.scoreAzureWord(b, target, rune, { pattern, grace: false, profile: null, spanishL1: false }).outcome;
  const g = newSp.scoreAzureWord(b, target, rune, { pattern, grace: true, profile: null, spanishL1: false }).outcome;
  const s = newSp.scoreAzureWord(b, target, rune, { pattern, grace: false, profile: null, spanishL1: true }).outcome;
  let ok: boolean;
  if (want === 'same') ok = o === n;
  else if (want === 'right') ok = n === 'match' && g === 'match' && s === 'match';
  else ok = n !== 'match';
  if (!ok) bad++;
  console.log([ok ? 'OK ' : 'BAD', label.padEnd(32), 'old=' + o, 'new=' + n, 'grace=' + g, 'spanish=' + s, 'want=' + want].join('  '));
}

// inferWordPatterns on new words
const inf = newSp.inferWordPatterns;
const expect: [string, string][] = [
  ['sing', 'ng'], ['length', 'ng'], ['think', 'nk'], ['match', 'tch'], ['hill', 'floss'],
  ['help', 'lp'], ['desk', 'sk_end'], ['mist', 'st_end'], ['next', 'xt'], ['gift', 'ft'],
];
for (const [w, k] of expect) {
  const got = inf(w);
  const ok = got.includes(k);
  if (!ok) bad++;
  console.log(`${ok ? 'OK ' : 'BAD'}  inferWordPatterns(${w}) = ${JSON.stringify(got)} (want ${k})`);
}

// Words that existed before S-101: which pick up new pattern keys
const NEWKEYS = ['ng', 'tch', 'floss', 'lp', 'xt', 'sk_end', 'st_end'];
const oldLv = await import(oldLevelPath);
const oldWords = new Set<string>();
for (const [name, v] of Object.entries(oldLv)) {
  if (Array.isArray(v) && /_(REAL_WORDS|RUNES)$/.test(name)) for (const e of v as any[]) { const t = e?.w ?? e?.word; if (t) oldWords.add(String(t).toLowerCase()); }
}
const gained: string[] = [];
for (const w of oldWords) {
  const k = inf(w).filter((x: string) => NEWKEYS.includes(x));
  if (k.length) gained.push(`${w}:${k.join('+')}`);
}
console.log(`Old words (${oldWords.size}) that now also infer a new key: ${gained.length}`);
console.log('  ' + gained.sort().join(', '));

// getPatternRule
const lv = await import(levelPath);
for (const k of ['ng', 'nk', 'tch', 'floss', 'ff', 'll', 'ss', 'lp', 'ft', 'xt', 'sk_end', 'st_end']) {
  const r = lv.getPatternRule(k);
  const ok = r && r.label && r.word;
  if (!ok) bad++;
  console.log(`${ok ? 'OK ' : 'BAD'}  rule ${k}: ${r?.label} | sound=${r?.sound ?? '-'} | word=${r?.word} | ${r?.ruleAudioId}`);
}
console.log(bad ? `${bad} problem(s)` : 'all cases as expected');
