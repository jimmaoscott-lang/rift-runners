# S-153: the Rift Seal's reading logic (read aloud, scoring, speed record, Seal length setting)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 7f01bb1 plus S-149 (the reading logic) and plus S-149, S-152 and S-152B (the gate). Nothing was pushed to the Studio. The logic is prewritten; the Seal screen a student sees and the Settings control are AI Studio's. The engine edits (the Seal gate before the Final Wave) are described in "The Seal gate" below.

## Files
| File | Goes to | What it is |
|---|---|---|
| `sealReading.ts` | `src/lib/sealReading.ts` (new, copy whole) | The read-aloud reader, the scoring rules, the speed math and the device-only speed record |
| `speech.ts.edits.txt` | `src/lib/speech.ts` | 1 edit: a public `getSpeechApiBase()` so the reader posts to the same speech worker the Forge uses |
| `metrics.ts.edits.txt` | `src/lib/metrics.ts` | 5 edits: the `sealLength` setting (type, default `'normal'`, old saves load as `'normal'`, and the teacher note lists "Rift Seal length: short" or "long") |
| `CanvasBattleEngine.ts.edits.txt` | `src/game/CanvasBattleEngine.ts` | 7 edits: the Seal gate (below). Tested on top of S-152 and S-152B, so run those first |
| `s153-gate.test.ts` | not copied into the Studio | Claude's test of the gate |
| `seal-reading.test.mts` | not copied into the Studio | Claude's test (also at `tools/studio-tests/s153_seal_reading.mts`) |

