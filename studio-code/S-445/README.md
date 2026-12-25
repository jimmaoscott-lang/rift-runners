# S-445: Haind for hand is a miss

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio a5b1dcb, after S-444. Run S-444 first.

Before n or m, when the checker's first guess for a short a is a long a at 95 or more, the word is a miss, even when short a is close behind. Words with ng and nk are left alone: right readers often say hang and bank with a sound near long a.

| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 2 blocks |

Tests: lint passes; the edit file gives exactly the tested file. 10,934 saved checker answers in three mic modes: only wrong readings changed. Mr. Scott's two "haind" readings that passed are misses now, and the robot readings that pass fell from 9 to 4 of 130.
