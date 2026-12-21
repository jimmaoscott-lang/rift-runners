// Dec 21 (Test 159): sends each rune's own recorded clip (and its two tap choices, as misreads) to the speech worker and
// scores the reply with the Studio's scoreAzureWord. Run from anywhere with tsx; env LEVELS=w6-l1,... KIND=real N=8 ONLY=a,b OUT=file.json.
// Uses the free Azure hours (about 1.5 s of audio a call). For the robot voice mic test (CHECKLIST).
import * as fs from 'fs'; import { execFileSync } from 'child_process';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const ST = (process.env.STUDIO || '/home/user/rift-runners-studio') + '/';
const L: any = await import(ST + 'src/data/level1.ts');
const S: any = await import(ST + 'src/lib/speech.ts');
const A = ST + 'public/assets/audio/';
const m1 = JSON.parse(fs.readFileSync(A + 'words/manifest.json', 'utf8')).en, m2 = JSON.parse(fs.readFileSync(A + 'words2/manifest.json', 'utf8')).en;
const wav = (k: string) => { const [f, e] = m2[k] ? ['words2', m2[k]] : ['words', m1[k]]; if (!e) return null;
  return execFileSync('ffmpeg', ['-v', 'quiet', '-ss', String(e[0]), '-t', String(e[1]), '-i', A + f + '/sprite.mp3', '-af', 'adelay=250,apad=pad_dur=0.4', '-ar', '16000', '-ac', '1', '-f', 'wav', '-acodec', 'pcm_s16le', '-'], { maxBuffer: 1e8 }); };
const ids = (process.env.LEVELS || 'w6-l1,w6-l2,w6-l3,w6-l4').split(',');
const out: any[] = []; const sleep = (ms: number) => new Promise(r => setTimeout(r, ms));
async function check(ref: string, body: Buffer) {
  for (let t = 0; t < 4; t++) {
    const r = await fetch(`https://rift-runners-speech.jimmaoscott.workers.dev/check?ref=${encodeURIComponent(ref)}`, { method: 'POST', headers: { 'Content-Type': 'audio/wav; codecs=audio/pcm; samplerate=16000', Origin: 'https://jimmaoscott-lang.github.io' }, body });
    if (r.status === 429) { await sleep(3000); continue; }
    if (!r.ok) return { httpErr: r.status };
    return await r.json();
  } return { httpErr: 429 };
}
const only = process.env.ONLY ? process.env.ONLY.split(',') : null;
for (const id of ids) for (const w of (process.env.KIND === 'real' ? L.LEVELS[id].realWords.slice(0, Number(process.env.N || 99)) : L.LEVELS[id].runes)) {
  if (only && !only.includes(w.w)) continue;
  const row: any = { level: id, w: w.w, tries: [] };
  for (const said of [w.w, ...(w.options || [])]) {
    const b = wav(said); if (!b) { row.tries.push({ said, missing: true }); continue; }
    const j: any = await check(w.azureRef || w.w, b);
    const sc = j.httpErr ? { outcome: 'error ' + j.httpErr } : S.scoreAzureWord(j, w.w, w.kind === 'rune', { pattern: w.pattern, vowelSound: w.vowelSound });
    row.tries.push({ said, outcome: sc.outcome, heard: j.heard, note: sc.note || sc.diagnostic?.kind });
    await sleep(700);
  }
  const [c, ...x] = row.tries; row.ok = c.outcome === 'match' && x.every((t: any) => t.outcome !== 'match');
  console.log(id, w.w, row.ok ? 'OK ' : 'NO ', row.tries.map((t: any) => `${t.said}:${t.outcome}${t.heard ? '(' + t.heard + ')' : ''}`).join(' | '));
  out.push(row);
}
fs.writeFileSync(process.env.OUT || '/tmp/rune_speak_result.json', JSON.stringify(out, null, 1));
