// S-463 test 1 (Claude's): does a phrase read lose its first word when the reader starts speaking at the press?
// Robot voices read each Rift Edge phrase; the sound goes through the game's own recorder and to the live speech checker.
// Run: ROOT=<Studio copy> CLIPS=<folder of f32 clips> OUT=<file.jsonl> node_modules/.bin/tsx s463_first_word.mts   (from the Studio copy)
import * as fs from 'node:fs';
import { load, frames, tick } from './mic_harness.mts';
const ROOT = process.env.ROOT!, CLIPS = process.env.CLIPS!, OUT = process.env.OUT!;
const E = await load(ROOT, true);
const isNew = typeof E.S.speech.lendMic === 'function';
const bank = E.PH.PHRASE_BANKS['w8-l1'];
const hush = () => { const f = new Float32Array(1024); for (let i = 0; i < 1024; i++) f[i] = (Math.random() - 0.5) * 0.002; return f; };
const rows: any[] = [];
for (const voice of (process.env.VOICES || 'rms,slt').split(','))
  for (const delay of (process.env.DELAYS || '0,300,800').split(',').map(Number))
    for (let pi = 0; pi < bank.length; pi++) {
      const p = bank[pi];
      const buf = fs.readFileSync(`${CLIPS}/${voice}_${pi}.f32`);
      const clip = frames(new Float32Array(buf.buffer, buf.byteOffset, buf.byteLength / 4));
      E.S.speech.stop(); E.S.speech.releaseMicStream(); E.mic.procs = [];
      if (isNew) E.S.speech.prepareMic(); // the card is on the screen: the mic opens
      for (let i = 0; i < 40; i++) { E.mic.push(hush()); await tick(1); }
      const res: any = await new Promise(async (resolve) => {
        const reader = E.SR.startSealRead([p.text], { onDone: resolve }, { phrase: true }); // the press
        await tick(2);
        for (let i = 0; i < Math.round(delay / 21.33); i++) { E.mic.push(hush()); await tick(0); }
        for (const f of clip) { E.mic.push(f); await tick(0); }
        for (let i = 0; i < 45; i++) { E.mic.push(hush()); await tick(0); }
        reader.next();
      });
      const marks = res.ok ? res.sentences[0] : [];
      const miss = res.ok ? E.PC.phraseMisses(marks) : [-1];
      const row = { build: isNew ? 'new' : 'old', voice, delay, phrase: p.text, ok: res.ok, why: res.why, miss, first: miss.includes(0), marks: marks.map((m: any) => m.w + (m.ok ? '' : m.skipped ? '(skipped)' : '(missed)')).join(' '), wavMs: Math.round(((E.posts.at(-1)?.wav.byteLength || 44) - 44) / 32) };
      rows.push(row); fs.appendFileSync(OUT, JSON.stringify(row) + '\n');
      console.log(row.build, voice, delay, row.ok ? (miss.length ? 'MISS ' : 'pass ') + row.marks : 'FAIL ' + row.why, row.wavMs + 'ms');
    }
for (const d of [...new Set(rows.map((r) => r.delay))]) { const r = rows.filter((x) => x.delay === d); console.log(`delay ${d} ms: ${r.filter((x) => x.ok && !x.miss.length).length} of ${r.length} pass, first word lost ${r.filter((x) => x.first).length}`); }
process.exit(0);
