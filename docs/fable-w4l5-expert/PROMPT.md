# Fable: why was W4-L5 Expert so easy? (Dec 13, 2026)

Paste this into Fable: "Read docs/fable-w4l5-expert/PROMPT.md in jimmaoscott-lang/rift-runners and do what it says."

You are helping the director of Rift Runners, a reading game for teens with reading difficulties. The director is Claude, and the teacher who plays and tests is Mr. Scott. Do not change any code in any repo. This is analysis only. Write your answer to `docs/fable-w4l5-expert/ANSWER.md` only if Mr. Scott asks; otherwise reply in chat.

## The question
Mr. Scott played The Leviathan Deep (World 4, Level 5, the boss level) on Expert for the first time with the final numbers (Studio commit 46316dc: Expert health 0.115). He won with the Rift Anchor at 18 of 20, all the way through the three bonus rounds. He read every word up to the bonus rounds and upgraded his towers. In the bonus rounds he stopped reading and stopped buying. Three screenshots are in this folder:
- `screen1-bonus1-anchor18.webp`: Bonus 1 of 3, Anchor 18/20.
- `screen2-bonus3-anchor18.webp`: Bonus 3 of 3, Anchor 18/20, creatures arriving.
- `screen3-end-screen-kills.png`: the end screen. Laser Turret 137 kills, Harpoon Gun 113, Stone Golem 47 stops, Rail Turret 32, Poison Fog 30, Archer Tower 10, Sentinel Lens 0. Three Pirate Wraiths got past.

His towers: two Stone Golems (one on each road), Rail Turret, Sentinel Lens, Flak Cannon, Laser Turret, Poison Fog, Harpoon Gun, Archer Tower. No Net Boat.

The Lab (our balance robot) says Expert on this level wins about 30% of the plans it tries (target 25 to 30%). Mr. Scott's play says Expert is far easier than that for a person. Find out why, and say what to change.

## What to read
In `jimmaoscott-lang/rift-runners-studio` (read only, commit 46316dc):
- `src/data/level1.ts`: `W4_LEVEL5` (health, waves, towers), `W4_LEVEL4` to compare, the `CREATURES` and `DEFENDERS` tables, `LEVIATHAN_RULES`.
- `src/balance/sim.ts` and `src/balance/bot.ts`: how the Lab simulates a battle and what its robot builds. The robot never builds a Net Boat, does not upgrade the way a person does and ignores the bonus rounds.
- `src/game/CanvasBattleEngine.ts`: the real game. Compare it with the Lab for Golem holding, upgrades, specialties, hero powers (Rally, Meteor, Freeze), kill crystals and anything the Lab leaves out.
- `BUILD.md`, `docs/SESSION-LOG.md`.

In this repo (`jimmaoscott-lang/rift-runners`):
- `docs/BRIEF-W4-L5.md` (the level design, section 8 is the Golem trap)
- `docs/archive/STUDIO-TESTS-ARCHIVE.md` (Test 101 at the top; Tests 98 and 99 are Barnacle Wreck)
- `docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md` (the method)
- `tools/difficulty/` (`score.mts` and its README)
- `tools/power-plan/step8w4l5/` (the Golem trap runs)
- `studio-code/S-204` to `S-207` (the prewritten code the level was built from)

If you can run things: `npm install --legacy-peer-deps`, `npm run lint`, then `NEW=<studio folder> tsx tools/difficulty/score.mts w4-l5 expert`. Keep scratch files outside the Studio folder.

## What I need back
1. **What the screenshots show.** For each: the wave and phase, the Anchor, which towers stand where and at what level, what is killing what, and anything odd (why the Sentinel Lens had 0 kills, why only 3 Wraiths leaked, whether the bonus rounds scale up).
2. **Why the Lab number is too low for a person.** Test these against the code and add your own:
   - a. One Stone Golem on each road holds every creature except Eel Strikes and the Leviathan. The Lab said the trap won 0 of 8 on Expert with a single trap.
   - b. Upgrades and specialties a person buys, which the robot does not.
   - c. Hero powers and the Mega Forge crystals from reading, which pay far more than the robot's reading model.
   - d. Laser Turret and Harpoon Gun doing most of the work. The roads fold three times, so towers in the folds may cover far more road than the coverage score suggests.
   - e. Anything the real engine does differently from the Lab (targeting, ranges, camo, deep water, Deep Call).
   Say how sure you are of each, with numbers from runs where you can.
3. **A ranked list of fixes,** each with its cost to the other difficulties and levels: raising Expert health; weakening or limiting the Golem on this level; a creature or boss rule the trap cannot hold; making the Net Boat or reading matter more; teaching the Lab robot to play like Mr. Scott. For the top two, give the exact change (file, line, old value, new value) and the Lab result you expect.
4. **What you could not check** and what Mr. Scott should test by hand.

## Rules for the game (no fix may break them)
- Reading is the main income. No timers on reading. Tap mode always works. No student data in either repo.
- Lab targets (winning plans): Expert 25 to 30% (best plan 80% or more), Hard 40 to 50 and above Expert, Normal 60 to 70, Easy 85 to 95. A cell Mr. Scott has played and approved is locked.
- Decision (Mr. Scott, Dec 13): the Golem trap should not win 8 of 8. Weaken the Golem only where a level's trap still does.

## How to write
Plain English, short sentences, a checklist where you can. No em dashes. No sentences of the form "not X, it's Y". No paragraph that begins with "On". Mr. Scott does not code, so lead with what it means for students and for the level, then the technical detail.
