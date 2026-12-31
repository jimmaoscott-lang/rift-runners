// The names the teacher page shows (levels, patterns, towers, creatures), read from the game's own data so they always match it.
//   cd <Studio folder> && node_modules/.bin/tsx <this file> > <this repo>/tools/apps-script/report/src/names.json
const L: any = await import(`${process.cwd()}/src/data/level1.ts`);
const levels = L.LEVEL_ORDER.map((id: string) => [id, L.LEVELS[id].name]);
// Every pattern: [long name for the student page, short name for the class page].
const OWN: Record<string, [string, string]> = {
  floss: ['ff, ll, ss as in hill', 'ff/ll/ss'], ea_short: ['ea as in head', 'ea as in head'], st_end: ['-st as in mist', 'ending -st'], sk_end: ['-sk as in desk', 'ending -sk'],
  soft_c: ['soft c as in ice', 'soft c'], soft_g: ['soft g and dge as in page', 'soft g'], u_e: ['u_e as in cube', 'u_e'], u_e_oo: ['u_e as in rule', 'u_e as in rule'],
  long_closed: ['long i and o as in kind', 'long i and o'], kn_wr: ['silent k and w as in knot', 'silent k and w'], w_rule: ['the w rule as in war', 'the w rule'],
  y_i: ['y as in fly', 'y as in fly'], y_e: ['y as in happy', 'y as in happy'], multi3: ['long words as in fantastic', 'long words'],
};
const patterns: Record<string, [string, string]> = {};
for (const [k, r] of Object.entries(L.PATTERN_RULES) as any) {
  const low = r.label.replace(/ \((?!-).*\)$/, '').replace(/^[A-Z](?=[a-z])/, (c: string) => c.toLowerCase());
  if (OWN[k]) patterns[k] = OWN[k];
  else if (/^[aeiou]$/.test(k)) patterns[k] = [`short ${k}`, `short ${k}`];
  else if (/digraph|blend|ending|Vowel|^[a-z]{2,3}$|Long|Double [flsz]/.test(r.label) && /^(-?[a-z]{2,3}|[aeiou]_e|str)$/.test(r.shortLabel) && k.length <= 6 && !/^(ed|ing|dbl)$/.test(k)) {
    const s = k === 'blend3' ? 'three-letter blends' : r.shortLabel;
    patterns[k] = [`${s} as in ${r.word}`, s];
  } else patterns[k] = [`${low} as in ${r.word}`, low];
}
const pick = (o: any, key: string) => Object.fromEntries(Object.entries(o).map(([k, v]: any) => [k, v[key]]));
console.log(JSON.stringify({ levels, patterns, towers: pick(L.DEFENDERS, 'shortName'), creatures: pick(L.CREATURES, 'name') }));
