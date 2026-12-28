# S-512: World 5 loses 65 made-up words that are too hard to say

Written and tested by Claude (Dec 27, 2026) on a scratch copy of Studio b586a85.

## Why
Mr. Scott played World 5 on the mic (Dec 27): "they are just too damn hard for a human to say." Words like crurch, prorl and thoarth pack an r on both sides of the r-vowel, an l after it, or a th at the end. He named 19 more by ear. A word a teacher cannot say is no test of a student's decoding.

## What it changes (src/data/level1.ts only)
- Removes 65 of the 89 made-up words from `W5_L1_RUNES` to `W5_L4_RUNES`. 24 stay: larm, slarb, flark, shork, clorb, thord; sherb, plerk, smirb, virf, blurp, jurn, turch; plore, jore, zore, slore, smore; slare, plare, smare, thare, smeerk, veersh.
- `W5_L5_RUNES` (the boss level) now picks 22 of those 24.
- `runeRate` of the five World 5 levels goes from 0.25, 0.28, 0.3, 0.32 and 0.3 to 0.15, the rate Worlds 6 to 8 use. With five to seven made-up words a level, each comes up about once a battle.
- Creature health on Hard and Expert drops 5% on all five levels (W5-L1 0.26 and 0.29 to 0.247 and 0.275; W5-L2 0.34 and 0.34 to 0.323 and 0.323; W5-L3 0.25 and 0.27 to 0.238 and 0.257; W5-L4 0.12 and 0.14 to 0.114 and 0.133; W5-L5 0.19 and 0.2 to 0.18 and 0.19). A made-up word pays 25 crystals, a spoken real word 18 and a tapped real word 12, so fewer made-up words means fewer crystals: 2 to 4% for a mic reader, 4 to 12% for a tap reader. Easy and Normal do not change: the smart plan still wins 64 of 64 there.
- No clip is removed. No real word, tap choice, wave or tower changes.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 29 blocks. Each FIND appears once. |

Tested: applying the 29 blocks to the file at b586a85 gives exactly the tested file; lint and build pass. Balance: see Test 230 in `docs/STUDIO-TESTS.md`.
