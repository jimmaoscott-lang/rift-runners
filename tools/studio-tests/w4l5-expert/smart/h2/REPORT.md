# Helper 2 report: Golem and Fog plan for W4-L5

Style: one Stone Golem and one Poison Fog on each road (both around road share 0.76 to 0.90), with damage towers behind them, and one Sentinel Lens on the east road.

**Best version: /home/claude/helpers/h2/v4.json**

Every version shows 0 warnings in spot.mts. Wave 1 buys stay within 700 crystals (v4: 690). Every number below comes from run.mts with 8 seeds.

## Versions
- **v1:** Golem and Fog on both roads plus the Lens in Wave 1. Mortars and Harpoons (one of each per road) in Wave 2. Nothing hit fliers in Wave 1, so Gull Swarms (7 per run) and the first Wraith leaked. Lost everywhere.
- **v2:** added an Archer per road in Wave 1 and a Flak per road in Waves 3 and 4. Normal 8/8, Hard 5 to 7/8, Expert 0/8. Eel Strike became the top leak: it leaps the Golem and the Fog and crosses the road in about 7.5 s on Expert.
- **v3:** a leak diagnostic split leaks by road and wave. The Wave 1 and 2 Wraiths always leaked: the Lens does no damage, and Archers do only 60% to Wraiths. Fix: an East Flak in Wave 1 next to the Lens at (0.653, 0.502). Against eels: two Archers per road rushed to Volley (Harpoons dropped), plus a Frost Totem per road. Golem kept at Level 2. Result: Hard 7 to 8/8, Expert 0.16 4/8.
- **v4:** at Expert 0.20 the plan reached the Final Wave with 14 to 18 Anchor, then lost it all to the Leviathan, 4 Wraiths and Deep Call eels on the east road. Added an East Rail (targets the strongest, Shatter Coil by Wave 7), a second East Mortar (Wave 6), Siege on East Mortar 1, a second East Flak (Wave 7), Corrosive Fog on the east (Wave 8) and a 3rd West Archer. Frost reaches Level 3 by Wave 6. Result: Expert 0.16 and 0.18 8/8, Expert 0.20 1/8.

Scratch variants between versions are in scratch/. A West Flak in Wave 3 did worse. Dropping Frost did worse.

## Results (wins/8, average Anchor, top leaks per run)
### Expert
| H | v1 | v2 | v3 | v4 |
|---|---|---|---|---|
| 0.16 | 0/8, 0: gull 7.5, wraith 4, eel 2.5 | 0/8, 0: eel 5.1, wraith 2.3, jelly .8 | 4/8, 5.8: eel 2.4, wraith 1.3, Leviathan .8 | 8/8, 16.3: wraith .9, eel .1, Leviathan .1 |
| 0.18 | 0/8, 0: gull 7.3, wraith 3.9, eel 2.9 | 0/8, 0: eel 6, wraith 2.4, jelly .8 | 0/8, 0: eel 3.1, wraith 2.6, Leviathan .8 | 8/8, 4.3: wraith 1.6, eel 1.1, Leviathan .6 |
| 0.20 | 0/8, 0: gull 7, wraith 4, eel 3 | 0/8, 0: eel 6.9, wraith 2.1, jelly 1 | 0/8, 0: eel 4.9, wraith 3.5, Leviathan .5 | 1/8, 0.1: eel 4.1, wraith 2.8, Leviathan .8 |
| 0.22 | 0/8, 0: gull 7, wraith 3.5, eel 3.5 | 0/8, 0: eel 6.6, jelly 2.3, wraith 1.1 | 0/8, 0: eel 5.8, wraith 2.5, jelly 1.5 | 0/8, 0: eel 6.5, wraith 1.9, jelly 1.5 |
| 0.24 | 0/8, 0: gull 7, eel 3.6, wraith 3.1 | 0/8, 0: eel 5.9, jelly 2.6, wraith 1.3 | 0/8, 0: eel 5.6, jelly 1.9, wraith 1.9 | 0/8, 0: eel 6.6, jelly 1.9, gull 1.1 |
### Hard
| H | v1 | v2 | v3 | v4 |
|---|---|---|---|---|
| 0.08 | 2/8, 1.1: gull 6.6, wraith 5 | 7/8, 14: wraith 1.5, eel .6 | 8/8, 20 | 8/8, 20 |
| 0.095 | 0/8, 0: gull 6.6, wraith 5 | 6/8, 12: wraith 1.9, eel .9 | 8/8, 20 | 8/8, 20 |
| 0.11 | 0/8, 0: gull 6.6, wraith 4.9 | 6/8, 12: wraith 1.9, eel 1.8 | 8/8, 19.5: eel .1, jelly .1 | 8/8, 19.5: eel .1, jelly .1 |
| 0.13 | 0/8, 0: gull 6.8, wraith 5.1 | 5/8, 8.8: wraith 2.3, eel 1.4 | 7/8, 17: wraith .5, eel .4 | 8/8, 18.8: eel .5, jelly .1 |
### Normal
| H | v1 | v2 | v3 | v4 |
|---|---|---|---|---|
| 0.06 | 2/8, 0.5: gull 6, wraith 2.8 | 8/8, 20 | 8/8, 20 | 8/8, 20 |
| 0.07 | 2/8, 1: gull 6, wraith 2.8 | 8/8, 20 | 8/8, 20 | 8/8, 20 |
| 0.09 | 2/8, 0.8: gull 6, wraith 3 | 8/8, 20 | 8/8, 20 | 8/8, 20 |
| 0.11 | 0/8, 0: gull 6, wraith 3.1 | 8/8, 19.8: wraith .1 | 8/8, 20 | 8/8, 20 |

