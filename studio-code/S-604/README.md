# S-604: a message when the game breaks

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at 842830c. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `CrashScreen.tsx` | New file, goes to `src/components/CrashScreen.tsx` |
| `main.tsx.edits.txt` | 2 edits. The whole game sits inside it |

**Why:** when a screen broke, the student got a blank page and no way out. Now the page says the game stopped, gives one button to open it again, and turns off the sound and the mic. A second break within 3 minutes sends the student to the teacher. Spanish shows when Spanish captions are on.

**Limit:** it catches a break while a screen is being drawn. A fault inside the battle clock or a button press does not blank the page, and it does not show this screen.

**Checked:** `apply_edits_check.py` OK; lint and build; `tools/studio-tests/s604/s604_play.py` breaks the game on purpose in both languages.
