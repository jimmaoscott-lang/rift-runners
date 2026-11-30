// Replays saved mic-test tries through a copy of the Studio's scoreAzureWord.
// Usage (from the Studio clone, after npm install):
//   node_modules/.bin/tsx /path/to/mic_replay.mts /path/to/studio/src/lib/speech.ts /path/to/fixture.json [plain|grace|spanish]
// Columns: time, word, game outcome then, outcome now, Mr. Scott's mark (right = game's call was right), his note, kind, note.
const [, , speechPath, triesPath, mode] = process.argv;
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const fs = await import('fs');
const sp = await import(speechPath);
const data = JSON.parse(fs.readFileSync(triesPath, 'utf8'));
for (const t of data.tries) {
  if (!t.azure?.body) continue;
  const r = sp.scoreAzureWord(t.azure.body, t.word, t.kind === 'rune', {
    pattern: t.pattern, grace: mode === 'grace', profile: null, spanishL1: mode === 'spanish',
  });
  console.log([t.time.slice(11, 19), t.word, t.outcome, r.outcome + (r.glitchRedo ? '(redo)' : ''), t.mark || '-', t.myNote || '', r.diagnostic.kind, r.note].join('\t'));
}
