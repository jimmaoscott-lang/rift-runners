# S-392: three made-up words and one tap choice swapped in Rune Hall

Tested Dec 23 by Claude on a scratch copy of Studio e39e063 (S-381 to S-385 and S-390 in). AI Studio's voice failed 5 tries on each old clip (S-383, S-384).

- Made-up words: plishly to craimly, jeshless to snoadless, flotchment to ploonment. The bases craim, snoad and ploon are World 4 made-up words whose clips already work.
- zockly: the choice zackly becomes zocking (its clip is already in the game).

| File | What to do |
|---|---|
| `endingWords.ts.edits.txt` | src/data/endingWords.ts, 3 edits |
| `level1.ts.edits.txt` | src/data/level1.ts, 4 edits |

Clips first: S-391 records craimly, croamly, snoadless, snaidless, ploonment and plainment.

Tests: each FIND once; lint and build pass; the result is the same before or after S-386 to S-388; s381 20 of 20, s386_388 6 of 6; s382 and w7l2_words_play.py (both sizes) pass except the clip check, which waits for S-391. Classroom-safe and decodability checks 0 flags.
