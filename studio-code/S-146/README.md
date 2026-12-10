# S-146: Battle orders in the game (W3-L5, and W3-L6 reviews the same bank)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e7e0fa2 plus S-144 and S-145. Nothing was pushed to the Studio. The logic and the order data are prewritten; the card a student sees is AI Studio's.

## What it does
- `battleOrders.ts` (new whole file, goes to `src/data/battleOrders.ts`): the 48 W3-L5 battle orders from `docs/W3-ORDERS-AND-SEAL.md` section 1, each with the word hidden in the check (`key`) and two wrong choices (`others`), and the rules:
  - `battleOrderDue(level, difficulty, nextWave, bonusActive)`: the Lab's gap rule (S-124). World 3: 3 orders a battle, before Waves 3, 5 and 7 on a 7-wave level. Never before Wave 1, never in a Bonus Surge, never past the planned waves. Only levels with a bank: W3-L5 and W3-L6 (the boss level reviews the W3-L5 bank until its own boss orders come with its brief; every W3-L5 order decodes there).
  - `nextBattleOrder(level, snap, run)`: call with every snapshot. Returns an order only in the build or between phase, one gap at a time, once per gap; a gap missed because the next wave started at once shows at the next calm moment, so a battle always gets its 3. `newBattleOrderRun()` starts the memory for a battle.
  - `battleOrderPay(level, speakMode, result)`: World 3 pays 27 for a right first pick with the mic on, 18 in Tap only, 9 for a right second try on Expert, 5 for a miss (the Lab table, LAB-READING-EXTRAS.md section 1). Worlds 4 and up scale by 1.15 a world.
  - `battleOrderAllowsSecondTry(difficulty)`: Expert only, as in the Forge.
  - `battleOrderTokens(order)`: the words (each can be tapped to hear) and the text between them, with the one hidden word marked. `battleOrderChoices(order)`: the three choices shuffled.
- `readingExtras.ts.edits.txt`: 1 edit, the header comment only (the game now uses its gap rule). No Lab number changes.

## Why this check (Claude's call, reading instruction)
DESIGN.md puts sentence meaning in Worlds 3 to 5: read a short sentence and know who does what, where. The student reads the order, then it comes back with one word hidden and three choices. The hidden word is the place (bridge, gate, ledge), the target (troll, imp) or a lock-pattern word (twice, huge, strike, wild). The wrong choices are the same kind of word and sound close where possible (bridge, ridge, ledge; find, mind, scan), so the check rewards reading the whole order closely. Every choice is a word from this bank, so every choice decodes at W3-L5 and has a clip. `tools/word_plan/check_passages.py` on the doc: 0 flags.

## New clips (8, Leda's voice, sounds now in docs/word-ipa.json)
chase tʃeɪs, crush kɹʌʃ, fling flɪŋ, one wʌn, scan skæn, shake ʃeɪk, smash smæʃ, to tu. The other 86 words in the bank already have clips.

## Tests (scratch copy)
- Lint and build pass.
- `battle-orders.test.ts` (`ORDERS_DOC=<path to docs/W3-ORDERS-AND-SEAL.md> tsx tools/battle-orders.test.ts`): 10 of 10. The 48 orders equal the doc word for word and in order; every key is in its order and no wrong choice is; the gaps equal the Lab's `getGapExtra` for every level, difficulty and wave (W3-L5 and W3-L6: Waves 3, 5, 7); pay 27 / 18 / 9 / 5 (World 4 stand-in 31 / 21 / 10 / 6); second try only on Expert; tokens rebuild the text exactly with one hidden word; choices shuffle; no repeats until the bank runs out; the run shows orders only in calm moments, once per gap, 3 a battle, and catches up a missed gap.
- Nothing else in the game changes until AI Studio wires the card (the file is not imported anywhere yet), and the Lab already pays these orders (S-124), so Lab numbers do not move.

## Not tested
- The card itself (AI Studio builds it). Claude tests it after the sync: it shows before Waves 3, 5 and 7, pays the right amount at both sizes, every word and choice plays a clip, Tap only works, Expert gives a second try.
