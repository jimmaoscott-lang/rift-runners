# S-393: the Rift Anchor badge clear of the Rift Locks bar

Tested Dec 23 by Claude on a scratch copy of Studio 012d996. Drawing only.

| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 edit (drawing only) |

Rune Hall: the badge sits to the left of the lamp post. World 3 Level 2, World 5 Level 2 and Vault Gate: above the crystal, the spot Worlds 5 and 6 already use.

Tests: lint, build; badge clear of the bar at 1366 x 768, 1366 x 650, 1093 x 614, 1093 x 500 and 1536 x 730, as a student and in Teacher Mode; `tools/studio-tests/anchor_badge_all.py` on all 32 levels; w7l2_play.py 37 of 37 at both sizes.
