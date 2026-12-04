# Claude's check of the Fable review

Checked December 3, 2026 by Claude (Opus), against `docs/FABLE-RECOMMENDATIONS.md`. This was a light check to save credits. I reran Lab numbers only for the top three recommendations, using two Lab seeds (101, 202).

Build: `rift-runners-studio` commit 7204e09, the same one Fable reviewed. Runs used `tools/studio-tests/diag2.ts` on a scratch copy. The Studio repo was not changed.

## Lab reruns (Skyreach Bridge Expert, health 0.35, Lab seeds 101 and 202)

| Run | Random plans win (target 25) | Best plan wins / Anchor | Lab Anchor (target 80) |
|---|---|---|---|
| Today | 24 | 100 / 100 | 97 |
| Limit 3 Rails | 22 | 100 / 100 | 100 |
| Robot's three Rail openings switched off | 2 | 100 / 92 | 52 |

Fable's numbers for the same rows: 26 or 27, then 24, then 2. My two-seed numbers land within a few points of each.

## Verdict on each recommendation

| # | Recommendation | Verdict | Evidence |
|---|---|---|---|
| R1 | Drop S-76, limit Rails to 3 | Confirmed | With the limit, random plans win 22% at today's health, close to today's 24%. The engine and the robot both read the same `DEFENDER_FIELD_LIMITS` list (`CanvasBattleEngine.ts` line 23, `bot.ts` `canAddDefenderType`), so the fix is one line. |
| R2 | The robot only tries Rail plans; add named test plans | Confirmed | With the robot's three Rail openings switched off and the game left alone, random plans win fell from 24% to 2%. |
| R3 | The game and the Lab play by the same battle rules | Partly checked | I did not rerun Fable's game-vs-Lab comparison, because its test script lives in Fable's zip and not in `tools/studio-tests`. The code agrees with the main difference Fable named: the Mega Forge blast (`triggerMegaBlast`) is in the game and nowhere in `sim.ts`. Rail armor pierce works the same way in both. |
| R4 | Cliff-like balance; add a small random spread to creature health | Not checked | |
| R5 | Sample sizes | Not checked | |
| R6 | Skyreach Bridge Expert stays easy for a strong player | Partly right | The Lab Anchor was 97 today and 100 with the limit (the target is 80), so the limit alone does not make Expert hard. I did not sweep health. |
| R7 | The robot as a stand-in for Mr. Scott | Not checked | |
| R8 | Tower value (Piercing Rail too strong, Foam weak) | Not checked | |
| R9 | Kills pay about as much as reading in World 3 | Not checked | |
| R10 | Plan for Worlds 4 to 8 | Not checked (design advice) | |
| R11 | Speech checking | Not checked | |
| R12 | Chromebook frame rate | Not checked | |
| R13 | Small things | Not checked | |

## S-76 (the Rail trial, on hold)

**Drop it.** At today's health, S-76 leaves almost no robot plan able to win (1%). Once health is lowered to fix that, the best plans go back to holding about 4 Rails. The 3-Rail limit fixes the Rail wall with one number and a rule students already know from the Golem and Spike Pit. Write the limit as a new small prompt. After that, retune Skyreach Bridge Expert using whichever measure Mr. Scott chooses (R6).

## Not done in this check

- I did not rerun the game-vs-Lab comparison (R3) or any of R4 to R13.
- I did not test the limit on other levels. Fable's table shows 7 of 28 level-and-difficulty cells moving 10 points or more, so the prompt needs a retune pass afterward.

## Decisions for Mr. Scott

1. Drop S-76 and limit Rail Turrets to 3 on the field? (Claude recommends yes.)
2. Skyreach Bridge Expert: keep about 25% of random plans winning (a strong player stays comfortable), or raise health until a strong player loses real Anchor (Fable's choice B)?
3. Kills now pay about as much as reading in World 3. Keep it that way, or cut kill pay so reading stays the main income?
4. Give the Rift Crystal Launcher a job the Frost Totem cannot do? (Its idea can wait.)
