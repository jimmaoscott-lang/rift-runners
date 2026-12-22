# S-378: five made-up words and six tap choices swapped in Vault Gate

Tested Dec 22 on a scratch copy of Studio a43feec (S-368 to S-372 in): the 16 edits apply, each FIND once, and only 5 rows of `src/data/endingWords.ts` and 11 rows of `src/data/level1.ts` change. `npm run lint` and `npm run build` pass. The rows equal what `tools/studio-tests/w7l1_list.py` writes. `w7l1/w7l1_words_play.py` 15 of 15 at 1366 x 768 and at 1093 x 614. The result is the same whether this runs before or after S-373 to S-375; with those applied, `s369.test.mts` 4 of 4 and `s373_375.test.mts` 7 of 7. The classroom-safe and sounds-like checks pass on all 11 new keys.

- `edits.txt`: the 16 edits for AI Studio, in order.

What it does (AI Studio's voice failed 5 tries on each old clip in S-370 and S-371):
- Made-up words: jomps to zumps, zunds to clugs, frinted to spoited, thopping to blapping, plending to zocking. Each keeps its ending, its sound and its spelling rule (blapping still doubles). The bases zump, clug, blap, zock and spoit are made-up words from Worlds 2 and 4 with clips that already work.
- stones: stoniz becomes stains (the vowel changes). stopped: stoped becomes stepped (the vowel changes; the clip exists).
- dropped, finished, attacked and stopping: the choice the voice could not say becomes the base word, as in most other rows. helped, jumped, marched, locked, played, turned, named, saved and opened still test the extra beat (jumpid). hoped, hoping, planned and planning still test the vowel (hopped, planed).

Clips: zumps, zamps, clugs, clogs, spoited, spouted, blapping, blopping, zocking, zacking and stains are recorded first by S-377. The clips for frinted, plending, franted, planding, jamps and zund stay in words2, unused.
