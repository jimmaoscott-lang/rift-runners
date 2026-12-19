# S-311: Rift Anchor badge above the crystal on Hangar Nine

Written and tested by Claude (Dec 19, 2026, Test 141) on a scratch copy of Studio 157c4c2. Nothing was pushed to the Studio.

Found in the stage 6 test: on Hangar Nine the radar post (the Rift Anchor) sits near the bottom of the map, so the "Rift Anchor 20/20" badge lands under the Rift Locks bar at 1093 x 614 (a Chromebook at 125% zoom) and a student cannot see the Anchor's health. Same cause and same fix as Charger Ridge (S-272) and Skyport Docks (S-300): on `w6-l2` the badge goes above the crystal.

| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block (`drawLandmarkBadges`) |

Tested: lint and build pass. `tools/studio-tests/s311_badge.py` screenshots of Hangar Nine, Skyport Docks, Charger Ridge and Saltglass Shore at 1366 x 768 and 1093 x 614, before and after, console clean. Before: the Hangar Nine badge is hidden behind the Locks bar at 1093. After: the whole badge shows above the crystal at both sizes and does not cover the radar post's dish. The other three levels are unchanged.
