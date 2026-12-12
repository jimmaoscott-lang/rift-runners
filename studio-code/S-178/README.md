# S-178: pauses inside the full learning card

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at ae16243 (S-175 and S-176 synced). Nothing was pushed to the Studio.

## What it changes
The full Sound Rule card plays: rule line, the sound, "as in", the key word. Today the parts run together (Mr. Scott's learning card check, Dec 12: "more time is needed between 'the a.' and the ea sound", same for ai). New pauses:

| Between | Before | After |
|---|---|---|
| rule line and the sound | 150 ms | 700 ms |
| the sound and "as in" | 0 | 350 ms |
| "as in" and the key word | 0 | 200 ms |

The short card, the sound-by-sound blend, the whole word and "Hear it again" are unchanged (Hear it again replays the same sequence, so it gets the same pauses).

## Files
| File | Edits |
|---|---|
| `SoundRuleModal.tsx.edits.txt` | 1 |
| `S-178.patch` | reference diff |

## Tests
- Lint and build pass on the scratch copy.
- `tools/rule-card-check/build.py` reads these pauses from the file (700, 350, 200), so the learning card page plays the card with the game's timing.
