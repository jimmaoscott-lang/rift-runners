# Smart-plan trial: The Leviathan Deep (W4-L5), Opus with helpers

**Done Dec 13.** Results: `docs/archive/STUDIO-TESTS-ARCHIVE.md`, "Smart-plan trial W4-L5".

Written December 13, 2026. A trial of the new way to set health (Mr. Scott's idea, Dec 13): smart plans, not the robot. Mr. Scott asked for helpers and for a try at beating his Expert win.

## The question
1. Does a set of smart plans, designed independently, land on the same Expert health as Mr. Scott's play (0.20)?
2. Can any plan beat his win: more than 9 of 20 Anchor at 0.20, or a win at a higher health?
3. Normal (0.07) and Hard (0.095) were set by the robot. Do smart plans say they are too easy, as Fable suspected?

His decision (Expert 0.20) stands. This trial only reports. Any change is his call after he reads it.

## Setup (main session)
1. Read CLAUDE.md, this file, `docs/fable-w4l5-expert/ANSWER.md` (sections 2 and 5) and `studio-code/S-210/README.md`.
2. Pull the Studio. If S-208 to S-211 are not synced yet, make a scratch copy and apply `studio-code/S-208` to `S-211` (`tools/studio-tests/apply_edits_inplace.py`). The Harpoon aim fix (S-209) must be in, or Harpoon plans look too weak.
3. Tools: `tools/studio-tests/w4l5-expert/` (`planC.mts` runs a plan on Check 21's settings; `find.mts` finds legal spots), `docs/fable-w4l5-expert/tools/eng.py` (the real game engine in headless Chrome) and `tools/difficulty/score.mts` (robot, for comparison only).

## Helpers (4, started at the same time)
Each helper gets the map facts (both roads' `pathUv`, the tower ground, the costs, 700 start crystals, the waves for its difficulty, which creatures use which road) and one style. Do not show any helper Mr. Scott's plan or another helper's plan.

| Helper | Style |
|---|---|
| 1 | Harpoons and Lasers in the folds, upgraded tall |
| 2 | Golem and Poison Fog on each road, damage behind them |
| 3 | Frost Totems and Tide Mortars, wide and slow |
| 4 | Careless student: towers spread out, upgrades late, no specialties. Stands in for a weak player |

Each helper must:
1. Build a legal plan: `find.mts` gives 0 placement warnings, and buying follows the crystals (no plan that needs more than the reading income).
2. Run it at Expert, Hard and Normal over a health ladder (Expert 0.16, 0.18, 0.20, 0.22, 0.24; Hard 0.08, 0.095, 0.11, 0.13; Normal 0.06, 0.07, 0.09, 0.11), 8 seeds each, reading only between rounds, at each difficulty's Lab reading accuracy.
3. Change its plan up to 3 times to improve it (a real player learns), keeping each version.
4. Report a table: health, wins of 8, average Anchor, which creatures leaked. Plus its plan as JSON.

## Main session after the helpers
1. Run each helper's best plan and Mr. Scott's saved plan (S-210) at 0.20 in the real engine (`eng.py`), 4 runs each, to check that the Lab agrees.
2. Find the health where the best smart plan wins about 6 of 8 with the Anchor near half. Compare it with 0.20.
3. Say plainly whether a helper beat Mr. Scott (and by how much), or not.
4. Report in `docs/archive/STUDIO-TESTS-ARCHIVE.md` as "Smart-plan trial W4-L5". Save the plans in `tools/studio-tests/w4l5-expert/smart/`. Write no prompt unless the numbers argue for a change; then ask Mr. Scott first.
5. Note what the trial cost (roughly) and whether it is worth doing on every level.
