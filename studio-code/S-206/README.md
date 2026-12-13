# S-206: The Leviathan Deep's waves, health, start money and the two-road robot

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at ae13bf5 with S-204 and S-205 applied. Nothing was pushed to the Studio. Scripts: `tools/studio-tests/w4l5/s206_patch.py`. Apply S-204 and S-205 first.

## What it adds
- **Level data (level1.ts, 2 edits):** `LevelConfig.separateRoads`, and a block after `W4_LEVEL5` that sets 700 start crystals, the tower list (World 4 Level 4's list plus `net`), `separateRoads = true`, the 8 own waves (Pirate Wraiths and the Leviathan on road B, the Leviathan only in the Final Wave, one lone Eel Strike at the end of wave 2, 18 wraiths in all) and **draft health** (Easy 0.06, Normal 0.10, Hard 0.09, Expert 0.11). Nothing else about the level changes: no map, no water yet.
- **Robot (bot.ts, 7 edits, only when `separateRoads` is true):** the kill box always gets a second anchor more than 500 px away; the robot splits its towers 50/50 between the two anchors; one Sentinel Lens per road; each Lens moves to the free spot nearest the air towers on its side. Every other level's robot is unchanged (identical `runBalanceBot` output on W4-L4 Hard, W3-L5 Normal and W2-L3 Expert, before and after).

## Draft health (not final)
Lab runs on a mocked level (winning plans, 4 to 8 seeds): Easy 73% (random 53), Normal 59 (28), Hard 53 (13), Expert 36 (4). Targets in the brief: Easy about 85, Normal 59, Hard 45, Expert 23. The numbers are drafts. The Net Boat and the real map change the answer, so **Claude sets final health at stage 6.**

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 2 |
| `bot.ts.edits.txt` | 7 |
| `S-206.patch` | reference diff |
| `s206.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint passes. `s206.test.ts` 4 of 4 (waves field by field, level fields, the robot builds on both halves and places 2 Lenses).
- The applied edits equal the tested copy (`apply_edits_check.py`).

## Not tested
- The level in a browser with the real map (S-203) and the water (S-205): Claude plays it at stage 6.
