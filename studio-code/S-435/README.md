# S-435: Keeper Throne battle orders and Rift Seal

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 28b7d43 with S-434.

## What it adds
- 48 battle orders, 12 for each lock.
- The Rift Seal, "The Last Throne": 6, 9 or 12 sentences (51, 93, 127 words).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `riftSeal.ts.edits.txt` | src/data/riftSeal.ts, 1 block |

Do not copy `S-435.patch` or `s434_435.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s434_435.test.mts`: 8 of 8. With CLIPS=1 it names the 26 clips that S-436 records and nothing else.
- Headless Chrome: a Battle Order opens before Wave 3; the Seal opens before the Final Wave (`w7l5_play.py`, part c).
