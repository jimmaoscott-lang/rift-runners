# S-359: Overlord Spire words and locks

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio d98aaf4.

## What it adds
- **World 6 Level 5, Overlord Spire**, the World 6 boss level: 64 words and 12 runes, every one already in W6-L1 to W6-L4, so each has its clip, tiles and speech rule. No new rule card, tile or speech code.
- **Four Rift Locks**, one for each way to split a word: VC/CV, open, c + le, long word. Lock groups send the compound and VCCCV words to the first lock, the flex words to the second and the V/V words to the fourth. y as a vowel is review and fills no lock.
- The opening, victory and defeat scenes with Spanish captions, and the boss mark on the level list.
- **A stand-in until S-363:** the level borrows Storm Gantry's map, tower ground, towers, waves and health.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 7 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-359.patch`.

## Tests (scratch copy)
- Lint and build pass after each prompt. The edit files of S-359, S-360, S-362, S-363 and S-364 applied in order to d98aaf4 give exactly the tested files.
- `studio-code/S-360/s359_360.test.mts` covers this prompt too.
