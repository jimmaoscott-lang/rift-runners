// S-64 check: made-up Azure results through old and new scoreAzureWord.
// Usage: tsx s64_speech.mts OLD_SPEECH NEW_SPEECH
const [, , oldPath, newPath] = process.argv;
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

// [label, target, pattern, isRune, body, expected new outcome ('right'|'miss'|'any')]
const cases: [string, string, string, boolean, any, string][] = [
  // New patterns (must behave as the prompt says)
  ['theme read with long e', 'theme', 'e_e', false, body('theme', [['θ', 95], ['i', 92], ['m', 95]]), 'right'],
  ['these read well', 'these', 'e_e', false, body('these', [['ð', 95], ['i', 94], ['z', 92]]), 'right'],
  ['them heard for theme, weak long e', 'theme', 'e_e', false, body('them', [['θ', 95], ['ɛ', 60, 'ɛ', 100], ['m', 95]], 70), 'miss'],
  ['theme heard with short e', 'theme', 'e_e', false, body('theme', [['θ', 95], ['i', 30, 'ɛ', 100], ['m', 95]], 60), 'miss'],
  ['cube read j + u', 'cube', 'u_e', false, body('cube', [['k', 95], ['j', 90], ['u', 92], ['b', 93]]), 'right'],
  ['cub for cube', 'cube', 'u_e', false, body('cub', [['k', 95], ['ʌ', 70, 'ʌ', 100], ['b', 93]], 70), 'miss'],
  ['tube read with u', 'tube', 'u_e', false, body('tube', [['t', 95], ['u', 92], ['b', 93]]), 'right'],
  ['tub for tube', 'tube', 'u_e', false, body('tub', [['t', 95], ['ʌ', 70, 'ʌ', 100], ['b', 93]], 70), 'miss'],
  ['use read', 'use', 'u_e', false, body('use', [['j', 90], ['u', 92], ['z', 90]]), 'right'],
  ['rule read', 'rule', 'u_e', false, body('rule', [['ɹ', 92], ['u', 92], ['l', 90]]), 'right'],
  ['zede rune read', 'zede', 'e_e', true, body('zede', [['z', 92], ['i', 92], ['d', 92]]), 'right'],
  ['zed for zede', 'zede', 'e_e', true, body('zed', [['z', 92], ['ɛ', 60, 'ɛ', 100], ['d', 92]], 70), 'miss'],
  // Regression: World 3 Level 1 and 2 silent e words, old and new must agree
  ['cake read', 'cake', 'a_e', false, body('cake', [['k', 95], ['eɪ', 92], ['k', 93]]), 'same'],
  ['cap for cape', 'cape', 'a_e', false, body('cap', [['k', 95], ['æ', 60, 'æ', 100], ['p', 93]], 70), 'same'],
  ['bike read', 'bike', 'i_e', false, body('bike', [['b', 95], ['aɪ', 92], ['k', 93]]), 'same'],
  ['bit for bite', 'bite', 'i_e', false, body('bit', [['b', 95], ['ɪ', 60, 'ɪ', 100], ['t', 93]], 70), 'same'],
  ['pine read', 'pine', 'i_e', false, body('pine', [['p', 95], ['aɪ', 92], ['n', 93]]), 'same'],
  ['hope read', 'hope', 'o_e', false, body('hope', [['h', 95], ['oʊ', 92], ['p', 93]]), 'same'],
  ['hop for hope', 'hope', 'o_e', false, body('hop', [['h', 95], ['ɑ', 60, 'ɑ', 100], ['p', 93]], 70), 'same'],
  ['stone read', 'stone', 'o_e', false, body('stone', [['s', 95], ['t', 95], ['oʊ', 92], ['n', 93]]), 'same'],
  ['ride read', 'ride', 'i_e', false, body('ride', [['ɹ', 92], ['aɪ', 92], ['d', 93]]), 'same'],
  // Regression: short vowel words
  ['pen read', 'pen', 'e', false, body('pen', [['p', 95], ['ɛ', 92], ['n', 93]]), 'same'],
  ['pin heard for pen (pin/pen)', 'pen', 'e', false, body('pin', [['p', 95], ['ɪ', 70, 'ɪ', 100], ['n', 93]], 80), 'same'],
  ['them read', 'them', 'e', false, body('them', [['ð', 95], ['ɛ', 92], ['m', 93]]), 'same'],
];

let bad = 0;
for (const [label, target, pattern, rune, b, want] of cases) {
  const opts = (sp: any) => ({ pattern, grace: false, profile: null, spanishL1: false });
  const o = oldSp.scoreAzureWord(b, target, rune, opts(oldSp)).outcome;
  const n = newSp.scoreAzureWord(b, target, rune, opts(newSp)).outcome;
  const g = newSp.scoreAzureWord(b, target, rune, { pattern, grace: true, profile: null, spanishL1: false }).outcome;
  let ok: boolean;
  if (want === 'same') ok = o === n;
  else ok = (want === 'right' ? n === 'match' : n !== 'match');
  if (!ok) bad++;
  console.log([ok ? 'OK ' : 'BAD', label.padEnd(34), 'old=' + o, 'new=' + n, 'grace=' + g, 'want=' + want].join('  '));
}
console.log(bad ? `${bad} problem(s)` : 'all cases as expected');
