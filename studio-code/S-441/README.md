# S-441: Keeper Throne picture gaps

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio 4c4a225.

Five spots for the background cutter (`SPRITE_HOLES`), so the white inside three pictures is cut away: the Phase Sniper's fork, beside the Vault Keeper's left arm, two places in his key ring, and by the Vault Drake's legs.

| File | What to do |
|---|---|
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Tests: lint and build pass; the edit file gives exactly the tested file. White pixels left in each picture, before and after: Keeper 1,403 and 8, Phase Sniper 559 and 35, Vault Drake 230 and 54 (what is left is lens shine and edges).
