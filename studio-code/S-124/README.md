# S-124: Lab counts battle orders, scout reports and Rift Seals as word reads

Tested on Studio commit 82d82d1 (December 6, 2026). Lab only. The live game never loads this code.

| File here | Goes to | How |
|---|---|---|
| `readingExtras.ts` | `src/balance/readingExtras.ts` (new file) | Copy the whole file exactly |
| `sim.ts.patch` | `src/balance/sim.ts` | Reference only. The prompt lists each small change (steps 2a to 2g) with the exact lines. The patch shows the same changes against 82d82d1 |

What Claude tested: lint passes; with the switch `LAB_READING_EXTRAS_ON` set to false every Lab cell tested gives the same result hash as the old code; with it on, levels without extras (W1-L1, W3-L4) still match and only W3-L5 and the Power Plan levels change. Results and the scripts to rerun them are in `tools/lab-extras/`.

One change since the test: `'w3-l6'` (the World 3 boss level, added by S-120) was added to `SEAL_LEVEL_IDS`. That level did not exist on 82d82d1, so no tested number moves.
