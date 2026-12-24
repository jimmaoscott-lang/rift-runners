// One row per clip and mode: today's verdict, and the list check's pick plus today's rules on the target's own sounds.
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
import * as fs from 'node:fs';
const S: any = await import((process.env.STUDIO || '/home/claude/studio') + '/src/lib/speech.ts');
const pat = (w: string) => (w.endsWith('ture') ? 'ture' : /[ai]ble$/.test(w) ? 'able' : /[ts]ion$/.test(w) ? 'tion_sion' : 'roots');
const call = (v: any) => (v.outcome === 'match' ? (v.diagnostic?.doubt ? 'check' : 'pass') : v.outcome === 'nothing' ? 'again' : v.diagnostic?.kind === 'ending' ? 'check' : 'miss');
const out: any[] = [];
for (const f of process.argv.slice(2)) for (const l of fs.readFileSync(f, 'utf8').trim().split('\n')) {
  const r = JSON.parse(l); if (r.http !== '200' || !r.json) { out.push({ ...r, json: undefined, error: 1 }); continue; }
  const opt = { pattern: pat(r.target), profile: null, grace: false, spanishL1: false };
  const base = { set: r.set, target: r.target, said: r.said, ok: r.ok, voice: r.voice, mode: r.mode, ref: r.ref };
  if (r.mode === 'check') { const v = S.scoreAzureWord(r.json, r.target, false, opt); out.push({ ...base, v: call(v), note: v.note, acc: r.json.word?.accuracy, ph: r.json.word?.phonemes }); continue; }
  const kept = (r.json.words || []).filter((w: any) => w.error !== 'Omission'), t = kept.find((w: any) => w.w.toLowerCase() === r.target);
  const rules = t ? S.scoreAzureWord({ ok: true, status: 'Success', heard: r.target, word: t }, r.target, false, opt) : null;
  out.push({ ...base, picks: kept.map((w: any) => w.w.toLowerCase()), only: kept.length === 1 && !!t, rules: rules && call(rules), note: rules?.note, acc: t?.accuracy, ph: t?.phonemes, heard: r.json.heard });
}
fs.writeFileSync('scored.json', JSON.stringify(out)); console.log(out.length, 'rows,', out.filter((x) => x.error).length, 'errors');
