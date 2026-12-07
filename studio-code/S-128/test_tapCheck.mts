// Claude's checks for tapCheck.ts (S-128). Run from a Studio copy that has src/lib/tapCheck.ts:
//   node_modules/.bin/tsx <path>/test_tapCheck.mts <path to src/lib/tapCheck.ts>
const tc = await import(process.argv[2]);
let fails = 0;
const eq = (name: string, got: any, want: any) => {
  const ok = JSON.stringify(got) === JSON.stringify(want);
  if (!ok) fails++;
  console.log((ok ? 'PASS ' : 'FAIL ') + name + (ok ? '' : `  got ${JSON.stringify(got)} want ${JSON.stringify(want)}`));
};
const match = { outcome: 'match', diagnostic: { kind: 'pass' } };
const dg = (e: string, h: string) => ({ outcome: 'miss', diagnostic: { kind: 'digraph_swap', expected: e, heard: h } });
const vs = (e: string, h: string) => ({ outcome: 'miss', diagnostic: { kind: 'vowel_swap', expected: e, heard: h } });
const run = (target: string, pattern: string, taught: string[], fit: any, plain: any, spanish = true) =>
  tc.decideTapCheck({ target, pattern, taughtPatterns: taught, spanishL1: spanish, fitScore: fit, plainScore: plain });
const p = (r: any) => (r ? r.partner : null);

eq('ship said chip, level teaches sh', p(run('ship', 'sh', ['sh', 'ch'], match, dg('sh', 'ch'))), 'chip');
eq('chop said shop, level teaches ch', p(run('chop', 'ch', ['sh', 'ch'], match, dg('ch', 'sh'))), 'shop');
eq('match said mash, level teaches tch', p(run('match', 'tch', ['ng', 'nk', 'tch', 'floss'], match, dg('ch', 'sh'))), 'mash');
eq('ship in a level that does not teach sh: fit accepts', run('ship', 'sh', ['bl', 'cl', 'fr', 'gr'], match, dg('sh', 'ch')), null);
eq('Spanish fit off: never', run('ship', 'sh', ['sh', 'ch'], match, dg('sh', 'ch'), false), null);
eq('plain score also passes: no tap check', run('ship', 'sh', ['sh', 'ch'], match, match), null);
eq('thin said tin', p(run('thin', 'th', ['th', 'wh', 'ck'], match, dg('th', 't'))), 'tin');
eq('thin said fin', p(run('thin', 'th', ['th', 'wh', 'ck'], match, dg('th', 'f'))), 'fin');
eq('that said dat', p(run('that', 'th', ['th', 'wh', 'ck'], match, dg('th', 'd'))), 'dat');
eq('th heard as k is no Spanish swap', run('thin', 'th', ['th'], match, dg('th', 'k')), null);
eq('word with both sh and ch: unclear, none', run('chash', 'sh', ['sh', 'ch'], match, dg('sh', 'ch')), null);
eq('ch pattern but heard th: none', run('chip', 'ch', ['sh', 'ch'], match, dg('ch', 'th')), null);
eq('sit said set', p(run('sit', 'i', ['e', 'i'], vs('short i', 'short e'), null)), 'set');
eq('hot said hat', p(run('hot', 'o', ['o', 'u'], vs('short o', 'short a'), null)), 'hat');
eq('cat said cot', p(run('cat', 'a', ['a', 'i'], vs('short a', 'short o'), null)), 'cot');
eq('pin said pen: pin and pen rule, none', run('pin', 'i', ['e', 'i'], vs('short i', 'short e'), null), null);
eq('hem said him: none', run('hem', 'e', ['e', 'i'], vs('short e', 'short i'), null), null);
eq('cut said cat: not a pair', run('cut', 'u', ['o', 'u'], vs('short u', 'short a'), null), null);
eq('sit said sat: not a pair', run('sit', 'i', ['a', 'i'], vs('short i', 'short a'), null), null);
eq('silent e word: none', run('cape', 'a_e', ['a_e'], vs('short a', 'short o'), null), null);
eq('vowel team: none', run('boat', 'o', ['o'], vs('short o', 'short a'), null), null);
eq('borderline vowel miss: normal miss', run('sit', 'i', ['i'], { outcome: 'miss', diagnostic: { kind: 'borderline', expected: 'short i', heard: 'short e' } }, null), null);
eq('consonant miss: normal miss', run('sit', 'i', ['i'], { outcome: 'miss', diagnostic: { kind: 'consonant', expected: 's', heard: 'z' } }, null), null);
eq('nothing heard: none', run('sit', 'i', ['i'], { outcome: 'nothing', diagnostic: { kind: 'quiet' } }, null), null);
eq('reason sh_ch', run('ship', 'sh', ['sh', 'ch'], match, dg('sh', 'ch'))?.reason, 'sh_ch');
eq('reason short_i_e', run('sit', 'i', ['i'], vs('short i', 'short e'), null)?.reason, 'short_i_e');
eq('target keeps the word text', run('Ship', 'sh', ['sh'], match, dg('sh', 'ch'))?.target, 'Ship');
const t = run('ship', 'sh', ['sh', 'ch'], match, dg('sh', 'ch'));
eq('choices: listed partner with clip', tc.tapCheckChoices(t, ['shop', 'chap'], () => true), ['ship', 'chip']);
eq('choices: no clip, word options', tc.tapCheckChoices(t, ['shop', 'chap'], () => false), ['ship', 'shop', 'chap']);
const u = run('rush', 'sh', ['sh', 'ch'], match, dg('sh', 'ch'));
eq('choices: partner not on the list, word options', tc.tapCheckChoices(u, ['rash', 'rug'], () => true), ['rush', 'rash', 'rug']);
eq('partner list is lowercase letters, no repeats', tc.TAP_CHECK_PARTNERS.every((w: string) => /^[a-z]+$/.test(w)) && new Set(tc.TAP_CHECK_PARTNERS).size === tc.TAP_CHECK_PARTNERS.length, true);
console.log(fails ? `${fails} FAILED` : 'ALL PASS');
