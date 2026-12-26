# S-473: Start fresh on this device (Builder Mode)

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90 with S-471. It touches only the Settings screen, so it can also go on earlier.

## What it adds
- A "Start fresh on this device" box in Builder Mode. After a confirm step it erases every save key of the game in this browser and loads the game again. Anything another page saved is kept.
- The confirm step says how many report records have not reached the Sheet, because they would be lost.
- Teacher Mode and student screens never show it.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `startFresh.ts` | new file: copy it whole to src/lib/startFresh.ts |
| `StartFreshPanel.tsx` | new file: copy it whole to src/components/StartFreshPanel.tsx |
| `SettingsModal.tsx.edits.txt` | src/components/SettingsModal.tsx, 2 blocks |

Do not copy `S-473.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- Headless Chrome, `tools/studio-tests/w8l2/s473_play.py`: 11 of 11 at 1366 x 768 and 1093 x 614. After the erase, the saved data and the title screen are the same as in a brand new browser.
