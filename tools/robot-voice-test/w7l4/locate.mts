// S-430 (Dec 24): where the mic says a Shifting Sands miss sits. Usage, from a Studio copy with S-430:
//   tsx locate.mts replies.jsonl [ES=1] [GRACE=1] [V=1 every voice's note]
// One line per reading: how many voices missed, and for those the answer: ending card (no firstPart), first part with no tile, or the tile.
import * as fs from 'node:fs';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const S: any = await import(process.cwd() + '/src/lib/speech.ts'), P: any = await import(process.cwd() + '/src/data/partWords.ts'), L: any = await import(process.cwd() + '/src/data/level1.ts');
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map((l) => JSON.parse(l)).filter((r) => r.json && r.json.word);
const pat = (w: string) => { const i = P.PART_WORDS[w]; return i.root ? 'roots' : i.end === 'cher' ? 'ture' : i.end === 'able' ? 'able' : 'tion_sion'; };
const tiles: Record<string, string[]> = {};
for (const id of L.LEVEL_ORDER) for (const e of L.LEVELS[id].realWords) if (P.isPartPattern(e.pattern)) tiles[e.w] = e.tiles;
const by: Record<string, any> = {}; const tot: Record<string, number> = {};
for (const r of rows) {
  const s = S.scoreAzureWord(r.json, r.target, false, { pattern: pat(r.target), spanishL1: Boolean(process.env.ES), grace: Boolean(process.env.GRACE), profile: null });
  const fp = s.diagnostic.firstPart;
  const k = s.outcome === 'match' ? (s.diagnostic.doubt ? 'check' : 'pass') : s.diagnostic.kind === 'ending' ? 'check' : !fp ? 'card' : fp.tile === undefined ? 'first' : 'tile:' + tiles[r.target][fp.tile];
  const key = `${r.target} said "${r.said}" ok ${r.ok}${r.want !== undefined ? ' want ' + r.want : ''}`;
  const b = (by[key] ||= { r, c: {} as Record<string, number>, notes: [] as string[] }); b.c[k] = (b.c[k] || 0) + 1; b.notes.push(`${r.voice} ${k} ${s.note}`);
  if (r.want !== undefined && k !== 'pass' && k !== 'check') { const g = k === 'card' ? 'card' : k === 'first' ? 'first, no tile' : k === 'tile:' + r.want ? 'right tile' : 'WRONG tile'; const w = (r.want === 'END' ? 'ending slip: ' : 'first part slip: ') + g; tot[w] = (tot[w] || 0) + 1; }
}
for (const [k, b] of Object.entries(by)) { if (b.r.ok === 1 && !process.env.ALL && !Object.keys(b.c).some((x) => x !== 'pass')) continue; console.log(k, JSON.stringify(b.c)); if (process.env.V) for (const n of b.notes) console.log('     ' + n); }
console.log(JSON.stringify(tot, null, 1));
