# Trial: one check with look-alikes in the same question (Dec 24, 2026, Test 190). Result: no-go

The idea: send a recording once and ask the checker which word it was: the word on screen or one of its look-alikes (export, expert, expart). It costs the same as today. The numbers were set with Mr. Scott on Dec 24: it goes forward only if it refuses no more right readings than today and catches at least half of the wrong readings that still pass.

**Result, 5 robot voices, 177 Shifting Sands readings each (245 right, 625 wrong; the 15 "either way is fine" clips are left out)**

| | Right readings refused | Of the 80 wrong readings that pass today, caught |
|---|---|---|
| Today's rules (with S-431) | 9 | 0 |
| One check, as it is | 25 | 21 |
| Needed for a go | 9 or fewer | 40 or more |

**Why the Dec 24 chat looked better (100 of 120):** its lists held the exact mistakes the robot was about to make, and most of those mistakes are already refused by today's rules. A game cannot know the mistake ahead of time. With the exact list on the same clips, the check picks another word for 97 of 115 wrong readings, but only 11 of the 26 that pass today. The word's tap choices do not help here: on this level they are other whole words (extract, report).

**Re-tuning (tune.py, each voice judged with settings chosen on the other four).** A softer version, where a doubt is a Sound check, reaches 8 refused and 40 caught, but it asks a Sound check on 58 of 245 right readings (today 12). The same strictness on today's plain check catches 36 with 49 Sound checks. The extra question adds almost nothing.

**Left over for later:** today's check with a stricter doubt rule (`tune.py`, "today, stricter") catches 19 of 80 for 10 more Sound checks in 245 right readings. No change to the checker call. Not tested on Mr. Scott's voice.

| File | What it is |
|---|---|
| `lookalikes.py` | Makes a word's look-alikes by rule: vowel swaps, a flipped r, a last sound, a dropped sound, the tap choices |
| `gen.py` | The clips, five voices |
| `ask.py OUT MODES VOICES` | Sends them. `check` is today's question, `full` the whole list, `short` vowel swaps and flipped r only (voices 12 and 87) |
| `oracle.py` | The exact mistakes as the list, on the vowel with r set |
| `score.mts` | Today's rules on every answer: `STUDIO=<clone> tsx score.mts replies-one-check.jsonl replies-exact-list.jsonl` writes `scored.json` |
| `tally.py`, `tune.py` | The counts and the re-tuning, from `scored.json` |
| `replies-*.jsonl` | The checker's 2,324 answers. Replays are free |

Limits: robot voices only, one level, Studio ae3b413. Clips were made fresh, so the counts differ a little from Test 189.
