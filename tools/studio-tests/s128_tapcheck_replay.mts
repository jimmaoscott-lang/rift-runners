// S-128: replays every saved mic try with the Spanish fit on and lists the ones that become tap checks.
// Usage: node_modules/.bin/tsx s128_tapcheck_replay.mts [studio folder, default /home/claude/rift-runners-studio]
// Expected on f9aa406 plus S-128: tries 517, tap checks 16 (short_i_e 12, short_a_o 2, sh_ch 2).
const STUDIO = process.argv[2] || '/home/claude/rift-runners-studio';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const fs = await import('fs');
const sp = await import(STUDIO + '/src/lib/speech.ts');
const tc = await import(STUDIO + '/src/lib/tapCheck.ts');
const L = await import(STUDIO + '/src/data/level1.ts');
const files = fs.readdirSync(new URL('./mic-fixtures', import.meta.url).pathname).map(f => new URL('./mic-fixtures/' + f, import.meta.url).pathname);
let n = 0, checks = 0; const rows: string[] = [];
const kinds: Record<string, number> = {};
for (const f of files) {
  const data = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const t of data.tries || []) {
    if (!t.azure?.body) continue;
    n++;
    const lid = String(t.id || '').split(':')[0];
    const lv = (L as any).LEVELS[lid];
    const locks = lv ? lv.vowels : [];
    const isRune = t.kind === 'rune';
    const fit = sp.scoreAzureWord(t.azure.body, t.word, isRune, { pattern: t.pattern, grace: false, profile: null, spanishL1: true });
    const plain = sp.scoreAzureWord(t.azure.body, t.word, isRune, { pattern: t.pattern, grace: false, profile: null, spanishL1: false });
    const d = tc.decideTapCheck({ target: t.word, isRune, pattern: t.pattern, taughtPatterns: locks, spanishL1: true, fitScore: fit, plainScore: fit.outcome === 'match' ? plain : null });
    if (d) {
      checks++; kinds[d.reason] = (kinds[d.reason] || 0) + 1;
      rows.push([lid, t.word, 'fit:' + fit.outcome, 'plain:' + plain.outcome, d.reason, d.expected + '>' + d.heard, 'partner:' + d.partner + (tc.TAP_CHECK_PARTNERS.includes(d.partner) ? '(list)' : '(3 choices)'), 'then:' + t.outcome, 'mark:' + (t.mark || '-'), (t.myNote || '').slice(0, 40)].join('\t'));
    }
  }
}
console.log('tries', n, 'tap checks', checks, kinds);
console.log(rows.join('\n'));
