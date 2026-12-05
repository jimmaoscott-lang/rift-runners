# Power Plan step 2, size check of planned towers (December 5, 2026, Opus)

Scratch copy of Studio c997ad9 with the World 4 stand-in, fix D, second answers and robot patches (same setup as the W4 rerun). Studio repo only read. Raw: `step2-size-raw/`. Tools: `tools/power-plan/size.ts`, `net.ts`, `sizerun.py`, `sizetab.py`, `exp3.py`.

## 1. One tower against one creature stream

`size.ts`: one tower alone, fully upgraded (Level 3 plus its best specialty), at its best spot on the map (70 spots tried), against a stream of one creature made very tough (health x200, no Anchor damage) so the whole stream walks the full trail. Measures damage dealt per crystal spent: damage rate x time in reach x creatures hit. 5 World 4 maps, 8 streams.

Damage per crystal, average of 5 maps (before resize):

| Tower | Reef Crab | Tide Runner | Deep Lurker | Mirror Crab | Gull Swarm | Storm Hawk | Ice Gargoyle | Jelly Drifter |
|---|---|---|---|---|---|---|---|---|
| Archer | 1.56 | 1.58 | 3.26 | 1.82 | 1.72 | 1.64 | 1.46 | 2.26 |
| Ember | 0.72 | 1.08 | 2.16 | 1.26 | 1.10 | 1.18 | 0.94 | 1.48 |
| Tesla | 2.90 | 1.24 | 4.62 | 3.18 | 2.32 | 1.30 | 2.14 | 0.44 |
| Rail | 2.74 | 1.36 | 3.46 | 2.54 | 1.50 | 1.38 | 2.04 | 1.92 |
| Acid | 1.90 | 1.00 | 2.48 | 1.86 | | | | |
| **Flak** | | | | | **0.82** | **0.86** | **0.78** | **1.22** |
| Flamethrower | 1.94 | 2.98 | 5.10 | 3.46 | | | | |
| Harpoon | 2.36 | 1.22 | 3.42 | 2.30 | 2.02 | 2.18 | 3.18 | 2.92 |
| Laser | 1.94 | 1.28 | 6.04 | 0 | 1.30 | 1.48 | 1.94 | 2.70 |
| **Mortar** | **0.98** | **0.98** | **2.34** | **1.24** | | | | |
| Poison Fog | 4.44 | 2.20 | 3.82 | 4.22 | | | | |

Tight packs (gap 0.25 to 0.5) do not rescue the shells: Flak 1.17 on a packed gull swarm (Tesla 3.23), Mortar 1.6 to 1.8 on packed ground (Tesla 2.7 to 2.9).

**Finding:** slow lobbed shells (Ember-type code with a slow fire rate) land far less splash in battle than the paper model credits (up to 2.4x area). Flak and Mortar came out at about half the damage per crystal of built towers in their role. The built Ember Cannon shows the same gap. Harpoon, Laser, Flamethrower and Poison Fog measured level with built towers.

## 2. Net Launcher (support)

`net.ts`: extra damage a partner tower deals with the support tower beside it, per support crystal.

| Partner, stream | Frost a | Frost b | Net a (Grounding) | Net b (Barbed) |
|---|---|---|---|---|
| Tesla, Reef Crab | 2.95 to 4.24 | 3.46 to 5.13 | 1.68 to 3.01 | 3.41 to 5.03 |
| Archer, Storm Hawk | 0.47 to 0.52 | 1.47 to 1.69 | 0.34 to 0.43 | 1.74 to 2.02 |
| Flamethrower, Gull Swarm | 0 | 1.76 to 2.41 | **4.36 to 7.27** | 2.43 to 3.39 |

Net is sized fine: Barbed Nets match Frost, and Grounding Nets are the strongest support in the test when a ground tower faces fliers. It cost 14% more than Frost for the same help.

## 3. Resize (Claude's call)

- **Flak damage x2.1** (scale 0.457 to 0.961): now 1.88 average on fliers (Archer 1.76, Rail 1.72, Tesla 1.68).
- **Mortar damage x1.8** (scale 0.813 to 1.464): now 2.43 average on ground (Rail 2.55, Tesla 3.19, Flamethrower 3.24, Fog 4.05).
- **Net Launcher price x0.88**: 88, upgrades 62 and 92, specialties 145 (Level 3 plus specialty 387, Frost 385).
- **Harpoon unchanged** (already level in battle).
- In the sheet tools: `tune.py` BATTLE factors (flak 2.1, mortar 1.8); Net price in `power_plan_spec.py`. In the robot: env `CAL=flak=2.1,mortar=1.8 PRICE=net=0.88`.

## 4. Side tests (4 seeds unless noted)

