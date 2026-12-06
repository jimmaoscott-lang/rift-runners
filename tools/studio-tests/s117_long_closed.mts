(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const [, , ...paths] = process.argv;
const mods = [] as any[]; for (const p of paths) mods.push(await import(p));
const ph = (p: string, score: number, top?: string, s2?: number) => ({ p, score, best: top && top !== p ? [{ p: top, score: 100 }, { p, score: s2 ?? score }] : [{ p, score }] });
const mk = (heard: string, acc: number, phs: any[]) => ({ ok: true, status: 'Success', heard, score: { accuracy: acc, pron: acc, completeness: 100 }, word: { w: heard, accuracy: acc, error: 'None', phonemes: phs } });
const cases: [string, string, any][] = [
 ['old right', 'old', mk('old', 92, [ph('oʊ', 95), ph('l', 90), ph('d', 92)])],
 ['odd said for old (log: male ref=ɑ)', 'old', mk('old', 58, [ph('ɑ', 47), ph('l', 37, 'ɑ'), ph('d', 56)])],
 ['odd said, ref oʊ heard ɑ', 'old', mk('odd', 60, [ph('oʊ', 30, 'ɑ', 90), ph('l', 60), ph('d', 80)])],
 ['kind right', 'kind', mk('kind', 94, [ph('k', 95), ph('aɪ', 94), ph('n', 92), ph('d', 90)])],
 ['kind with short i (kihnd)', 'kind', mk('kind', 80, [ph('k', 95), ph('aɪ', 30, 'ɪ', 90), ph('n', 92), ph('d', 90)])],
 ['kind ref wrongly ɪ, heard ɪ', 'kind', mk('kind', 80, [ph('k', 95), ph('ɪ', 90), ph('n', 92), ph('d', 90)])],
 ['kin for kind', 'kind', mk('kin', 70, [ph('k', 95), ph('aɪ', 40, 'ɪ', 90), ph('n', 92), ph('d', 10)])],
 ['most right', 'most', mk('most', 93, [ph('m', 95), ph('oʊ', 95), ph('s', 90), ph('t', 90)])],
 ['most as "must"', 'most', mk('must', 60, [ph('m', 95), ph('oʊ', 20, 'ʌ', 90), ph('s', 90), ph('t', 90)])],
 ['cold as "cot"', 'cold', mk('cot', 50, [ph('k', 95), ph('oʊ', 30, 'ɑ', 90), ph('l', 15), ph('d', 10, 't', 90)])],
];
for (const [name, target, res] of cases) {
  const outs = mods.map((m) => ['plain', 'grace'].map((mode) => m.scoreAzureWord(res, target, false, { pattern: 'long_closed', grace: mode === 'grace', profile: null, spanishL1: false }).outcome).join('/'));
  console.log(name.padEnd(40), outs.join('   '));
}
