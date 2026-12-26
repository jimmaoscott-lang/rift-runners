# S-465: Greek word parts: tiles, rule cards and the mic

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90.

## What it adds
- Words built from Greek parts split at the parts (tele | scope, bio | lo | gy, cen | ti | meter). The Greek part is its own tile. A part tile always plays its clear form; the word plays as it is said.
- Eight rule cards with Spanish notes: the four locks, -ology, ph says f, the strong beat moves, ch can say k.
- A mic rule for these words. The word as said is right. Every part read in its clear form with the strong beat not moved (by-oh-LOH-jee) opens the Sound check. The first part not heard (scope for telescope) opens the Sound check. Another part (geology for biology) or a missing last part is a miss. kilometer is right both ways.
- Nothing shows until S-466 adds the words.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `greekWords.ts` | new file: copy it whole to src/data/greekWords.ts |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 3 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 9 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-465.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s465_466.test.mts` (in S-466, run after S-466): 13 of 13.
- 25,946 saved mic readings of older words, old code against new: 0 different.
- 2,744 robot readings, five voices. Right readings of the 64 words: 304 pass, 61 open the Sound check, 12 miss, of 377. Another real word read instead: 3 pass of 560. First part left off: 0 pass of 69.
- Not tested: a real student voice, audio by ear, a Chromebook.
