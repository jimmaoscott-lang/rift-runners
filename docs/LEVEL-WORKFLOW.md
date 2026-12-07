# Level Development Workflow (proposed)

Written December 7, 2026 (Claude) at Mr. Scott's request. Status: **proposed, waiting for Mr. Scott's OK.** Once approved, the short version goes into `CLAUDE.md` and each level gets a tracker row in `CHECKLIST.md`.

## The idea

Three workers, each doing only what it is best at:

| Who | Does | Never does |
|---|---|---|
| **Claude** | Plans the level, writes and tests all logic and data code ahead of time (`studio-code/`), tests every sync, writes fix prompts | Art, audio recording, pushing to the Studio repo |
| **AI Studio** | Copies Claude's code in, makes everything a student sees and hears (maps, towers, creatures, screens, clips) | Inventing word lists, speech rules or balance numbers |
| **Mr. Scott** | Runs prompts, listens, plays, decides game feel | Editing code, hunting bugs, re-explaining decisions |

Mr. Scott's time is the scarce part, so the workflow has him do four things only: **decide, build, listen, play.**

## One level, start to finish

Each level moves through the same stages. A stage is finished only when its gate is met.

| Stage | Who | What happens | Gate to move on |
|---|---|---|---|
| **1. Brief** | Claude (Opus), no AI Studio needed | One page for the level: final word list (checked), map path and where towers can go, the new tower and two new creatures with numbers from the Power Plan, waves designed on the robot, battle orders and other reading text. Ends with one short list of questions for Mr. Scott | Mr. Scott answers the questions in one message |
| **2. Prewrite** | Claude (Sonnet) | Writes and tests the code for every logic and data part on a scratch copy. Writes the prompts in three batches (below). Writes the art list for AI Studio | Every prompt says "Prewritten code: yes" or "look only", and its tests passed on the scratch copy |
| **3. Build A: Words** | Mr. Scott in AI Studio | Code prompt, then words and clips prompt. Sync | Synced |
| **4. Listen** | Mr. Scott, listening page | Tick Changed only, Play changed, mark Wrong, Copy my list, paste to Claude | List pasted (or "all good") |
| **5. Build B: World** | Mr. Scott in AI Studio | Map, new tower, new creatures. This is where AI Studio's art time goes. Mr. Scott judges the look himself. Sync | Synced, and he likes the look |
| **6. Test** | Claude (Sonnet; Opus for the first level of a world) | Compares the synced files with `studio-code/`, plays the level at both screen sizes, runs the Lab, writes the ranked problem list and fix prompts, including re-records from stage 4 | Test report written |
| **7. Build C: Fixes and balance** | Mr. Scott in AI Studio | Fix prompts, re-records, the waves and balance numbers. Sync | Synced |
| **8. Play** | Mr. Scott | Plays the level once on Normal and once on Expert, reads 10 words on the mic, sends three lines: too easy or hard, anything unfair, anything confusing | Three lines sent |
| **9. Close** | Claude (Sonnet) | Final check, golden plans saved, tracker row ticked, any last small fix prompt | Level marked done |

**A level is done when:** its word list matches Claude's word for word, every clip passed the listening check, it has its own map, tower and creatures, the Lab numbers are on the ramp, Mr. Scott has played it on Normal and Expert, and no problem ranked 1 or 2 is open.

## Three sittings per level

Mr. Scott's AI Studio time for one level is three sittings, each ending in a sync:

1. **Words** (stage 3). Small, mostly copying. Has the clips, so it is the one that uses the most AI Studio effort.
2. **World** (stage 5). The art and feel sitting.
3. **Fixes and balance** (stage 7). Short.

Between sittings he does not need Claude unless something breaks. He comes back to Claude twice per level: after sitting 2 (for the test) and after playing (to close).

## Stay one level ahead, never two

While Mr. Scott builds level N, Claude prepares the brief and prewritten code for level N+1. That way a batch is always waiting when he has AI Studio time.

Claude stops at one level ahead. Prewritten code is tested against the Studio as it is today, so code written two levels early would be tested against a build that no longer exists.

## The art bank (uses spare AI Studio time)

Art does not depend on balance numbers, so it can run ahead of everything else. For each world Claude writes an **art list**: every map, tower, creature and effect that world needs, with a short description and the size and file rules. Whenever Mr. Scott has free AI Studio time and nothing in the build queue, he makes pieces from the art list. They wait in the Studio until their level's World sitting uses them.

This is the best use of the free graphics time: it never blocks on Claude and never risks the build.

## Rules that keep the build on track

1. **One Claude session writes at a time.** Other chats can answer questions and read, but only one updates the repo. Two writers collided on Dec 7 and made a duplicate test entry.
2. **Run prompts in the listed order, by number.** "Run S-###". The Status line tells AI Studio what is finished.
3. **If AI Studio says prewritten code does not fit, stop.** Bring it to Claude. No improvising.
4. **Decisions once.** Claude asks all of a level's questions together at stage 1. Answers go into the decisions list the same day, and nobody asks again.
5. **Small look changes go straight to AI Studio** (a color, a button spot, a typo). Anything touching words, speech, balance or settings goes through Claude.
6. **Listen before play.** A wrong clip found at stage 4 costs one re-record. Found by a student, it teaches the wrong sound.
7. **No new level starts while a problem ranked 1 or 2 is open** on the level before it.
8. **World gate.** Before the first level of a new world: the Power Plan numbers for that world are locked, the word plan for it is checked, and its art list exists.

## Which Claude model, to save credits

| Job | Model |
|---|---|
| Level brief; first test of a new world; balance and speech judgment | Opus |
| Prewriting code; routine tests; fix prompts | Sonnet |
| Trimming docs, rerunning checkers, rebuilding the listening page | Haiku |

One Opus session per level (the brief) is the target. Everything else should fit in Sonnet.

## Where the build is today, in this workflow

| Level | Words (stages 1 to 4) | World (stage 5) | Test, balance, play (6 to 9) |
|---|---|---|---|
| W3-L4 Mistveil Gorge | Done; 2 clips in S-126 | Waiting: own map, Sentinel Lens, Mist Stalker, Avalanche Ram | Waiting |
| W3-L5 The Silver Crown | Done | Waiting: own map, Flak Cannon, Storm Hawk, Ice Gargoyle | Waiting |
| W3-L6 Stormspire Keep | Built; 3 clips in S-126; full test running | Waiting: own map, Flamethrower, boss creature, Rift Seal | Waiting |
| World 4 | Word plan done | Needs the world gate | Not started |

The World sittings for all three World 3 levels wait on one thing: the Power Plan lock (fix round 3 after Dec 9, then steps 3 and 4).

## Proposed order from here

1. Finish the queue: S-126, S-121, S-122, S-124, S-125. Sync. Listen to the five re-records.
2. Fix round 3 (Opus, after Dec 9), then Mr. Scott's game-feel decisions, then lock the Power Plan.
3. In the meantime, Claude writes the **World 3 art list** so Mr. Scott can start the art bank: three maps, three towers, five creatures and the boss.
4. World sittings for W3-L4, W3-L5 and W3-L6, one level at a time through stages 5 to 9.
5. Retune Worlds 1 to 3 once, to the plan.
6. World 4 Level 1 is the first level to go through all nine stages in order.

## What Mr. Scott needs to decide about this proposal

1. Is three sittings per level realistic for your AI Studio limits, or should the Words sitting be split when a level has more than about 100 clips?
2. Do you want the art bank? If yes, Claude writes the World 3 art list next.
3. Is playing each level on Normal and Expert the right play check, or do you want Hard in there too?
