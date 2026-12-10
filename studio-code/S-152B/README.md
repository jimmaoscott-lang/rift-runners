# S-152B: the Frost Witch and the Frostfang Wyrm

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 7f01bb1 plus S-149 and S-152. Nothing was pushed to the Studio. Run S-152 first.

## What it adds
All the numbers live in one place, `FROSTFANG_RULES` in `src/data/level1.ts`. The game engine and the Balance Lab both read them.
- **Frost Witch** (180 health, ground): every 4 seconds she puts a Frost Ward on up to 3 creatures within 3.0 of her, the Wyrm first, then the toughest. The ward lasts 3.5 seconds and adds 0.25 armor (it does not stack with a Shieldbearer's shield). She never wards herself or another Witch. **Any fire hit melts the ward.**
- **The Frostfang Wyrm** (boss, 1,400 health, flying, armor 0.4):
  1. **Frost Breath** (Mr. Scott, Dec 10: keep it). When a tower is within 4.0, every 9 seconds it freezes the closest tower (never a trap) for 2.5 seconds, and swoops to the ground for 3 seconds, where ground towers can hit it.
  2. **Torn wing.** Under three quarters of its health it lands for good and walks the rest of the road.
  3. **Witch call.** Under two thirds and under one third of its health it calls 2 Frost Witches beside it (4 in all).
- **Final Wave only**: a wave group marked `finalOnly: true` is left out unless the wave is the Final Wave. S-154 marks the Wyrm that way. It never comes in a bonus wave.
- Intel cards in English and Spanish (new Spanish lines for the Spanish teacher review).
- Until S-154 puts them in the waves, neither creature appears in a battle.

## Files (30 edits; apply in order, copy exactly)
| File | Edits | What |
|---|---|---|
| `level1.ts.edits.txt` | 5 | creature types, `frostWard`, `finalOnly`, `FROSTFANG_RULES`, the two creatures |
| `CanvasBattleEngine.ts.edits.txt` | 12 | ward, fire melts it, breath, frozen towers, swoop, torn wing, Witch call, `finalOnly`, the boss defeat title, placeholder looks |
| `sim.ts.edits.txt` | 10 | the same rules in the Balance Lab |
| `intel.ts.edits.txt` | 1 | the two intel cards |
| `sprites.ts.edits.txt` | 2 | banked pictures `sprite_frost_witch_1796668130445.jpg` and `sprite_frostfang_wyrm_boss_1796668042902.jpg` |
| `S-152B.patch` | | the same changes as one patch, for reference |
| `s152b-creatures.test.ts` | | Claude's test, not copied into the Studio |

Looks marked `S-152B look: AI Studio may restyle` are placeholders: the ward ring, the "FROZEN" tower shell, "FROST BREATH", "WARD MELTED!", the landed Wyrm. AI Studio may restyle them. The rules beside them stay.

## Tests
- Every FIND found once; applying the edits gives the tested files byte for byte. Lint and build pass.
- `s152b-creatures.test.ts`: 11 of 11 (run with `BASE=` a copy that has S-152): creature numbers equal the planned data except the Wyrm's health (1,400, brief section 3); ward targets, length and armor; fire melts it, other damage does not; breath freezes the closest tower for 2.5 seconds and comes again 9 seconds later; the frozen tower does nothing; the swoop lasts 3 seconds; the Flak ignores a landed Wyrm and the Flamethrower hits it only on the ground; torn wing; Witch call 2 and 2, never more; `finalOnly`.
- Deliberate breaks fail the test: fire not melting the ward, the boss in every wave, the Wyrm never landing.
- Balance Lab on W3-L5, W3-L4, W2-L5 and W1-L4 (Hard and Expert): byte-identical to 7f01bb1, so no built level moves.
- Browser (`tools/studio-tests/s152_keep.py`): 13 of 13 at 1366 x 768 and at 1093 x 614. Level 1 checks (`s121_check.py`, 41 of 41) and the crystal limit (`s148_limit.py`, 26 of 26) still pass at both sizes.

## Not tested
- The looks (placeholders), sound, a Chromebook, a full played battle with the boss (comes with S-154 and the traced road).
