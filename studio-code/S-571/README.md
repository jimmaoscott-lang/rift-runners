# S-571: two tiny fixes

Written and tested by Claude (December 29, 2026) on a scratch copy of the Studio at d1d4f74. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `level1.ts.edits.txt` | Three edits. whum (World 2 Level 2), glooch and praif (World 4 Level 4) become tap only, the same way as baf and thace. The mic refused right readings of them (Tests 218 and 229) |
| `RuneForgePanel.tsx.edits.txt` | One edit. The small line under the Forge says "Voice check: on" in place of "Azure sound scoring" |

Checked: `apply_edits_check.py`, lint, build, and that the game reads all three words as tap only.
