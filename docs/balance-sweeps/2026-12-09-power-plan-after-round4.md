# Power Plan after fix round 4: Worlds 4 to 8 health at Rail x0.85, and the leftovers (December 9, 2026, Opus)

Session run by Mr. Scott. Studio 897dc1a plus the S-139 edits, scratch copies only. Prewritten code: `studio-code/S-141/`. Prompt: S-141 (Lab only). Tools: `tools/power-plan/round4/` (`wave_count_patch.py`, `first_wave_patch.py`, `waves_dump.mts`, `leftovers_q2.sh` to `leftovers_q5.sh`); raw results in `results/leftovers/`.

## Short answer
- Worlds 4 to 8 Hard and Expert starting health now match the Rail cut (x0.85). Most cells drop 0 to 10%; W5-L1 Hard drops most (0.243 to 0.149) because the Rail carries that level.
- All five leftovers are closed. Every Hard cell passes rule 3 (no single tower is a must-have) and every Expert cell's best plan without the tower wins 100%.
- One mistake in the Lab found and fixed: World 4's stand-in levels had no Sentinel Lens. That was the "thin" W4-L5.

## 1. Check that the helpers' numbers still hold
The helpers ran before S-139. S-139 changes the real game's kill pay, but the Power Plan already had its own cap (the same 40 x 1.15 a world). The Lab result for W5-L2 Hard control on the S-139 copy has the same hash as the helper's x0.85 run, so their tuned health carries over unchanged.

## 2. The leftovers

Gaps are control minus the run without the tower, on the 75th-percentile plan; Hard fails at 15 or more. "16" means 16 seeds (101 to 808 plus 909 to 2323).

| Cell | Problem | Tried | Result | Chosen |
|---|---|---|---|---|
| W4-L5 Hard | Health tuned to 0.088, Rail 75% of damage, no-Rail gap 14 to 18 | Sentinel Lens added to World 4's tower list | Health 0.243; gaps: newest 2, Rail -6, Flamethrower -8 | Lens in World 4 |
| W5-L2 Hard | Rocket must-have (gap 17, 16) | Lava Drake x0.6 | gap 12 (16), health 0.378 | x0.6 |
| | | Lava Drake x0.45 | gap 23 (16), health 0.418 (the tune raised health and the level leaned on the Rocket again) | no |
| W7-L1 Hard | Chrono Tower must-have (gap 30) | Gun Drone x0.5 | gap 26 (16) | no |
| | | Airship held to Wave 3 | gap 30 (16) | no |
| | | Airship held to Wave 4 | gap 15 (16) | no |
| | | Airship to Wave 3 plus Gunship x0.5 | gap 14 (16) | no (on the line, needs new code) |
| | | Airship to Wave 4 plus Gunship x0.5 | gap 4 (16) | no (needs new code) |
| | | Gunship x0.5 alone | gap 3 (16), health unchanged 0.423 | **yes** |
| W8-L4 Hard | Nova gap swings 11 to 40 | Prism Drake 0.5 to 0.35 | gap 6 (16), health 0.501 | 0.35 |
| W6-L2 Hard | Sonic on the line (15 at x1.0) | 16-seed recheck at 0.314 | no Sonic 96, control 95: passes | no change |

Why W4-L5: the Lens unlocks at W3-L4, but `makeW4Level` lists towers by hand and was written before the Lens existed. W4-L5 is the only World 4 level with camo creatures (seven groups of Pirate Wraiths), so only splash and trail damage touched them. Worlds 5 to 8 already use the full tower list and have the Lens.

Why W7-L1: without the Chrono Tower (it slows fliers) the robot lost in Waves 1 to 3 to Airships, the Jet Troopers they split into, and Gunships (600 health, armor 0.4, flying). Halving the Gunships was enough.

## 3. Expert and the other World 4 cells
Retuned with the fixes in place (8 seeds, tune then alarms): W4-L1 to W4-L4 Hard and Expert, W4-L5, W5-L2, W7-L1 and W8-L4 Expert. All green, all pass. World 4 barely moves with the Lens (W4-L3 Hard 0.261 to 0.282, W4-L2 Expert 0.329 to 0.333; the rest are the same). W7-L1 Expert goes up (0.418 to 0.451) because the Gunship cut makes it easier.

## 4. Still worth watching
- W5-L1 Hard: passes at x0.85 (no-Rail gap 9 on 16 seeds) but fails at x0.8. The Rail does 70% of the damage. If the Rail changes again, check it first.
- W8-L3 Hard Flamethrower gap 13.8 on 16 seeds (passes, close).
- 8 and 16 seed win rates move 10 to 15 points from seed noise. Calls near 15 are weak evidence.
- Headless runs only. The Lab screen itself is checked after the sync.

## 5. Next
Mr. Scott runs S-141 after S-139 and S-140. Then the Power Plan's open steps (game-feel decisions and the lock) in CHECKLIST.
