# Power Plan step 2, World 4 first pass (December 5, 2026, Opus)

Scratch copy of Studio c997ad9 patched by `tools/power-plan/w4_patch.py`. Stand-in maps: W4-L1 Dawnbreak Terrace, L2 Stonewatch Pass, L3 Skyreach Bridge, L4 Crucible Bastion, L5 Furnace Core. New economy on (kill cap 40 a wave, reading pay x1.15 in World 4). Piercing Rail back with pierce 3. Chain Harpoon, Twin Laser, Cluster Mortar locked. Camo, the Sentinel Lens and second rift openings are not modeled. 2 Lab seeds per number (about +/- 8).

| Level | Expert bal / W / A (ramp) | Hard | Normal | Easy |
|---|---|---|---|---|
| W4-L1 | 0.40 / 100 / 81 (81.5) | 0.38 / 100 / 89 (87.5) | 0.54 / 100 / 96 | 0.33 / 100 / 93 |
| W4-L2 | 0.37 / 95 / 79 (80) | 0.306 / 100 / 89 (86) | 0.416 / 95 / 88 | 0.222 / 100 / 99 |
| W4-L3 | 0.31 / 100 / 89 (78.5) | 0.316 / 95 / 86 (84.5) | 0.45 / 100 / 95 | 0.315 / 95 / 92 |
| W4-L4 | 0.37 / 95 / 81 (77) | 0.376 / 95 / 83 (83) | 0.486 / 100 / 96 | 0.348 / 100 / 99 |
| W4-L5 | 0.30 / 90 / 68 (75.5) | 0.305 / 100 / 87 (81.5) | 0.341 / 90 / 88 | 0.281 / 100 / 99 |

Must-have alarm (Lab W / A):

| Cell | All towers | Without newest | Without Rails |
|---|---|---|---|
| W4-L1 Expert | 100 / 81 | 100 / 88 (no Harpoon) | 45 / 23 |
| W4-L1 Hard | 100 / 89 | 100 / 99 | 30 / 8 |
| W4-L2 Expert | 95 / 79 | 100 / 68 (no Laser) | 60 / 44 |
| W4-L2 Hard | 100 / 89 | 95 / 87 | 100 / 93 |
| W4-L3 Expert | 100 / 89 | 90 / 78 (no Mortar) | 100 / 68 |
| W4-L3 Hard | 95 / 86 | 85 / 76 | 100 / 78 |
| W4-L4 Expert | 95 / 81 | 35 / 27 (no Fog) | 55 / 48 |
| W4-L4 Hard | 95 / 83 | 50 / 34 | 75 / 55 |
| W4-L5 Expert | 90 / 68 | 100 / 90 (no Net) | 100 / 90 |
| W4-L5 Hard | 100 / 87 | 95 / 83 | 100 / 90 |

Towers in the 20 best plans: rail 20, flame 17, archer 15, tesla 14, acid 13, golem 12, ember 12, gravity 11, laser 9, harpoon 8, fog 8, mortar 7, frost 6, spike 4, foam 4, flak 4, net 1.

Read (Claude):
- World 4 fails rule 3. Rails carry W4-L1 and W4-L2 Expert and W4-L4; Poison Fog is required on W4-L4. Net Launcher is a dead tower.
- Cause found in step 1b: range is unpriced. Every trail takes the same time to walk (pathUnitFactor 0.055), so a long trail means faster creatures and less time in each circle, and long-range towers keep creatures in reach about 1.35x longer than medium ones. With time in reach added, the paper sheet agrees with the robot (Piercing Rail carry 1.6 to 1.9 in World 4).
- Next: test the range fixes (price, damage, or later unlock) on the robot, then retune World 4 and run Worlds 5 to 8.
