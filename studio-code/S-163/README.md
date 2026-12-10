# S-163: World 4 rules, the Harpoon Gun, the Reef Crab and the Gull Swarm (plus the Test 82 Lab leftovers)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e11ea87 plus S-159, S-160, S-161 and a stand-in for S-162 (the brief's sketched roads). Nothing was pushed to the Studio. The edits avoid every line S-162 changes, so they apply before or after AI Studio's trace (Claude applied them both ways).

## What it adds
- **Harpoon Gun** (`harpoon`), the planned numbers (locked Dec 9): cost 130, upgrades 90 and 135, damage 15.9 / 22.9 / 31.9, range 10.5, rate 0.9, arrow damage, **1.6 times the damage against fliers**. Anchor Harpoon (195): 60.8, range 11, rate 0.72, pierces armor. Chain Harpoon (195, hits 3 in a line) shows **"Opens in World 5"**.
  - Its job (brief, Mr. Scott Dec 10): **fliers first** (any flier in range before any ground creature, then the usual target order) and **the pin**: a hit holds a flier (never a boss) in place for 1.5 seconds; the same creature can be pinned again 4 seconds after the pin starts (`HARPOON_RULES`). A landed flier drops the pin.
- **Reef Crab** (300 health, speed 0.95, armor 0.5, fire resist 0.3, size 1.2, drawn 98 tall) and **Gull Swarm** (40 health, speed 2.6, flying, drawn 64 tall), the planned numbers. Banked sprites wired. Intel cards in English and Spanish; the card body says "sea beast", never "crab" (Mr. Scott kept the name Reef Crab).
- **World 4 rules** (World 4 and later only; Worlds 1 to 3 do not change): word pay and the lock bonus x1.15 (the Forge shows +14 tap, +21 speak, Rune +29; a lock pays 115); the Overcharge Beam pierces armor; Storm Flak and Firestorm open (Saltglass Shore locks only Chain Harpoon). The kill cap of 46 was already in the game.
- **Firestorm text:** neither the game nor the Lab has ever given Firestorm a burn, so its card now says what it does: "A wider blast of fire that hits harder." (English and Spanish).
- **Balance Lab:** the pin and fliers first (the brief's `patch_pin.py`, with fixed numbers in place of test switches); the robot counts air bonuses when it picks towers against fliers (`patch_robot.py`; before this it never tried the Harpoon); a real World 4+ level runs the Power Plan rules; the Harpoon is in the Air and Damage lists; Intel entries for the Reef Crab (Acid, Rail, Tesla) and the Gull Swarm (Flak, Harpoon, Tesla); **any creature with no Intel entry now shows an alarm line** ("WARNING no Intel entry: ..."); the Power Plan keeps the planned Harpoon (`BUILT_AT_PLAN_LOCK`).
- Looks marked `S-163 look: AI Studio may restyle`: the spear line and the line holding a pinned flier.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 9 |
| `CanvasBattleEngine.ts.edits.txt` | 12 |
| `sim.ts.edits.txt` | 5 |
| `sprites.ts.edits.txt` | 4 |
| `RuneForgePanel.tsx.edits.txt` | 4 |
| `App.tsx.edits.txt`, `testPlans.ts.edits.txt` | 3 each |
| `bot.ts.edits.txt`, `BattleHUD.tsx.edits.txt`, `intel.ts.edits.txt`, `ellSpanish.ts.edits.txt`, `plannedLevels.ts.edits.txt` | 1 each |
| `S-163.patch` | reference diff |
| `s161_163_164.test.ts` | Claude's test for S-161, S-163 and S-164, not copied into the Studio |

## Tests
- Lint and build pass; the whole chain applies to e11ea87 and gives the tested files byte for byte.
- `s161_163_164.test.ts`: 10 of 10 (numbers equal the planned data; locks and "Opens in World 5"; Intel; Power Plan keeps the planned Harpoon; no built level is missing Intel and a made-up creature trips the warning; World 4 pay scale and kill cap; the Lab pin changes a battle; nothing in Worlds 1 to 3 has a Harpoon, a road field or a label).
- Browser (`s161_164_shore.py`, both sizes, 17 of 17): the Harpoon is in the tower bar and places; its first spear goes to a gull, not the crab beside it, for 25 (15.9 x 1.6); the gull holds still while pinned, flies on after, and is not pinned again within 4 seconds; a boss in the air is hit but never pinned; the Forge shows World 4 pay.
- Golden plan replays for W3-L4, W3-L5 and W3-L6 identical with every prompt in.
- **Power Plan moves (expected):** the pin and the robot's air-bonus fix reach the planned Harpoon too. W5-L2 Hard control 0.378: Lab 96/82 to 95/84, good 93/64 to 90/69, still green; the Harpoon now does 9% of the damage. Planned W4-L1 Expert 0.287: Lab 96/73 to 100/80, yellow to green. Each later World 4 level is retuned at its own brief anyway.

## Not tested
- Firestorm's missing burn (left as it is; ask Claude if Mr. Scott wants one), the look of the spear and line beyond screenshots, a Chromebook.
