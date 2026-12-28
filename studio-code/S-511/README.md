# S-511: the speech checker's spelling for five made-up words

Written and tested by Claude (Dec 27, 2026) on a scratch copy of Studio b586a85.

## Why
Mr. Scott played World 4 on Hard with the mic. "houn" was refused twice and "thoab" once. The speech checker is sent a spelling for each made-up word (`azureRef`) and works out the sounds from it. For these five it works out the wrong sounds, so a right reading is refused.

## What it changes
Only `azureRef` on five lines of `src/data/level1.ts`. The word on screen, its tiles, tap choices and sound clip stay the same.

| Word | Was | Now | Checker expected | Right reading accepted, nine voices | Wrong readings accepted |
|---|---|---|---|---|---|
| grob | grahb | grob | "grayb" or "gra-hb" | 0 of 9, now 5 of 9 | grab 2, grub 1, grobe 0 of 9 |
| plaip | plaip | plape | "play-ip" | 3 of 9, now 5 of 9 | 0 of 18 |
| houn | houn | howne | "hoon" or "ho-un" | 2 of 9, now 6 of 9 | 0 of 36 |
| thoab | thoab | thobe | "tho-ab" | 1 of 9, now 7 of 9 | 0 of 27 |
| doip | doip | doyp | "do-ip" or "doo-ip" | 2 of 9, now 5 of 9 | 0 of 27 |

These computer voices are refused about one time in four on any word, so 5 to 7 of 9 is the normal mark for a word that works.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks. Each FIND appears once. |

Do not copy `S-511.patch`.

Tested: the edit file gives exactly the tested file; lint and build pass. Voice answers: `tools/robot-voice-test/2026-12-27-w4-sheet/`. Report: Test 229 in `docs/STUDIO-TESTS.md`.
