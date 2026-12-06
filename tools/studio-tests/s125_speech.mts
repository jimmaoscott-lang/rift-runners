// S-125 check: made-up and logged Azure results for the three S-125 speech changes
// (first-sound swap limit 45, ch/sh/tch own sound first, x needs its k), through two copies of speech.ts.
// Usage (from the Studio clone): node_modules/.bin/tsx s125_speech.mts OLD_SPEECH NEW_SPEECH [FIXTURE_2026-12-06.json]
// want: "old>new" for each mode (plain, grace, spanish). Prints OK or BAD per case and a problem count.
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const fs = await import('fs');
const [, , oldPath, newPath, fixturePath] = process.argv;
const oldSp = await import(oldPath);
const newSp = await import(newPath);

const ph = (p: string, score: number, best?: [string, number][]) => ({
  p, score, best: (best || [[p, Math.max(score, 90)]]).map(([q, s]) => ({ p: q, score: s })),
});
const mk = (heard: string, acc: number, phs: any[]) => ({
  ok: true, status: 'Success', heard, score: { accuracy: acc, pron: acc, completeness: 100 },
  word: { w: heard, accuracy: acc, error: 'None', phonemes: phs },
});

type Case = [label: string, word: string, rune: boolean, pattern: string, body: any, want: string];
const cases: Case[] = [
  // First consonant of the word: swap only under 45 now (was 60). Finals and words that start with a vowel keep 60.
  ['peg, p 50 heard h (logged shape)', 'peg', false, 'e', mk('peg', 86, [ph('p', 50, [['h', 100], ['ɛ', 60], ['æ', 54]]), ph('ɛ', 100), ph('g', 85)]), 'miss>match'],
  ['bike, b 54 heard m', 'bike', false, 'i_e', mk('bike', 85, [ph('b', 54, [['m', 100], ['l', 68], ['b', 30]]), ph('aɪ', 78, [['aɪ', 100]]), ph('k', 97)]), 'miss>match'],
  ['wag for tag, t 1 heard w', 'tag', false, 'a', mk('tag', 83, [ph('t', 1, [['w', 100], ['æ', 40]]), ph('æ', 76, [['æ', 100]]), ph('g', 100)]), 'miss>miss'],
  ['mat for bat, b 30 heard m', 'bat', false, 'a', mk('bat', 75, [ph('b', 30, [['m', 100], ['b', 35]]), ph('æ', 95), ph('t', 90)]), 'miss>miss'],
  ['mob for cob, k 0 heard m', 'cob', false, 'o', mk('cob', 58, [ph('k', 0, [['m', 100]]), ph('ɑ', 70, [['ɑ', 100]]), ph('b', 54, [['b', 90]])]), 'miss>miss'],
  ['net heard nep, final t 50 (finals keep 60)', 'net', false, 'e', mk('net', 80, [ph('n', 95), ph('ɛ', 95), ph('t', 50, [['p', 100], ['k', 50]])]), 'miss>miss'],
  ['it heard ip, t 50 (starts with a vowel, keeps 60)', 'it', false, 'i', mk('it', 80, [ph('ɪ', 95), ph('t', 50, [['p', 100], ['k', 50]])]), 'miss>miss'],
  ['red heard ret, final d 41', 'red', false, 'e', mk('red', 71, [ph('ɹ', 79), ph('ɛ', 71, [['ɛ', 100]]), ph('d', 41, [['t', 100], ['d', 50]])]), 'miss>miss'],
  // ch, sh, tch: pass when Azure's first guess is the right sound at 90+ and the sound scored 40+.
  ['jetch, tch 66, tch 93 first', 'jetch', true, 'tch', mk('jetch', 88, [ph('dʒ', 100), ph('ɛ', 100), ph('t', 90, [['t', 100], ['tʃ', 92]]), ph('tʃ', 66, [['tʃ', 93], ['oʊ', 58]])]), 'miss>match'],
  ['jetch, tch 46, tch 92 first', 'jetch', true, 'tch', mk('jetch', 75, [ph('dʒ', 87), ph('ɛ', 100), ph('t', 80, [['t', 100]]), ph('tʃ', 46, [['tʃ', 92], ['oʊ', 62]])]), 'miss>match'],
  ['match, tch 30, tch 95 first (under 40 still misses)', 'match', false, 'tch', mk('match', 70, [ph('m', 95), ph('æ', 95), ph('tʃ', 30, [['tʃ', 95], ['t', 60]])]), 'miss>miss'],
  ['shut, sh 66, sh 92 first', 'shut', false, 'sh', mk('shut', 85, [ph('ʃ', 66, [['ʃ', 92], ['s', 40]]), ph('ʌ', 95), ph('t', 90)]), 'miss>match'],
  ['chip for ship, sh 67 heard ch', 'ship', false, 'sh', mk('ship', 75, [ph('ʃ', 67, [['tʃ', 100], ['ʃ', 67]]), ph('ɪ', 90), ph('p', 90)]), 'miss>miss'],
  ['mash for match, ch 60 heard sh', 'match', false, 'tch', mk('match', 75, [ph('m', 95), ph('æ', 95), ph('tʃ', 60, [['ʃ', 100], ['tʃ', 60]])]), 'miss>miss'],
  ['shin for chin, ch 50 heard sh', 'chin', false, 'ch', mk('chin', 75, [ph('tʃ', 50, [['ʃ', 100], ['tʃ', 50]]), ph('ɪ', 90), ph('n', 90)]), 'miss>miss'],
  // x needs its k: under 70 with no k or g in Azure's guesses fails.
  ['nest for next, k 46 missing', 'next', false, 'xt', mk('next', 87, [ph('n', 100), ph('ɛ', 77, [['ɛ', 100]]), ph('k', 46, [['ɛ', 100], ['s', 100], ['ɪ', 4]]), ph('s', 46, [['s', 100]]), ph('t', 86)]), 'match>miss'],
  ['miss for mix, k 40 missing (old rule already caught it)', 'mix', false, 'i', mk('mix', 80, [ph('m', 95), ph('ɪ', 95), ph('k', 40, [['s', 100], ['ɪ', 50]]), ph('s', 90)]), 'miss>miss'],
  ['miss for mix, k 62 missing', 'mix', false, 'i', mk('mix', 85, [ph('m', 95), ph('ɪ', 95), ph('k', 62, [['s', 100], ['ɪ', 50]]), ph('s', 90)]), 'match>miss'],
  ['mix right, k 60 but k first', 'mix', false, 'i', mk('mix', 85, [ph('m', 95), ph('ɪ', 95), ph('k', 60, [['k', 100], ['t', 40]]), ph('s', 90)]), 'match>match'],
  ['box, k 65, k second', 'box', false, 'o', mk('box', 85, [ph('b', 95), ph('ɑ', 95), ph('k', 65, [['t', 100], ['k', 65]]), ph('s', 90)]), 'match>match'],
  ['next right, k 100', 'next', false, 'xt', mk('next', 95, [ph('n', 100), ph('ɛ', 95), ph('k', 100), ph('s', 95), ph('t', 90)]), 'match>match'],
];

