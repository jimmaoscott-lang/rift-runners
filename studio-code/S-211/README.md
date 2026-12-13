# S-211: The end screen counts the Sentinel Lens's kills

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 46316dc. Nothing was pushed to the Studio.

## What it changes
`src/game/CanvasBattleEngine.ts`: the Lens shoots the Archer's arrow, and the arrow's kills were booked to "Archer Tower", so the Level Report showed Lens 0 and Archer kills on maps with no Archer. The arrow now books its kill to the tower that fired it (`'lens'` for a Sentinel Lens, `'archer'` otherwise). The Level Report already lists every weapon in `killsByWeapon` by its name, so "Sentinel Lens" shows its own count with no screen change. All-time weapon totals in the save start counting Lens kills from now on; old totals are not moved.

## Files
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 1 edit: the arrow hit in the projectile update |
| `S-211.patch` | reference diff |

## Tests (scratch copy)
- Lint and build pass. The Lens's arrow carries `sourceDef` (set where the Lens fires), so the type check is safe. Browser check of the end screen: Claude, after the sync.
