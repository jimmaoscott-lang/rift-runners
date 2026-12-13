# S-202: The Leviathan Deep battle orders and the World 4 Seal

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 7722e98 plus S-201. Nothing was pushed to the Studio. S-201 must already be built.

## What it adds
- **12 boss orders** (ids w4e01 to w4e12) written for this fight (sea beast, dead crew, eel, net boat, the two roads), plus 36 reused orders from the other World 4 banks (9 per bank). 48 in all. The first order card of a battle is always one of the 12 own cards (`BOSS_OWN_ORDER_COUNT`, `pickBattleOrder`). Text: `docs/W4-L5-ORDERS-AND-SEAL.md`.
- **The World 4 Seal, "The Deep Went Still"** (`RIFT_SEALS['w4-l5']`): short 26 words, normal 61, long 89. Tap path pays 83 crystals (6 word reads x 1.15). The Seal appears before the final wave.
- **Clips (AI Studio records, prompt Part B):** 114 = the 108 in `docs/drafts/w4l5-word-ipa.json` plus dead, leap, loop, there, us, water (order and Seal words). Also in `docs/word-ipa.json` already.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` | 4 |
| `riftSeal.ts.edits.txt` | 2 |
| `S-202.patch` | reference diff |
| `s202.test.mts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s202.test.mts` 113 passed, 0 failed (add `CLIPS=1` after the clips are in). `s201.test.mts` still 104 passed.
- Edits applied to a pristine 7722e98 plus S-201 equal the tested copy.
- Browser (`tools/studio-tests/s202_seal.py`) at 1366 x 768 and 1093 x 614: 30 of 30. Offer card, Seal screen fits, tap check, 83 crystals once, no clock text, Continue; first order card is an own boss card in 3 of 3 battles.

## Notes
- The Long Seal (89 words) scrolls about 181 px inside its passage panel at 1093 x 614; Normal fits. Accepted: the teacher picks the length.
- Order words without a clip use the computer voice until Part B is done.

## Not tested
- Real clips, audio and mic.
