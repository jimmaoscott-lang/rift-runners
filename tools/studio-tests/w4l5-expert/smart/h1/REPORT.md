# Helper 1 report: Harpoon and Laser tall plan, W4-L5 The Leviathan Deep

Style: Harpoon Guns and Lasers on the road folds, upgraded tall (L2, L3, specialty b). One Sentinel Lens on the east road for the Pirate Wraiths; two Poison Fogs as minor support from v3. All numbers from run.mts (8 seeds). All versions: spot.mts 0 warnings. Wave 1 plan purchases stay within the 700 start crystals (v1 630, v2 to v4 610).

Key facts learned: Harpoon and Laser specialty a are locked on this level (the Lab swaps to b). The east road is the harder one. The wall at Expert is Wave 5 (fixed by v3) and then the Final Wave (Eel Strikes, including the Leviathan's called Eels near the camp end of the east road).

**Best version: v4 (`/home/claude/helpers/h1/v4.json`).** v3 is close behind (same Hard and Normal; 1 fewer Expert win at 0.22).

## v1 (`/home/claude/helpers/h1/v1.json`)

Start plan. Wave 1: Harpoon at the west fold (0.19,0.44), Harpoon at the east fold (0.81,0.54), Sentinel Lens (0.73,0.52), Laser west (0.27,0.48); Laser east (0.80,0.40) before Wave 2; second Harpoons (0.26,0.36) and (0.64,0.56) before Wave 4. All towers go L2, L3, then specialty b. Result: Expert collapses by Wave 5. Reef Crabs leak in Wave 1 on the east (one Harpoon there is busy with Gulls and the Wraith) and Mirror Crabs leak in Wave 2 (lasers cannot touch them).

| Difficulty | Health | Wins | Avg Anchor | Avg waves | Top leaks per run |
|---|---|---|---|---|---|
| expert | 0.16 | 4/8 | 1.6 | 8.5 | eelstrike 3.4, barnaclebrute 1.6, mirrorcrab 0.9 |
| expert | 0.18 | 0/8 | 0 | 5.4 | mirrorcrab 3, reefcrab 2, eelstrike 1.3 |
| expert | 0.2 | 0/8 | 0 | 5 | mirrorcrab 4.1, reefcrab 2, eelstrike 0.9 |
| expert | 0.22 | 0/8 | 0 | 4.8 | mirrorcrab 3.6, reefcrab 2.9, eelstrike 0.4 |
| expert | 0.24 | 0/8 | 0 | 4.5 | mirrorcrab 3.5, reefcrab 3, tiderunner 0.5 |
| hard | 0.08 | 8/8 | 16.5 | 9.6 | eelstrike 1.4, siren 0.1, barnaclebrute 0.1 |
| hard | 0.095 | 6/8 | 15 | 9.6 | eelstrike 1.5, barnaclebrute 0.4, leviathan 0.1 |
| hard | 0.11 | 6/8 | 14.8 | 9.6 | eelstrike 1.1, barnaclebrute 0.4, leviathan 0.3 |
| hard | 0.13 | 6/8 | 13.6 | 9.6 | eelstrike 1.1, barnaclebrute 0.8, leviathan 0.1 |
| normal | 0.06 | 8/8 | 20 | 10.4 | none |
| normal | 0.07 | 8/8 | 20 | 10.4 | none |
| normal | 0.09 | 8/8 | 20 | 10.4 | none |
| normal | 0.11 | 8/8 | 19.5 | 10.4 | eelstrike 0.3 |

## v2 (`/home/claude/helpers/h1/v2.json`)

Four Harpoons in Wave 1 (two per road, on the best-covering fold spots: W (0.19,0.44),(0.27,0.48); E (0.81,0.54),(0.73,0.52)) plus the Lens at (0.80,0.40) = 610 crystals. All four to L2 before Wave 2; two Lasers (0.20,0.56) and (0.80,0.30) before Wave 3. Fixed Waves 1 to 4 (Anchor 17 to 20 after Wave 4), but Wave 5 (7 Mirror Crabs, 5 Brutes, 12 Gulls, 3 Wraiths, Sirens, Eels) still breaks Expert 0.20+.

| Difficulty | Health | Wins | Avg Anchor | Avg waves | Top leaks per run |
|---|---|---|---|---|---|
| expert | 0.16 | 2/8 | 3 | 8.5 | eelstrike 3.5, barnaclebrute 1.6, siren 0.9 |
| expert | 0.18 | 1/8 | 1.6 | 8.4 | eelstrike 3.9, barnaclebrute 1.5, mirrorcrab 1.5 |
| expert | 0.2 | 0/8 | 0 | 6.3 | eelstrike 2.9, mirrorcrab 2.5, barnaclebrute 1.6 |
| expert | 0.22 | 0/8 | 0 | 5 | mirrorcrab 3.3, eelstrike 2, barnaclebrute 1.6 |
| expert | 0.24 | 0/8 | 0 | 5 | eelstrike 2.5, mirrorcrab 2.4, barnaclebrute 2 |
| hard | 0.08 | 8/8 | 19.3 | 9.6 | eelstrike 0.4 |
| hard | 0.095 | 6/8 | 15 | 9.6 | eelstrike 1.1, barnaclebrute 0.4, leviathan 0.3 |
| hard | 0.11 | 6/8 | 15 | 9.6 | eelstrike 0.8, barnaclebrute 0.4, leviathan 0.3 |
| hard | 0.13 | 6/8 | 13.8 | 9.6 | eelstrike 1.5, barnaclebrute 0.6, leviathan 0.3 |
| normal | 0.06 | 8/8 | 20 | 10.4 | none |
| normal | 0.07 | 8/8 | 20 | 10.4 | none |
| normal | 0.09 | 8/8 | 20 | 10.4 | none |
| normal | 0.11 | 8/8 | 19.8 | 10.4 | eelstrike 0.1 |

## v3 (`/home/claude/helpers/h1/v3.json`)

Leak study (walling one road at a time) showed the EAST road was the weak side (it also gets every Wraith, and Harpoons shoot fliers first, so Gulls and Wraiths pull them off the Mirror Crabs). Also found: in w4-l5 the Harpoon and Laser specialty a is locked, so every specialty is b (Anchor Harpoon, Focus Laser). Changes: the first fold Harpoon on each road rushes to Anchor Harpoon by Wave 4; a third east Harpoon at the camp end (0.64,0.56) before Wave 3 (also covers where the Leviathan calls its Eels); Lasers bought before Wave 2; two Poison Fogs on the road folds between the Harpoon pairs (0.77,0.54) and (0.23,0.46) before Wave 3 (minor support: strips armor, stops Brute regrowth and Siren heals); late Lasers (0.36,0.44) and (0.84,0.38) before Wave 4. Wave 5 now costs 0 to 3 Anchor; the Final Wave is where runs are lost.

| Difficulty | Health | Wins | Avg Anchor | Avg waves | Top leaks per run |
|---|---|---|---|---|---|
| expert | 0.16 | 8/8 | 18.5 | 8.5 | eelstrike 0.5, barnaclebrute 0.1 |
| expert | 0.18 | 8/8 | 14.5 | 8.5 | eelstrike 2, barnaclebrute 0.4 |
| expert | 0.2 | 6/8 | 7.4 | 8.5 | eelstrike 3.3, barnaclebrute 0.6, mirrorcrab 0.3 |
| expert | 0.22 | 1/8 | 1.9 | 8.5 | eelstrike 4.8, barnaclebrute 1.3, mirrorcrab 0.9 |
| expert | 0.24 | 1/8 | 1.6 | 8.3 | eelstrike 4.3, mirrorcrab 1.5, barnaclebrute 1.5 |
| hard | 0.08 | 8/8 | 20 | 9.6 | none |
| hard | 0.095 | 8/8 | 20 | 9.6 | none |
| hard | 0.11 | 8/8 | 20 | 9.6 | none |
| hard | 0.13 | 8/8 | 18 | 9.6 | eelstrike 0.1, leviathan 0.1 |
| normal | 0.06 | 8/8 | 20 | 10.4 | none |
| normal | 0.07 | 8/8 | 20 | 10.4 | none |
| normal | 0.09 | 8/8 | 20 | 10.4 | none |
| normal | 0.11 | 8/8 | 20 | 10.4 | none |

## v4 (`/home/claude/helpers/h1/v4.json`)

Final Wave leaks were Eel Strikes (wave Eels plus the six the Leviathan calls on the east road), Sirens and a Brute. Tested moving the late east Laser toward the camp end (worse), Frost Totems (mixed), Fog L2 (no gain at 0.22) and swapping late Lasers to Harpoons. Best: the late west-end tower (0.36,0.44) becomes a Harpoon (Anchor Harpoon path) instead of a Laser; everything else as v3.

| Difficulty | Health | Wins | Avg Anchor | Avg waves | Top leaks per run |
|---|---|---|---|---|---|
| expert | 0.16 | 8/8 | 18.5 | 8.5 | eelstrike 0.5, barnaclebrute 0.1 |
| expert | 0.18 | 8/8 | 15.5 | 8.5 | eelstrike 1.8, barnaclebrute 0.3 |
| expert | 0.2 | 6/8 | 8.4 | 8.5 | eelstrike 3, barnaclebrute 0.4, mirrorcrab 0.3 |
| expert | 0.22 | 2/8 | 2.9 | 8.5 | eelstrike 4.6, barnaclebrute 1.1, mirrorcrab 0.8 |
| expert | 0.24 | 1/8 | 0.6 | 8 | eelstrike 4.1, barnaclebrute 2, mirrorcrab 1.4 |
| hard | 0.08 | 8/8 | 20 | 9.6 | none |
| hard | 0.095 | 8/8 | 20 | 9.6 | none |
| hard | 0.11 | 8/8 | 20 | 9.6 | none |
| hard | 0.13 | 8/8 | 18 | 9.6 | eelstrike 0.1, leviathan 0.1 |
| normal | 0.06 | 8/8 | 20 | 10.4 | none |
| normal | 0.07 | 8/8 | 20 | 10.4 | none |
| normal | 0.09 | 8/8 | 20 | 10.4 | none |
| normal | 0.11 | 8/8 | 20 | 10.4 | none |

## Scratch candidates (not versions)
Between versions I ran quick Expert checks on scratch files in this folder (c3, c4, c5, cA to cC, cF1 to cF3, cG1 to cG3, cH1 to cH3, cI1, cI3 to cI5, cJ). v3 = cG1, v4 = cI3. Notable rejects: Lasers placed at the camp ends instead of the early fold spots (worse), Lasers set to target strongest (worse), late east Laser moved to the camp end (worse), Fog L2 (no gain at 0.22).

## What would help next
Eel Strikes are the top leak everywhere on Expert. The Leviathan calls 3 Eels at 33% and 66% of the east road; a plan needs fast-target damage near the east camp end for the Final Wave. Harpoon specialty a (Chain Harpoon) is locked here, which removes the style's natural answer.
