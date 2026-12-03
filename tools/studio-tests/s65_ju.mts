const [, , p] = process.argv;
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const sp = await import(p);
const B = (heard: string, acc: number, phs: [string, number, string?][]) => ({ ok: true, status: 'Success', heard,
  score: { accuracy: acc, pron: acc, completeness: 100 },
  word: { w: heard, accuracy: acc, error: 'None', phonemes: phs.map(([q, s, alt]) => ({ p: q, score: s, best: alt ? [{ p: alt, score: 100 }, { p: q, score: s }] : [{ p: q, score: s }] })) } });
const cases: [string, string, any][] = [
  ['cube read (ju token)', 'cube', B('cube', 92, [['k', 95], ['ju', 92], ['b', 93]])],
  ['cub for cube (ju token)', 'cube', B('cub', 48, [['k', 95], ['ju', 20, 'ʌ'], ['b', 93]])],
  ['cab for cube (ju token)', 'cube', B('cab', 45, [['k', 95], ['ju', 15, 'æ'], ['b', 93]])],
  ['cut for cute (ju token)', 'cute', B('cut', 48, [['k', 95], ['ju', 20, 'ʌ'], ['t', 93]])],
  ['hub for hube rune (ju token)', 'hube', B('hub', 48, [['h', 95], ['ju', 20, 'ʌ'], ['b', 93]])],
];
for (const [l, t, b] of cases) {
  const r = sp.scoreAzureWord(b, t, t === 'hube', { pattern: 'u_e', grace: false, profile: null, spanishL1: false });
  console.log(l.padEnd(32), r.outcome, '|', r.diagnostic?.kind, '|', r.note);
}
