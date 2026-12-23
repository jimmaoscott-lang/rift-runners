import * as fs from 'node:fs'; import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S = await import(path.join(process.cwd(), 'src/lib/speech.ts')) as any;
const rows = fs.readFileSync(process.env.RES!, 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const seen = new Map<string, any>(); for (const r of rows) if (r.json?.word || !seen.has(r.file)) seen.set(r.file, r);
const out: any[] = [];
for (const r of seen.values()) {
  const j = r.json; const b: any = { level: r.level, world: r.world, target: r.target, said: r.said, ok: r.ok, voice: r.voice, kind: r.kind, pattern: r.pattern, noSpeak: r.noSpeak, phon: r.phon };
  if (!j || !j.word) { out.push({ ...b, game: 'ERR', note: JSON.stringify(j).slice(0, 120) }); continue; }
  const s = S.scoreAzureWord(j, r.target, r.kind === 'rune', { pattern: r.pattern, vowelSound: r.vowelSound || undefined, spanishL1: false });
  out.push({ ...b, heard: j.heard, acc: Math.round(j.word.accuracy), game: s.outcome, dk: s.diagnostic?.kind, note: s.note, ph: (j.word.phonemes || []).map((q: any) => `${q.p}${Math.round(q.score)}(${q.best?.[0]?.p ?? ''})`).join(' ') });
}
fs.writeFileSync(process.env.OUT!, JSON.stringify(out, null, 1)); console.log(out.length, 'scored');
