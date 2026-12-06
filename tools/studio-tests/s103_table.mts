// New S-103 check, step 2: runs AI Studio's 92 benchmark readings (rows.json from s103_table.py) through one or more
// copies of the Studio's scoreAzureWord and prints the outcome for each, plus a summary.
// Usage (from the Studio clone): node_modules/.bin/tsx s103_table.mts ROWS.json SPEECH_A.ts [SPEECH_B.ts ...]
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const fs = await import('fs');
const [, , rowsPath, ...speechPaths] = process.argv;
const rows = JSON.parse(fs.readFileSync(rowsPath, 'utf8'));
const mods = [] as any[];
for (const p of speechPaths) mods.push(await import(p));
const mk = (r: any) => {
  const phs = r.ipa.map((p: string, i: number) => {
    if (i === 0) return { p, score: r.lead, best: r.leadTop === p ? [{ p, score: r.lead }] : [{ p: r.leadTop, score: 100 }, { p, score: r.lead }] };
    if (i === 1) return { p, score: r.liq, best: r.liqTop === p ? [{ p, score: r.liq }] : [{ p: r.liqTop, score: 100 }, { p, score: r.liq }] };
    return { p, score: 100, best: [{ p, score: 100 }] };
  });
  return { ok: true, status: 'Success', heard: r.heard, score: { accuracy: r.acc, pron: r.acc, completeness: 100 },
    word: { w: r.heard, accuracy: r.acc, error: 'None', phonemes: phs } };
};
const modes = (process.env.MODES || 'plain').split(',');
for (const mode of modes) {
  const tally = mods.map(() => ({ right: 0, wrongPass: 0, falseMiss: 0, baseAgree: 0 }));
  console.log(`== mode ${mode}`);
  for (const r of rows) {
    const outs = mods.map((sp, k) => {
      const o = sp.scoreAzureWord(mk(r), r.target, ['freng', 'frung', 'fraff', 'grank', 'grong', 'clitch'].includes(r.target),
        { pattern: r.target.slice(0, 2), grace: mode === 'grace', profile: null, spanishL1: mode === 'spanish' }).outcome;
      const t = tally[k];
      if (o === r.base) t.baseAgree++;
      if (r.kind === 'correct') { if (o === 'match') t.right++; else t.falseMiss++; }
      else { if (o === 'match') t.wrongPass++; else t.right++; }
      return o;
    });
    const flag = outs.some((o) => o !== outs[0]) || (r.kind === 'dropped' && outs.includes('match')) ? ' <<' : '';
    if (process.env.ALL || flag || outs.some((o) => (r.kind === 'correct') !== (o === 'match')))
      console.log(`${(r.said === r.target ? r.said : r.said + '->' + r.target).padEnd(14)} ${r.profile.padEnd(10)} lead ${String(r.lead).padStart(3)} ${r.leadTop.padEnd(2)} liq ${String(r.liq).padStart(3)} ${r.liqTop.padEnd(2)} acc ${r.acc}  table=${r.base.padEnd(5)} ${outs.join(' ')}${flag}`);
  }
  tally.forEach((t, k) => console.log(`[${k}] ${speechPaths[k].split('/').slice(-2).join('/')}: right ${t.right}/92, dropped-letter passes ${t.wrongPass}, correct readings missed ${t.falseMiss}, agrees with AI Studio's table ${t.baseAgree}/92`));
}
