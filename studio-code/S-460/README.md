# S-460: the Lab pays a Mega Forge what the game pays

Written and tested by Claude (Dec 26, 2026) on a scratch copy of Studio 0aa880a. Lab only: no student screen and no game rule changes.

The game adds a flat 115 crystals for a Mega Forge in every world (`RuneForgePanel.tsx`: the world's reading pay scale is applied to the word, then `FORGE_CONFIG.mega` is added). The Lab multiplied the 115 by the world's scale too, so its reader got 132 in World 4 and 231 in World 8. The Lab's reader was richer than a real student, most of all on Expert in Worlds 7 and 8.

| File | What to do |
|---|---|
| `sim.ts.edits.txt` | src/balance/sim.ts, 3 blocks (all inside `runPreWaveReading`) |
| `labTypes.ts.edits.txt` | src/balance/labTypes.ts, 1 block: the robot version becomes v3.3 |

Tests: lint and build pass; the edit files give exactly the tested files (`tools/studio-tests/apply_edits_check.py`). `tools/studio-tests/s460/s460.test.mts`, 5 of 5: 16 battles in Worlds 1 to 3 are the same as before; in World 8 a Wave with no Mega Forge pays the same and the first Mega Forge pays 115 where it paid 231. Rift Edge plan A on Expert, 16 rolls with a 95% reader: 16 wins before, 10 after.
