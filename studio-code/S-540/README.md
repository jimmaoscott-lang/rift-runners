# S-540: the crystal gauge tip waits its turn and uses the recorded voice

Written and tested by Claude (Dec 29, 2026) on a scratch copy of Studio 412fd10 with S-539 in. Run S-538 (the clips) and S-539 first.

## Why
Mr. Scott, Dec 27: the first crystal gauge message is in a robot voice and talks over whatever is being said. The tip had no recording, so the browser's voice said it, and that voice did not stop or wait for the recorded one.

## What it does
- The tip opens only when no voice has spoken for 0.4 seconds, the mic is closed, and no card, window or pause holds the battle.
- It never opens on a word in the middle of a try. Like a battle order (S-492), it waits for the word to be forged, at most 12 seconds.
- New words with no number, so one recording fits every world. The old line said a number that changes by world.
- A tap on the gauge plays a recorded line too.
- The browser's voice now stops a recorded voice before it speaks, for every line that still uses it.

## Files
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 4 blocks |
| `App.tsx.edits.txt` | src/App.tsx, 14 blocks |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 2 blocks |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block: one small function that says if the battle is held |

Apply each file's blocks in order. Each FIND appears once.
