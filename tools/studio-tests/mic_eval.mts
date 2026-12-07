// Scores every marked mic try (fixtures with Mr. Scott's marks) through one or more copies of speech.ts.
// Truth per try: said right = (game outcome then was match) === (mark was right).
// Usage: node_modules/.bin/tsx mic_eval.mts SPEECH_A.ts [SPEECH_B.ts] -- FIXTURE.json [FIXTURE.json ...]
// env MODES=plain,grace,spanish (default plain). Prints wrong calls per copy and every try whose call changes.
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const fs = await import('fs');
const args = process.argv.slice(2);
const cut = args.indexOf('--');
const speechPaths = args.slice(0, cut);
const fixtures = args.slice(cut + 1);
const mods = [] as any[];
for (const p of speechPaths) mods.push(await import(p));
const tries: any[] = [];
for (const f of fixtures) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const t of d.tries) {
    if (!t.azure?.body) continue;
    if (t.mark !== 'right' && t.mark !== 'wrong') continue;
    if (t.outcome !== 'match' && t.outcome !== 'miss') continue;
    if (t.tapOnly) continue; // tap only in the game; the mic page still lets him speak it
    t._saidRight = (t.outcome === 'match') === (t.mark === 'right');
    t._src = f.split('/').pop()!.replace('.json', '') + '@' + (t.gameBuild || d.gameBuild);
    tries.push(t);
  }
}
const modes = (process.env.MODES || 'plain').split(',');
for (const mode of modes) {
  console.log(`\n== mode ${mode}, ${tries.length} marked tries (tap-only words skipped)`);
  const tally = mods.map(() => ({ ok: 0, falseMiss: 0, falsePass: 0 }));
  const lines: string[] = [];
  for (const t of tries) {
    const outs = mods.map((sp, k) => {
      const r = sp.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', {
        pattern: t.pattern, grace: mode === 'grace', profile: null, spanishL1: mode === 'spanish',
      });
      const o = r.glitchRedo ? 'redo' : r.outcome;
      const tl = tally[k];
      if (o === 'redo') { /* free redo: neither right nor wrong */ }
      else if ((o === 'match') === t._saidRight) tl.ok++;
      else if (t._saidRight) tl.falseMiss++;
      else tl.falsePass++;
      return { o, note: r.note };
    });
    const changed = outs.some((x) => x.o !== outs[0].o);
    const wrongLast = outs[outs.length - 1].o !== 'redo' && (outs[outs.length - 1].o === 'match') !== t._saidRight;
    if (changed || (process.env.WRONG && wrongLast)) {
      lines.push(`${changed ? 'CHG' : '   '} ${t._src.padEnd(24)} ${t.time.slice(5, 19)} ${t.word.padEnd(7)} said ${t._saidRight ? 'right' : 'WRONG'}${t.myNote ? ' (' + t.myNote + ')' : ''}  ${outs.map((x) => x.o).join(' -> ')}  | ${outs[outs.length - 1].note}`);
    }
  }
  lines.forEach((l) => console.log(l));
  tally.forEach((t, k) => console.log(`[${k}] ${speechPaths[k].split('/').pop()}: right ${t.ok}, correct readings missed ${t.falseMiss}, misreads passed ${t.falsePass}`));
}