## What it does
- **Read aloud, one sentence at a time.** The student taps to start, reads the lit sentence, taps Next. There is no timer and no end-of-speech guess: the student's tap ends each sentence. One mic stream stays open for the whole passage and is released at the end, when the read is stopped, and whenever anything fails.
- **Checking.** Each sentence's recording (16 kHz mono WAV, cut under 28 seconds) goes to the speech worker's `/passage?ref=<sentence>` check, one sentence after another. The answer marks every word. Rules carried over from the old build: a word is right when the checker heard it, or heard it with an accent (word score 50 or more); a skipped word is a miss; extra and repeated words never count against the student; a word misses when one of its vowels sounded most like a different vowel (accent pairs such as short i and long e stay right).
- **Reading time** is first voice to last voice inside each sentence, added up. Time spent finding the Next button is left out. The room's steady noise (a TV, a fan) is learned in the half second before the first sentence, using S-147's `NoiseFloor`. Words correct per minute = words right / minutes. A floor of 0.25 seconds a word keeps a clipped recording from showing a huge speed (the most it can show is 240).
- **When it cannot score.** The result is `{ ok: false, why }` and the screen offers the tap path. Reasons: `tap-only`, `no-mic`, `mic-blocked`, `offline` (no answer after one more try), `busy` (the checker's limit, 429, asked once), `checker` (an error answer, 404 included, after one more try), `quiet` (no voice in any sentence), `stopped`. There is no Chrome scoring fallback for the Seal: Chrome guesses words from the sentence around them, which the old build already turned off for scoring.
- **Tap only mode.** `startSealRead` never opens the mic and never calls the worker when `speech.isTapOnly()` is true. `canReadSealAloud()` is false then, and false when the checker is offline.
- **Speed record (Mr. Scott, Dec 10).** The first read aloud of a passage at a length is the baseline. Every later read shows beside it with the change, and "New personal best!" when it beats the best so far. Kept on the device only, in localStorage under `rift_runners_gemini_w1l1_v1_seal_reads_v1`: three numbers a read (speed, words right, words total) and a count. No names, no audio, no text heard, no dates.
- **Seal length** (`settings.sealLength`: `'short' | 'normal' | 'long'`, default `'normal'`): a Teacher setting, an IEP accommodation. The pay is the same at every length.

## The Seal gate (engine)
On a level with a Rift Seal (Stormspire Keep only, today), the Final Wave waits for the Seal.
- The snapshot has two new fields: `sealDue` (true when the Seal should be offered now: between waves, locks full, 6 waves done, Seal not read yet) and `sealDone`.
- While `sealDue` is true the next wave does not start, by the countdown or by "Send now" (toast: "Read the Rift Seal to bring the Final Wave.").
- The screen calls `engine.completeRiftSeal()` once, when the student finishes the Seal (either path, any result). The next wave is then the Final Wave, and the Wyrm comes in it.
- If the locks are not full after Wave 6, the waves go on as today; the Seal is offered at the first gap between waves after the locks fill.
- Levels with no Seal are unchanged.
- The gate was moved here from S-149 so the game never waits for a screen that is not built.
- `s153-gate.test.ts`: 6 of 6.

## The API a screen needs, in order of calls
```ts
import { getRiftSeal, sealSentences, sealWords, sealTokens, sealReadResult, sealPay, pickSealCheck, sealCheckChoices, sealTapResult } from '../data/riftSeal';
import { canReadSealAloud, startSealRead, recordSealRead, getSealRecord, SealReadResult } from '../lib/sealReading';

const seal = getRiftSeal(level)!;                       // null on a level with no Seal
const sentences = sealSentences(seal, settings.sealLength);
const before = getSealRecord(seal.id, settings.sealLength);   // null before the first read aloud

if (canReadSealAloud()) {                               // else go straight to the tap path
  const reader = startSealRead(sentences, {             // call from the student's tap on "Read it aloud"
    onSentence: (i) => light(i),                        // sentence i is being recorded (0 fires when the mic is ready)
    onChecking: () => showChecking(),                   // last sentence sent, waiting for the checker
    onLevel: (rms) => meter(rms),                       // optional mic level
    onDone: (r: SealReadResult) => {
      if (!r.ok) return offerTapPath(r.why);            // the mic is already released
      const result = sealReadResult(r.wordsRight, r.wordsTotal);   // 'full' at 75% or more, else 'help'
      const speed = recordSealRead(seal.id, settings.sealLength, r); // baseline, best, last, change, isFirst, isBest
      if (firstFinishedReadThisBattle) pay(sealPay(level, true, result));   // 90 or 18; "Read it again" pays nothing
      show(r.wordsRight, r.wordsTotal, r.wcpm, speed, r.missed, r.sentences);
    },
  });
  nextButton.onclick = () => reader.next();             // ends the lit sentence; the last one ends the read
  backButton.onclick = () => reader.stop();             // also call it when the screen closes
}
```
- `r.sentences[i][k]` is `{ w, ok, skipped }` for word k of sentence i, in the same order as `sealWords(sentences[i])`, so the screen can color each word.
- `r.missed` is the list of missed words, each once, for Words to practice.
- `speed.change` is the newest speed minus the baseline. Show "First read: 62" on the first read, and "First read: 62. This read: 70 (+8)" after that; add "New personal best!" when `speed.isBest`.
- Tap path: `pickSealCheck(seal, length)`, `sealTokens(sentences[check.sentence], check.key)`, `sealCheckChoices(check)`, `sealPay(level, false, sealTapResult(firstPickRight))` (60 or 18). The tap path has no speed, so it never calls `recordSealRead`.
- Other exports: `getAllSealRecords()` (results screen or Level Report), `clearSealRecords()` (a Teacher button), and the pure helpers `markSentence`, `passageWordOk`, `passageVowelMiss`, `sealReadTotals`, `sealWcpm`, `unreadSentence`, `encodeSealWav`, `passageRef`, `SEAL_READING_CONFIG`.

## The Settings control (AI Studio builds it)
In `src/components/SettingsModal.tsx`, inside the Teacher Mode area, next to the "Tap only mode (no microphone)" row and in the same style: label "Rift Seal length", helper text "Short is about half the words. The pay is the same.", three buttons Short, Normal, Long that call `update('sealLength', value)`. Shown only when `teacherMode` is true.

## Tests (scratch copy)
- `npm run lint` and `VITE_BASE_PATH=/rift-runners-studio/ npm run build` pass.
- `SRC=<studio>/src tsx tools/studio-tests/s153_seal_reading.mts`: 18 of 18, with a fake mic and a stubbed worker.
  - Scoring: right, accent-level mispronunciation at 50 and at 49, omission, wrong vowel (long i for short i, short a for a_e), allowed accent vowels, extra words, a shorter answer, an empty answer.
  - Speed: totals, percent, the missed list, the 0.25 second floor, a sentence nobody read, the 75% line through `sealReadResult` and `sealPay` (90 and 18).
  - Record: baseline, change up and down, best only on a faster read, a tie, per passage and length, numbers only, corrupted storage, blocked storage, clear.
  - Reader: Tap only never opens the mic; the normal passage's 5 sentences give 5 requests in order to `/passage`, 40 of 40, about 87 KB a clip, voiced time 10.0 s for 5 x 2 s of voice; a slower read with two misses; TV noise at 0.02 still times voice only; 429 gives `busy` after one request; a dropped connection and a 502 each get one more try; 404 gives `checker`; one failure then success passes; `stop()` mid-read and before the mic answers both release the stream; a blocked mic; a silent room sends nothing; a skipped sentence; a 40 second recording is cut under the worker's limit and a 20 second wait keeps no audio.
- Three deliberate breaks each fail the test: the accent line moved from 50 to 40, the mic not released, the Tap only check removed.
- `metrics.ts` and `speech.ts` edits: every FIND found once on 7f01bb1; applying them gives the tested files byte for byte.

## Not tested
- A real microphone, the real speech worker and Azure (Claude's computer cannot reach the worker), and a Chromebook. The `/passage` check last ran in the old build; Mr. Scott's first Seal read on the mic is its real test in the Studio.
- The Azure plan: the Free plan allows one check at a time, so a class reading Seals together needs Standard (DESIGN.md, Dec 7). The reader sends one sentence at a time and reports `busy` when the limit is hit.
- The Seal screen and the Settings control (AI Studio builds them).
- One choice to review: a word missed in one sentence shows in `missed` even when the student read the same word right in another sentence.
