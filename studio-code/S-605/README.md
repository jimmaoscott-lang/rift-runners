# S-605: tell the student when this computer cannot save

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at 842830c with S-604 in it. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `saveCheck.ts` | New file, goes to `src/lib/saveCheck.ts`. Writes and reads one small test entry when the game loads |
| `SaveWarning.tsx` | New file, goes to `src/components/SaveWarning.tsx`. The warning on the title screen |
| `metrics.ts.edits.txt` | 2 edits. A failed save also brings the warning |
| `App.tsx.edits.txt` | 2 edits. Shows it on top of the other first-visit cards |

**Limit:** a Chromebook that erases everything at sign-out still passes the test, because saving works until then. The technology office has to answer that one.

**Checked:** `apply_edits_check.py` OK; lint and build; `s604_play.py` with storage blocked, storage full from the start, and storage that fills up later.