## v4 plan
| Tower | u, v | Buy | Upgrades |
|---|---|---|---|
| Golem W | .381, .320 | 1 | L2 w8 |
| Golem E | .615, .670 | 1 | L2 w8 |
| Fog W | .372, .266 | 1 | L2 w3, L3 w5 |
| Fog E | .628, .723 | 1 | L2 w3, L3 w5, Corrosive w8 |
| Lens E | .653, .502 | 1 | none |
| Flak E | .642, .400 | 1 | L2 w3, L3 w6 |
| Archer W | .364, .423 | 1 | L2 w3, L3 w4, Volley w5 |
| Archer E | .640, .569 | 2 | L2 w3, L3 w4, Volley w5 |
| Archer E2 | .624, .470 | 2 | same |
| Mortar E | .716, .773 | 2 | L2 w5, L3 w7, Siege w7 |
| Mortar W | .300, .300 | 2 | L2 w5, L3 w8 |
| Archer W2 | .350, .500 | 3 | L2 w3, L3 w4, Volley w5 |
| Frost W / E | .314, .247 / .584, .703 | 4 | L2 w5, L3 w6, Glacier w8 |
| Rail E | .670, .380 | 5 | L2 w6, L3 w6, Shatter Coil w7 |
| Archer W3 | .280, .453 | 4 | L2 w5, L3 w6, Volley w7 |
| Mortar E2 | .720, .530 | 6 | L2 w7, L3 w8 |
| Flak E2 | .794, .462 | 7 | L2 w8 |

## Leak lessons
- **Eel Strike is the Expert wall.** It leaps the Golem and the Fog, so this style cannot hold it. Above Expert 0.20 the Anchor is gone by Wave 6 or 7, mostly to eels.
- **Expert 0.20 is decided in the Final Wave.** The Leviathan (14 Anchor if it leaks), the Wraiths and the Deep Call eels all come on the east road.
- **Wraiths:** the Lens only reveals them and does no damage in the sim. Physical Flak next to the Lens is the fix.
- **Ground:** Golem, Fog and Mortar hold every ground creature except eels. Damage per crystal: Mortar about 14, Archer about 7, Fog about 6.6.

## Helper scripts (this folder)
- fix.mts: moves towers to legal spots, in order.
- scan.mts: finds legal spots by how much road they cover.
- cov.mts: road coverage for each tower.
- diag.mts with simdiag.ts: leaks by road and wave, plus damage per crystal. simdiag.ts is a copy of sim.ts with one leak hook added, used for diagnosis only.
