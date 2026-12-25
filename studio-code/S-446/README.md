# S-446: Peen for pen is a miss

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio c9fefcf.

Before n or m, the mic used to take a long e as close enough for short e and short i. Now, when the checker's first guess is a long e at 95 or more, the word is a miss. If a short e or short i is close behind (80 or more), the word passes with a doubt, so the Forge asks its one Sound check. "Pin" for pen still passes. Words with ng and nk do not change. With the Spanish voice fit on, a short i word said with a long e passes as before.

| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 4 blocks |

Tests: lint and build pass; the edit file gives exactly the tested file. 10,923 saved checker answers in three mic modes: every changed answer is a wrong reading, except one right "pin" that now opens a Sound check. Of 180 robot readings with a long e, 133 passed before; now 43 pass, 35 open a Sound check and 102 are misses. The 180 right robot readings do not change.
