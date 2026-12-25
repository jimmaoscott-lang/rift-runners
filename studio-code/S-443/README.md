# S-443: "explainer" for explorer is a miss

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio 4c4a225. It does not depend on S-441 or S-442.

When a word has a vowel with r (the "or" in explorer) and the checker clearly hears a long vowel there instead, with almost nothing for the word's own sound, the word is a plain miss. Before, it could open a Sound check or even pass.

| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 2 blocks |

Tests: lint and build pass; the edit file gives exactly the tested file. 11,489 saved checker answers from earlier tests, in three mic modes: 0 different. "Explainer" for explorer: ten robot voices, 7 misses before and 10 after.
