# S-606: keyboard focus in every window, and slider names

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at 842830c with S-604 and S-605 in it. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `dialogFocus.ts` | New file, goes to `src/lib/dialogFocus.ts`. Focus moves into a window when it opens, Tab stays inside, and closing it puts focus back |
| `App.tsx.edits.txt` | 4 edits. Starts it; Escape closes Settings on the title screen; the Loadout becomes a named window |
| `SettingsModal.tsx.edits.txt` | 1 edit. The three sliders have names a screen reader can say |

**Checked:** `apply_edits_check.py` OK; lint and build; `s604_play.py` (45 Tabs and 45 Shift+Tabs stay in Settings, 30 in the Loadout); in a battle the watcher ran about once in 12 seconds. **Not tested:** a real screen reader.
