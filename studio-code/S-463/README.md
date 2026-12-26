# S-463: phrase reads on the mic (three fixes)

Written and tested by Claude (Dec 26, 2026) on a scratch copy of Studio 7c82bbf. Goes with [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problems 5, 9 and 10, and [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## What it fixes

1. **The first word of a phrase went amber on a correct read** (problem 5). After SAY IT the game spent half a second learning the room noise and threw that sound away. Now a phrase read keeps it, and listening starts the moment the mic is open.
2. **"phrase: no-mic" on a good read** (problem 9). Two causes, both fixed.
   - The real one, found in testing: the "mic did not open in 10 seconds" alarm also fired when the mic had opened, the read was over and the checker's answer came after the 10 second mark. A phrase read that sends itself after 4 seconds of quiet often ends right there. Now only a mic that never opened ends the read. The Rift Seal and the Rift Scan had the same fault and get the same one-line fix.
   - The phrase read closed the Forge's mic and asked the browser for a new one. Now it borrows the Forge's mic. The card opens the mic when it shows, so it is ready before the press. A mic request with no answer in 4 seconds is asked once more.
3. **A TV or a talking room kept the read from sending itself** (problem 10). Quiet is now judged against the reader's own loudness: sound under about a third of the reader's voice counts as quiet. The 4 second wait stays.

The Rift Seal and the Rift Scan read exactly as before, apart from the alarm fix: `startSealRead` only changes when it is called with `{ phrase: true }`, and only the phrase card does that.

## Files (copy exactly; each FIND appears once)

| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 2 blocks: one mic opening at a time, `lendMic`, `prepareMic`, and the second ask at 4 seconds |
| `sealReading.ts.edits.txt` | src/lib/sealReading.ts, 8 blocks |
| `phraseCard.ts.edits.txt` | src/lib/phraseCard.ts, 2 blocks: `PhraseQuiet` and four numbers |
| `PhraseCard.tsx.edits.txt` | src/components/PhraseCard.tsx, 5 blocks. Two texts change: the button says "WAIT..." while the mic opens (was "STARTING MIC..."), and the feedback line says "Wait. The mic is opening." |

## Tests (scratch copy; tools in `tools/studio-tests/s463_464/`)

- Lint and build pass. The edit files give exactly the tested files (`apply_edits_check.py`).
- **Robot voices on the live speech checker** (`s463_first_word.mts`, two voices, 16 Rift Edge phrases, 192 readings, about 11 cents). The reader starts speaking at the press: the old build passes 0 of 32 and loses the first word 32 times; the new build passes 30 of 32 and loses the first word 0 times. Starting 0.3 seconds after the press: old 1 of 32, new 30 of 32. Starting 0.8 seconds after: old 30, new 30. The two that never pass are a robot voice's "a concrete wall".
- `s463_mic.test.mts`, 9 of 9 (the old build passes 4): a late answer from the checker is scored (phrase and Seal); a mic that never opens still ends as no-mic at 10 seconds; a stalled request is asked again at 4 seconds and the late mic is let go; the card and the press share one mic; the recording holds the sound from the press on; Tap only mode never opens the mic; leaving the card lets go of the mic.
- `s463_quiet.test.mts`: with a second voice talking the whole time, the old build sends itself only when that voice is under about 5% of the reader's loudness; the new one up to 10%. Above that the reader taps the button, as today. No read is cut off: a 3 second stop in the middle, a knock on the desk, a reader who drops to a third of the loudness, a soft reader.
- Headless Chrome, `w8l1/w8l1_words_play.py` PART=mic: 8 of 8 at 1366 x 768 and 1093 x 614.
- **Not tested:** a real voice, a real mic, a Chromebook, a real TV. The mic opening in the tests is a stand-in for the browser.
