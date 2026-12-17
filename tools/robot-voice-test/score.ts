import { scoreAzureWord } from '../studio/src/lib/speech';
import * as L from '../studio/src/data/level1';
import { readFileSync, writeFileSync } from 'fs';
const all: any[] = [];
for (const v of Object.values(L) as any[]) if (Array.isArray(v)) for (const e of v) if (e && typeof e.w === 'string' && e.kind) all.push(e);
const find = (w: string) => all.filter((e) => e.w === w).sort((a, b) => (b.pattern ? 1 : 0) - (a.pattern ? 1 : 0))[0];
const rows = readFileSync('results.jsonl', 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const out: any[] = [];
for (const r of rows) {
  const e = find(r.target);
  if (!e) { out.push({ ...r, game: 'NO-ENTRY' }); continue; }
  if (!r.json || r.json.ok === false) { out.push({ ...r, json: undefined, game: 'ERR ' + (r.json?.error || r.http) }); continue; }
  const s = scoreAzureWord(r.json, e.w, e.kind === 'rune', { pattern: e.pattern, vowelSound: e.vowelSound });
  out.push({ target: r.target, said: r.said, ok: r.ok, voice: r.voice, kind: e.kind, heard: r.json.heard, game: s.outcome, note: s.note });
}
writeFileSync('scored.json', JSON.stringify(out, null, 1));
