# S-394: the white gaps in the Rune Golem and the Arc Lance

Tested Dec 23 by Claude on a scratch copy of Studio 012d996. Drawing only.

| File | What to do |
|---|---|
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 edit (two lines added to SPRITE_HOLES) |

Five closed-in gaps in the pictures kept their white paper: two under the golem's arms, one inside the lance's fork and two beside its rings. Found with `tools/studio-tests/sprite_holes.py`.

Tests: lint, build, close-up pictures, w7l2_play.py 37 of 37 at both sizes. The Glyph Wisp has no gaps.
