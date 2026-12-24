# Fable Review: Directions

Written by Claude (the project's director) on December 3, 2026, for a one-time outside review by Claude Fable. Mr. Scott wants a second opinion on the battle simulator before any more balancing happens.

## Your job

Read and test. Give recommendations only. Change no game code.

- **Read only:** `jimmaoscott-lang/rift-runners-studio` (the game, built by Google AI Studio). Clone it, build it, run it, run its Balance Lab headlessly. No pushes, pull requests or edits there, ever.
- **Write one file:** `docs/FABLE-RECOMMENDATIONS.md` in this repo (`jimmaoscott-lang/rift-runners`). Touch nothing else here, and do not change any prompt, decision, or test report.
- **Delivering it:** if you can push to this repo, commit only that file to a new branch named `fable-review` and open a pull request to `main`. If you cannot push, give the whole file to the person running you so they can email it to Mr. Scott.
- **No student data, ever.** Both repos are public.

## Read first

1. `CLAUDE.md` (project rules and the arrangement between Claude and AI Studio)
2. `docs/STATUS.md`, then the newest entries in `docs/archive/STUDIO-TESTS-ARCHIVE.md` (Test 44 and the playtest notes below it)
3. `docs/balance-sweeps/2026-12-03-rail-foam.md` and `docs/balance-sweeps/2026-12-03-w3l3-s73.md`
4. `docs/ROSTER.md` (every built defender and creature with its numbers, strengths and weaknesses), `docs/BALANCE-RESULTS.md`, and `docs/ARSENAL.md` (the plan for all 8 worlds: damage types, traits, and one new defender and two new creatures per level; written before the build and out of step with it, see the warning in ROSTER.md)
5. In the Studio repo: `BUILD.md`, section "Mr. Scott's decisions" (settled; question them only with evidence), then `src/balance/sim.ts`, `src/balance/bot.ts`, `src/balance/labRunner.ts`, `src/balance/labTypes.ts`, and the battle code in `src/game/CanvasBattleEngine.ts`. Defender and creature numbers and level waves are in `src/data/level1.ts`.
6. Test scripts: `tools/studio-tests/README.md`. Setup: clone the Studio, `npm install --legacy-peer-deps`, copy its `src` into a scratch folder with a `node_modules` link, and run the `.ts` tools with `tsx` from a folder beside the scratch copy (`allcells.ts`, `diag2.ts`, `rail_stack.ts`, `rail_knobs.py`). Any what-if goes in the scratch copy only.

## How the Lab works (short)

`sim.ts` is a headless copy of the battle rules in `CanvasBattleEngine.ts`. `bot.ts` (the "robot") plays like Mr. Scott: reads fluently between waves, builds during waves with kill crystals, spends everything. For each level and difficulty it plays about 200 random plans, refines the best, and replays the top plans on several word rolls. Each level has a health scale per difficulty (`balance`), set by Claude so that the share of random plans that win lands on a target (Easy 95 to 80%, Normal 65 to 50%, Hard 50 to 36%, Expert 27 to 21%), while a good plan still wins. Every Expert level should feel about as hard as World 3 Level 2 Expert (best plan wins, keeping about 78% of the Anchor).

## Questions, most important first

1. **Does the sim match the game?** The battle rules exist twice (engine and sim), kept in step by hand through AI Studio prompts. Find any rule that differs: targeting, slows, foam, armor, regen, hero powers, buying during waves, kill income, word income, wave timing. Run one fixed plan in both if you can and compare. Suggest a way to stop drift (for example one shared rules module both use).
2. **Is "share of random plans that win" a good stand-in for a student's first try?** Real students do not place towers at random. Mr. Scott and his hardcore-gamer son beat Expert easily while random plans win about 25%. Is there a better measure, or a second measure, the robot should report?
3. **The Rail Turret dominates.** Every winning robot plan in every level with Rails uses 3 to 5 Piercing Rails. Six Rails alone win Skyreach Bridge Expert every time. Weakening pierce game-wide broke every Expert level with Rails. Prompt S-76 (`docs/STUDIO-PROMPTS.md`) is a Skyreach Bridge Expert trial: pierce weakens 40% per creature, each extra Rail costs 50 more. Is that the right fix, or is there a better one (range, targeting, air hits, armor pierce, upgrade prices, creature counters)? What would let other towers matter?
4. **Balance is cliff-like.** On Skyreach Bridge Expert with the S-76 rule, the Rail wall goes from 25% wins at health 0.35 to 100% at 0.33. Why so sharp? Is it the sim, the waves, or the 8-roll sample?
5. **Is the sample big enough?** 200 random plans, 5 word rolls, and Claude's 4 to 8 Lab seeds per decision. Are the numbers Claude tunes to stable enough to trust?
6. **Is the robot a fair Mr. Scott?** It does not place towers the way he does (his kill boxes: one Golem at a bridge with Tesla and Ember along the road; Rail groups where a straight bridge lines creatures up). Do its spot sampling and openings miss strong layouts?
7. **Underused defenders.** The Fire Foam Tower almost never appears in winning plans. Mr. Scott's build with foam did worse than Rails alone. Earlier, his son found Golem plus Spike Pit kill boxes too strong. Which defenders are too weak or too strong for their price, judged by the Lab?

8. **The plan for Worlds 4 to 8.** ARSENAL.md lists about 40 more defenders and 80 more creatures, built on a damage type and trait system the built game only partly uses. Given what the Lab shows about the Rail Turret, what should change in that plan before World 4 is built so no single defender carries every level? Is the trait system (armor, shields, fireproof, frostproof, camo, mirror, phase) a sound way to force mixed defenses, and how should the robot be taught to handle it?

## Also worth a harder look (lower priority)

- **Speech checking** (`src/lib/speech.ts`): in Mr. Scott's own mic test (Nov 30), speak mode accepted almost every on-purpose mispronunciation in a later level. Several fixes followed (see `BUILD.md` decisions from Nov 30 and Dec 3). Is the checker still too easy on wrong readings? Speech is never required (tap mode always works), and a student should never be failed for a correct reading.
- **Chromebook performance:** `CanvasBattleEngine.ts` is very large and draws many effects. Anything likely to drop frame rate on a school Chromebook with 40 creatures on screen?

## What to write in `docs/FABLE-RECOMMENDATIONS.md`

Plain English. Mr. Scott does not code; Claude reads the technical parts. No em dashes, no "not X, it's Y" sentences, no paragraphs that begin with "On".

1. **Summary for Mr. Scott:** five lines at most, plain words, most important first.
2. **Ranked recommendations.** For each: what you found, the evidence (file and function names, Lab numbers you ran, with seeds), how sure you are (high, medium, low), how big a change it would be, and how Claude can test it before AI Studio builds anything.
3. **What you ran:** commands and settings, so Claude can repeat them.
4. **What you did not get to.**

Claude reads the file in its next session, checks your numbers, and turns the ones Mr. Scott approves into AI Studio prompts.