| Test | Result |
|---|---|
| Rail Turret limit 2, W4-L1 Expert (2 seeds) | 95 / 79 (limit 3: 100 / 76). No change: the problem is the average plan without Rails, and a limit does not touch it. **Dropped.** |
| Rail Turret limit 2, W4-L4 Expert and Hard (2 seeds) | 100 / 72 and 95 / 83. Same as limit 3. |
| Barnacle Brute armor 0.4 (2 seeds) | Not trustworthy: the robot only treats armor 0.5 and up as heavy, so 0.4 changes its tower picks instead of the level (W4-L4 Expert read harder, 90 / 61). **Kept at 0.5.** |
| Harpoon pierces armor from Level 1 | W4-L1 Expert without Rails 63 / 51 (was 60 / 50); W4-L4 Expert without Rails 53 / 50. **Dropped.** |

## 5. World 4 rerun, Hard and Expert, 4 Lab seeds (101, 202, 303, 404)

Retuned to the ramp with the resize, then the alarm. Lab W / A = best plan plus 75th-percentile plan on fresh rolls.

| Cell | Health | All towers (ramp) | No newest | No Rails | No Flamethrower |
|---|---|---|---|---|---|
| W4-L1 Expert | 0.311 | 100 / 87 (81.5) | 95 / 84 | **60 / 50** | 85 / 66 |
| W4-L1 Hard | 0.306 | 100 / 90 (87.5) | 98 / 83 | 90 / 76 | 95 / 88 |
| W4-L2 Expert | 0.325 | 98 / 84 (80) | 100 / 84 | 100 / 78 | 98 / 84 |
| W4-L2 Hard | 0.321 | 98 / 90 (86) | 98 / 85 | 93 / 80 | 93 / 80 |
| W4-L3 Expert | 0.285 | 95 / 78 (78.5) | 100 / 85 | 98 / 73 | 98 / 78 |
| W4-L3 Hard | 0.282 | 93 / 85 (84.5) | 95 / 88 | 100 / 72 | 98 / 85 |
| W4-L4 Expert | 0.308 | 100 / 77 (77) | 83 / 62 (no Fog) | **65 / 54** | 90 / 75 |
| W4-L4 Hard | 0.289 | 93 / 87 (83) | 93 / 78 | 90 / 75 | 95 / 91 |
| W4-L5 Expert | 0.267 | 100 / 73 (75.5) | 100 / 81 (no Net) | 100 / 68 | 100 / 92 |
| W4-L5 Hard | 0.277 | 93 / 74 (81.5) | 100 / 86 (no Net) | 100 / 87 | 85 / 78 |

Towers in the 40 best plans (was): Flamethrower 37 (33), Rail 34 (34), Archer 28, Tesla 25 (Overcharge 15), Golem 20, Frost 18, Gravity 17, Acid 16, **Mortar 16 (0)**, Ember 14, Fog 13, **Flak 9 (0)**, Laser 8 (5), Foam 6, **Net 5 (1)**, Spike 2, **Harpoon 1 (1)**.

## Read (Claude)

- **Resize worked.** Mortar, Flak and Net now earn places in best plans. Ramp reachable on all 10 cells (W4-L5 Hard tunes noisily: 74 to 95 at nearly the same number).
- **No-Rail rule: 8 of 10 cells pass** (was 6). Hard passes everywhere (W4-L1 and W4-L4 at the 90 line). Fails: W4-L1 Expert and W4-L4 Expert. On both, the robot's best plan wins without Rails every time (95 to 100 Anchor); what fails is the average plan. Rails make a middling Expert plan safe.
- **Fog on W4-L4 Expert:** 83 / 62 without it (was 70 / 56); best plan wins without it (100 / 92). Same pattern as the Rail.
- **Harpoon has no job.** Level with the Rail in battle, but the Rail pierces armor from Level 1 and does the same work, so nobody builds a Harpoon. Needs a distinct job or a cut (next session, Claude's call).
- **Paper model over-credits shell splash.** With the battle factor on top, Siege Mortar now reads as the top tower on paper in World 8. Fix the paper splash credit for slow shells in `power_model.py` (so the factors move into the formula), then run the size check on the Worlds 5 to 8 shell towers (Cryo Cannon, Rocket, Plasma, Photon, Starfall, Nova, Fortress) before the Worlds 5 to 8 robot run.

## Question for Mr. Scott (rule 3 on Expert)

Rule 3 says a level must be winnable without its newest tower. On W4-L1 and W4-L4 Expert, a strong plan wins without Rails (or without Poison Fog), but a so-so plan needs them. Claude's recommendation: on Expert, rule 3 passes when the best plan wins without the tower (Expert is meant to need a good plan); Hard keeps the strict rule (a so-so plan must still win).