// Logged readings from Mr. Scott's 82d82d1 mic test (fixture 2026-12-06): exact Azure bodies.
if (fixturePath) {
  const t = JSON.parse(fs.readFileSync(fixturePath, 'utf8')).tries;
  const pick = (time: string) => t.find((x: any) => x.time.startsWith(time));
  const logged: [string, string][] = [
    ['2026-12-06T22:12:47', 'miss>match'], // peg read right
    ['2026-12-06T22:35:47', 'miss>match'], // bike read right
    ['2026-12-06T22:53:07', 'miss>match'], // vodge read right
    ['2026-12-06T22:45:15', 'miss>match'], // jetch read right
    ['2026-12-06T22:46:03', 'miss>match'], // jetch read right
    ['2026-12-06T22:46:59', 'miss>match'], // jetch read right
    ['2026-12-06T22:47:46', 'miss>match'], // jetch read right
    ['2026-12-06T22:39:56', 'match>miss'], // nest for next
    ['2026-12-06T22:40:13', 'match>miss'], // nest for next
    ['2026-12-06T22:02:07', 'miss>miss'], // wag for tag
    ['2026-12-06T22:05:21', 'miss>miss'], // mob for cob
    ['2026-12-06T22:48:17', 'miss>miss'], // mess for zess
    ['2026-12-06T22:18:07', 'miss>miss'], // chip for ship
    ['2026-12-06T22:19:40', 'miss>miss'], // ruch for rush
    ['2026-12-06T22:24:58', 'miss>miss'], // match for math
  ];
  for (const [time, want] of logged) {
    const x = pick(time);
    if (!x) { console.log('MISSING logged try', time); continue; }
    cases.push([`logged ${x.word}${x.myNote ? ' (said ' + x.myNote + ')' : ''} ${time.slice(11)}`, x.word, x.kind === 'rune', x.pattern, x.azure.body, want]);
  }
}

let problems = 0;
for (const [label, word, rune, pattern, body, want] of cases) {
  for (const mode of ['plain', 'grace', 'spanish']) {
    const o = (sp: any) => sp.scoreAzureWord(body, word, rune, { pattern, grace: mode === 'grace', profile: null, spanishL1: mode === 'spanish' });
    const a = o(oldSp), b = o(newSp);
    const got = `${a.outcome}>${b.outcome}`;
    // Grace and Spanish modes: the new outcome must match the wanted new outcome, or stay what the old code gave
    // (Spanish mode accepts ch for sh and sh for ch by an earlier decision).
    const okNow = mode === 'plain' ? got === want : b.outcome === want.split('>')[1] || b.outcome === a.outcome;
    if (!okNow) problems++;
    if (mode === 'plain' || !okNow) console.log(`${okNow ? 'OK ' : 'BAD'} ${mode.padEnd(7)} ${label.padEnd(52)} ${got.padEnd(12)} want ${want}  | ${b.note}`);
  }
}
console.log(`${problems} problem(s)`);
