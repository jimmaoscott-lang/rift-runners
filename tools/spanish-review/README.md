# The Spanish pages

Builds three pages from the Studio game: `spanish-short-list.html` (what the Spanish teacher reads), `spanish-review.html` (every line) and `spanish-audio-test.html` (hear it). Rebuild after a sync that adds or changes Spanish. STUDIO is a read-only clone with `npm install` done; use full paths.

1. `STUDIO/node_modules/.bin/tsx tools/spanish-review/dump.mts STUDIO /tmp/rows.json` lists every Spanish line. It warns when a line in `screen-lines.json` (text typed inside a component, listed by hand) is no longer in the code.
2. `check_complete.mjs`: copy it to a scratch folder with `npm i @babel/parser`, then `node check_complete.mjs STUDIO/src /tmp/rows.json`. It reads the source itself and must say "0 missing". Add a missing line to `dump.mts` or `screen-lines.json`.
3. When a tip changes: `tip-steps.mts STUDIO`, then `python3 -I tools/spanish-review/cut_clips.py STUDIO`.
4. `python3 -I tools/spanish-review/build_page.py /tmp/rows.json BUILD_ID` writes the three pages. It stops if a fix matches no line.

| File | What it holds |
|---|---|
| `fixes-s597.json` | The 72 corrections of S-597, old and new, with the reason |
| `doubtful.json` | Part 1 of the short list: the question, the English, another choice |
| `tips-in-english.json` | Every sound tip put back into English. Change it when a tip changes |
| `short-list-picks.json` | The 50 random picks (seed 20261231). Delete it only to draw a new sample |
| `short-list-new.json` | Part 5 of the short list: lines written after the December 31 check. Empty it when the teacher has read them |
| `build.py` | The old December 6 spreadsheet builder |

Page test: `tools/studio-tests/spanish_pages.py BASE_URL`.
