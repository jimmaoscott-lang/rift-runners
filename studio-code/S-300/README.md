# S-300: Rift Anchor badge above the crystal on Skyport Docks

Written and tested by Claude (Dec 19, 2026) on a scratch copy of Studio d645685. Nothing was pushed to the Studio.

Mr. Scott's report (playtest, Dec 19): on Skyport Docks the "Rift Anchor 20/20" badge sits under the crystal, where the Rift Locks bar covers it, so he cannot see the Anchor's health. Same cause as Charger Ridge (S-272). The fix is the same: on `w6-l1` the badge goes above the crystal.

| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block (`drawLandmarkBadges`) |

Tested: lint and build pass. Browser screenshots of Skyport Docks at 1366 x 768 and 1093 x 614: before, the badge reads "ift Anchor 20/20" behind the Locks bar (1093); after, the whole badge shows above the crystal at both sizes. Later levels: Claude checks the badge on each new map in the brief and adds the level here if the Anchor sits low.
