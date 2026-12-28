# S-514: 24 real words take the place of the World 5 made-up words

Written and tested by Claude (Dec 27, 2026) on a scratch copy of Studio b586a85 with S-512 in. Run it only after S-512 is in and S-513 has recorded all 36 clips.

## Why
Mr. Scott, Dec 27: replace the removed made-up words "with actual words that have academic value."

## The words
One-syllable words students meet in science, social studies and literature, each with its World 5 pattern and a meaning (Spanish and plain English) in the tap-for-meaning table.
- W5-L1: sparse, starve, shard, barge, bark, yarn (ar); ford (or)
- W5-L2: verge, terse (er); girth, quirk, mirth (ir); purge, lurch, blurt, spurt, urn, spurn (ur)
- W5-L3: pore, fore (ore); hoarse (oar)
- W5-L4: blare, pare (are); rear (ear)
- W5-L5 (boss) adds 12 of them to its list.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks. Each FIND appears once. |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block. |

Tested: the edit files give exactly the tested files; lint and build pass. Every word passes the decodability and classroom-safe checks (arc, parch, jeer, herb, worn, sworn and scarce were dropped by those checks or for an odd spelling). Nine computer voices read each word to the live speech checker: 5 to 9 of 9 accepted for every word. Voice answers: `tools/robot-voice-test/2026-12-27-w4-sheet/replies-w5-new.jsonl`.
