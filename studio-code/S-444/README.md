# S-444: Matchees for matches opens a Sound check

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio a5b1dcb.

The -es ending has a weak vowel (short i or "uh"). When the checker's first guess for it is a long e at 95 or more, the word still passes, with a doubt, so the Forge asks its one Sound check. The Spanish voice fit turns this off.

| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 2 blocks |

Tests: lint passes; the edit file gives exactly the tested file. 10,934 saved checker answers in three mic modes: only wrong readings changed. Of 80 robot readings with a long e, 60 now open the check (0 before). All 9 of Mr. Scott's "matchees" readings from Dec 25 do too.
