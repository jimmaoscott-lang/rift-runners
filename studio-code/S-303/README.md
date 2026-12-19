# S-303: Hangar Nine words

Written and tested by Claude (Dec 19, 2026) on a scratch copy of the Studio. Base: Studio a0a78ae with S-302.

## What it adds
- World 6 Level 2, Hangar Nine (`w6-l2`), after Skyport Docks: 64 real words (28 open, 16 flex, 8 y long i, 12 y long e) and 12 runes, all with tap choices, Spanish meanings (29 cognates marked) and English meanings. Made-up word share 0.15. Runes are tap only.
- Locks: open, flex, y (fly), y (happy). Caption-only cutscenes in English and Spanish.
- Until S-307 the level borrows Skyport Docks' map, towers, waves and health, so the words can be played and heard first.
- The rows come from `tools/studio-tests/w6l2_list.py` in this repo (`w6l2-words.ts` is the same rows, for Claude's check).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-303.patch`, `w6l2-words.ts` or `s303.test.mts`.

## Tests (scratch copy)
- Lint and build pass. S-302 then S-303 edit files applied to a0a78ae give exactly the tested files.
- `s303.test.mts` 6 of 6. Planned-level word check 0 flags (64 words, 12 runes, 4 Spanish swap sets); `check_decodable.py --plan` passes; choice check 0 flags (152 choices, 109 parts; "six" as a part reviewed and kept).
