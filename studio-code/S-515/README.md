# S-515: World 5 made-up words are tap only

Written and tested by Claude (Dec 28, 2026) on a scratch copy of Studio b586a85. Mr. Scott chose this fix on Dec 28. S-512, S-513 and S-514 are cancelled.

## Why
Mr. Scott, Dec 28: "it might be an easier fix just to remove the speak option on World 5 for the made-up words." Two findings back it:
- Many of the 89 words are too hard to say (Test 230). Tapping needs no saying.
- The speech checker cannot tell the r-vowels apart on these words. Given the game's own clip of a wrong choice, it accepts it as the right word for 48 of the 89 (it hears "lurm" as larm). So the mic was no real check, and a tap between ar, or and ur is.

## What it changes (src/data/level1.ts only)
- Adds `noSpeak: true` to 69 made-up words in `W5_L1_RUNES` to `W5_L4_RUNES`, the flag every made-up word of Worlds 6 to 8 already has. With the mic on, these words show their tap choices.
- Removes 20 words. shairt sounds rude when the game says it. The other 15 have a wrong choice Mr. Scott could not tell from the right word by ear (his sound-alike list, Dec 28): crart, prorl, grort, drarf, frerf, crurch, sherl, shoarl, troarsh, slare, cheerf, glairl, thairt, pleerb, crairch. Four more have a bad recording of the word or of a choice, and removing them costs no voice time: thorch, thorth, thoarth, turch.
- `W5_L5_RUNES` (the boss level) drops the five of those it used: crart, prorl, frerf, glairl, slare. 17 names stay.
- No rate, pay, health, clip, real word or tap choice changes. A made-up word still pays 25 crystals, so balance does not move.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks (the four lists and the boss list). Each FIND appears once. |

Tested: the edit file gives exactly the tested file; lint and build pass. Not played in a browser: the flag is the one Worlds 6 to 8 use.
