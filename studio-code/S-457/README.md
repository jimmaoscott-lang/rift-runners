# S-457: the Rift label off the road, and an edge color for Worlds 6, 7 and 8

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio 25f4324. Drawing only.

- On Rift Edge the label "The Rift" moves to the bare rock to the left of the first rift. It covered creatures on the first road.
- Worlds 6, 7 and 8 get their own dark edge color behind the map. They showed World 1's grass green above and below the painting.

| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |

It touches no line marked "S-452 look", so it fits before or after S-455.

Tests: lint and build pass; the edit file gives exactly the tested file. `s457_look.py`: share of the first road under the label 18.5% before, 0% at 1366 x 650 and 1093 x 500 and 6.5% at the two full sizes (a hulk's shoulder as it leaves the rift); second road 18.5% before for a hulk's health bar, 0% after. World 1 keeps its green. `w8l1_world_play.py`: part a 19 of 19 at 1366 x 768 and 1093 x 500, part c 6 of 6 at 1093 x 614.
