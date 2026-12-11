# S-172: difficulty goes down only in a battle; the win counts for the lowest difficulty used; Expert locked per level

Written and tested by Claude (December 11, 2026) on a scratch copy of the Studio at eff4008. Nothing was pushed to the Studio.
Decisions: Mr. Scott, Dec 11 (Test 84 problem 1).

## What it does (logic only; the looks come in S-173)
- **New file `src/lib/difficultyRules.ts`** (copy as is): `isExpertOpen`, `isDifficultyOpen`, `difficultyForLevel`, `lowerDifficulty`, `battleDifficultyChange`, `stepDownDifficulty`, `DIFFICULTY_TEXT`, `loweredToast`.
- **Expert lock:** Expert is open on a level after a Hard win there, or an Expert win already saved (older saves), or in Teacher Mode. A battle picked on Expert where it is locked starts on Hard, saves Hard as the setting, and shows "Expert opens after you win this level on Hard. This battle is on Hard." Placement levels are left alone.
- **In a battle:** `battleDiffRef` holds the battle's difficulty. Every change (the battle button, the title handler, Settings) can lower it, never raise it. Settings asking for a higher one shows "In a battle, difficulty can only go down."
- **Battle button:** steps down one (Expert, Hard, Normal, Easy). At Easy it shows "Easy is the lowest difficulty." The toast after a step: "Difficulty: Normal. Balanced for steady runs. In a battle, difficulty can only go down."
- **Saving a win:** saved under the battle's difficulty (the lowest used), never the setting at the end.
- Before a battle the difficulty changes freely, as before.

## Files
| File | What |
|---|---|
| `difficultyRules.ts` | new file, copy to `src/lib/difficultyRules.ts` exactly |
| `App.tsx.edits.txt` | 11 FIND and REPLACE edits for `src/App.tsx` |
| `S-172.patch` | reference diff |
| `test_difficultyRules.mts` | Claude's unit checks (not copied) |

## Tests
- Lint and build pass. `test_difficultyRules.mts` 8 of 8.
- Browser (`tools/studio-tests/s172_difficulty.py`, 14 of 14 at 1366 x 768 and 1093 x 614): Expert picked on a fresh device starts on Hard with the toast; the battle button goes Hard, Normal, Easy and stays at Easy; Settings cannot raise it in a battle; the win counts for Easy only; after a Hard win Expert opens; Expert lowered to Hard counts for Hard; an untouched Expert battle counts for Expert; a Normal battle is unchanged; no page errors.
