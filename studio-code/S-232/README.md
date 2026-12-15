# S-232: restart must not show the last attempt's wave banner

Tested on Studio 6f7d4a3 (Dec 15, 2026), scratch copy only.

File: `App.tsx.patch` (reference). It changes `src/App.tsx` only, four small edits:
1. A new ref `engineSnapRef` next to `prevWaveRef`.
2. `engineSnapRef.current = null;` right after `prevWaveRef.current = 0;` in the battle setup effect.
3. The engine's `onSnapshot` callback stores the snapshot in `engineSnapRef.current` before `setSnap`.
4. The wave banner effect returns early when `snap !== engineSnapRef.current`, and `snap` joins its dependency list.

Why: on Play again the screen turns to battle while React still holds the last attempt's snapshot (wave 7, finalWave true). The setup effect resets `prevWaveRef` to 0, then the banner effect runs in the same pass with the old numbers and shows FINAL WAVE, and sets `prevWaveRef` to 7 so the new run's waves 1 to 6 never get a banner.

Tested: lint and build pass; `tools/studio-tests/s232_restart_banner.py` 15 of 15 at 1366 x 768 and 1093 x 614 (before the fix it failed: FINAL WAVE banner for about 3 s after Play again, no WAVE 1 banner); `s227_228_cutscenes.py` 22 of 22 at both sizes.
