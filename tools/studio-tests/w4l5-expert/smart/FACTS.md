# Helper facts: W4-L5 "The Leviathan Deep" (tower defense, Balance Lab simulator)

You design a tower plan for one level of a reading tower-defense game and test it in the game's own Balance Lab simulator.
Work ONLY in `/home/claude/studio-h` (a read-only copy of the game code; never edit it) and your own folder `/home/claude/helpers/hN/`.
Do NOT open: `/home/user/rift-runners/` (any file), `/home/claude/studio/` (another copy), other helpers' folders, or anything named bestKnownPlans with plans in it. Other people's plans must not influence yours.

## Map (coordinates u, v from 0 to 1; u left to right, v top to bottom; the screen is 16:9)
- Two roads that never meet until the Anchor (the altar camp) at (0.500, 0.500).
- West road (path 0) from the west rift (0.081, 0.281): `W4_LEVEL5.pathUv` in `src/data/level1.ts` (line ~8382). It zigzags: three down-and-up folds (bottoms near v 0.70, tops near v 0.22), then runs into the camp from the west along v 0.50.
- East road (path 1) from the east rift (0.960, 0.700): `extraPathsUv[0]`. Mirror image: folds with tops near v 0.30, bottoms near v 0.78, into the camp from the east.
- No-build areas: `noBuildPolys` (shrine altar and pillars in the middle, west cliff, east reef and wreck). Water areas: `waterPolys` (north bay, south bay; only the Net Boat goes on water). Towers also may not sit too close to the road or to each other. Use `spot.mts` (below) to check.
- Tower ground rules: `src/data/placement.ts`, `src/data/buildGround.ts`.

## Money
- 700 start crystals. After that, income is mostly reading words between waves (about 21 crystals a word, 29 for a rune, a bonus at a streak of 8, lock bonuses), plus a few crystals per kill and a wave-clear bonus. The simulator models this; your plan just lists what to buy and before which wave. The simulator buys an item only when it can afford it, in your plan's order, so a plan that asks too early just waits. Ask for things roughly when income allows.
- Leftover crystals are spent automatically on the cheapest upgrades of towers you own (Check 21's setting).

## Towers (all in `DEFENDERS`, `src/data/level1.ts` line ~1084: cost, `up` upgrade costs for levels 2 and 3, per-level stats, `spec` a and b specialties with cost)
Available here: `W4_LEVEL5.defenders` (all World 1 to 4 towers plus the Net Boat). Notable: harpoon (Harpoon Gun, aims at the FIRST creature), laser, rail, lens (Sentinel Lens: reveals hidden/camo creatures for nearby towers), frost (Frost Totem: slows), mortar (Tide Mortar), golem (Stone Golem: stands on the road, holds creatures), fog (Poison Fog: on the road, damage over time, stops Brute regrowth), flak (anti-air), archer, tesla, net (Net Boat, on water), and others. Read the defs and the sim (`src/balance/sim.ts`) to learn what they do.

## Creatures (`CREATURES`, line ~1801; World 4 ones from line ~2092)
Reef Crab (armor), Gull Swarm (flying, fast, weak), Mirror Crab (lasers do nothing: laserResist 1.0), Deep Lurker (big, slow), Siren (heals others), Tide Runner (fast), Barnacle Brute (armor, regrows 5%/s unless fire/acid/fog), Jelly Drifter (flying, immune to zap), Eel Strike (fast, leaps traps), Pirate Wraith (flying, HIDDEN: towers need a Sentinel Lens nearby to see it), The Leviathan (boss, 1,600 base health, Final Wave only, east road only).

## Waves: `W4_LEVEL5.waves` (line ~8549). Same list on every difficulty; only creature health scales.
- `path: 'both'` groups alternate between the two rifts. `path: 1` = east road only. Pirate Wraiths and the Leviathan use ONLY the east road.
- The last wave in the list is the Final Wave (with the Leviathan). The number of waves played depends on reading (the game ends after the reading locks close), about 7 to 9 in the Lab.
- Difficulty health (`overrideBalanceScale`): the ladder you test is below. Lab reading accuracy: Normal 0.6, Hard 0.8, Expert 1.0 (the runner sets it).
- The Anchor has 20 points. A win = surviving the Final Wave.

## Plan format (JSON file: an array)
```json
[
  { "type": "harpoon", "position": { "u": 0.19, "v": 0.45 }, "buyBeforeWave": 1,
    "upgrades": [ { "level": 2, "buyBeforeWave": 3 }, { "level": 3, "buyBeforeWave": 4 }, { "spec": "b", "buyBeforeWave": 6 } ] }
]
```
Specialty requires level 3 first. Order in the file = buying order within a wave.

## Tools (run from `/home/claude/studio-h`, always with `</dev/null` at the end)
- Legal spots: `NEW=/home/claude/studio-h node_modules/.bin/tsx /home/claude/helpers/spot.mts PLAN.json </dev/null` prints warnings and the nearest legal spot for each illegal tower. `SEARCH=type,u,v` env finds the nearest legal spot for one new tower beside the plan's towers.
- Run: `NEW=/home/claude/studio-h node_modules/.bin/tsx /home/claude/helpers/run.mts PLAN.json DIFF H1,H2,... </dev/null` (DIFF = expert, hard or normal). Prints placement warnings, then per health: wins of 8 seeds, average Anchor left (of 20), waves, towers built, upgrades, leaks per run by creature, kills by weapon. `V=1` adds per-seed wave lines `[wave, anchorAfter, crystalsFromReading, crystalsSpent, built, upgrades]`. Each call takes about a second.
- You may write small extra scripts in your own folder that import `src/balance/sim.ts` (e.g. `simulateBattle`) to study the map, but your reported numbers must come from `run.mts`.

## Health ladders
- Expert: 0.16, 0.18, 0.20, 0.22, 0.24
- Hard: 0.08, 0.095, 0.11, 0.13
- Normal: 0.06, 0.07, 0.09, 0.11
