# S-124: Lab counts battle orders, scout reports and Rift Seals as word reads

Tested on Studio commit 82d82d1 (December 6, 2026). Lab only. The live game never loads this code.

| File here | Goes to | How |
|---|---|---|
| `readingExtras.ts` | `src/balance/readingExtras.ts` (new file) | Copy the whole file exactly |
| `sim.ts.patch` | `src/balance/sim.ts` | Reference only. The prompt lists each small change (steps 2a to 2g) with the exact lines. The patch shows the same changes against 82d82d1 |

What Claude tested: lint passes; with the switch `LAB_READING_EXTRAS_ON` set to false every Lab cell tested gives the same result hash as the old code; with it on, levels without extras (W1-L1, W3-L4) still match and only W3-L5 and the Power Plan levels change. The test used this exact `readingExtras.ts`, including the card ramp (3, 4, 5, then every gap; Mr. Scott, Dec 6). Results and the scripts to rerun them are in `tools/lab-extras/`.

`SEAL_LEVEL_IDS` includes `'w3-l6'` (the World 3 boss level, added by S-120). That level does not exist on 82d82d1, so it was in the file during the test but no tested cell could use it. Claude checks it after S-120 is synced.
