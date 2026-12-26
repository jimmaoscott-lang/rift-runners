# S-464: no silent words when a sound download fails

Written and tested by Claude (Dec 26, 2026) on a scratch copy of Studio 7c82bbf. Goes with [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 8, and [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## What it fixes

Each word's sound is fetched from the internet at the moment it is needed. One failed fetch meant a silent word: Hear skipped it and a tap played nothing.

1. A failed download is tried again, twice (after 0.3 and 0.9 seconds).
2. If all three tries fail, the browser's own voice says the word. This is the same backup the game already uses for a word with no clip.
3. A scout report fetches all its clips when the card opens (four at a time), so Hear and a tap do not wait on the network word by word.

## Files (copy exactly; each FIND appears once)

| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 5 blocks: `fetchRangeRetry`, its two uses, the backup voice in `speakWord`, and `preloadWords` |
| `ScoutReportCard.tsx.edits.txt` | src/components/ScoutReportCard.tsx, 1 block: one effect that calls `sound.preloadWords`. Run after S-462; the FIND line is one S-462 does not change. If it is not there, stop and tell Mr. Scott |

## Tests (scratch copy)

- Lint and build pass. The edit files give exactly the tested files.
- Headless Chrome, `tools/studio-tests/s463_464/s464_hear.py`, Hear on a Rift Edge scout report of 38 words, with downloads made to fail from before the page loads:
  - one in four fails: 38 of 38 words play (the build before played 31);
  - every other one fails: 38 of 38;
  - every one fails: the backup voice says all 38.
- With no failures the clips are all fetched before Hear is pressed (0 fetches during Hear).
- **Not tested:** by ear, on a Chromebook, on school Wi-Fi.
