# S-601: the game asks the speech checker again

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at e997567. Nothing was pushed to the Studio.

| File | Edits | What it does |
|---|---|---|
| `speech.ts.edits.txt` | 1 | `wakeAzure`: asks again after 3, 8, 20 and then every 45 seconds until the checker answers |
| `App.tsx.edits.txt` | 2 | Both places that asked once now use it |

**Why** ([Test 282](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1): one slow answer when the game loads took SAY IT away until a reload.

**Checked:** `apply_edits_check.py` OK; lint and build; `s602_play.py 1366 768 PORT slow` 3 of 3: with two late answers SAY IT comes by itself, and the questions stop after the answer.
