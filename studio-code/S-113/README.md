# S-113: keep the Lab awake during long runs; save warning (prewritten and tested code)

Made and tested against **Studio commit 82d82d1 plus the S-112 files** in `studio-code/S-112/`. Apply S-112 first. The complete files here replace the Studio's files after S-112 is in. Lab only: nothing in the game changes.

If your Studio files have changed in a way `S-113.patch` does not expect, make the same changes by hand, following the patch, and tell Mr. Scott.

## What it does, in plain words

1. While a Lab run is going, the page tells Chrome "do not freeze this tab" (a Web Lock) and "do not dim the screen" (a screen wake lock). When the run ends, stops or fails, both are let go. If the tab was hidden and comes back, the screen lock is asked for again. If the browser does not have these features or says no, nothing happens and nothing is shown.
2. The elapsed time on the Power Plan screen and on the Balance Lab screen updates once a second instead of five times a second.
3. If the browser refuses to save the Power Plan results (storage full), a red message shows above the results until the next save works.

No Lab number can change.

## Files

| File here | Goes to (in the Studio) | What it is |
|---|---|---|
| `keepAwake.ts` | `src/balance/keepAwake.ts` | NEW file, whole file. `startKeepAwake()` returns `{ release() }`. |
| `PowerPlanPanel.tsx` | `src/components/PowerPlanPanel.tsx` | Complete file: the S-112 version plus S-113 (made from 82d82d1 + S-112). |
| `BalanceLabScreen.tsx` | `src/components/BalanceLabScreen.tsx` | Complete patched file (from 82d82d1). Two small changes: the 1000 ms timer and keep awake while `running`. |
| `S-113.patch` | (reference only) | Unified diff on top of S-112 (apply `S-112/S-112.patch` first). `git apply` works on a clean 82d82d1 after the S-112 patch. |

## Details

- `keepAwake.ts`: the Web Lock is named `rift-lab-run` and is taken in **shared** mode, so two Lab tabs never wait for each other (an exclusive lock would make the second tab queue). The lock is held by a promise that `release()` resolves. The wake lock is requested at the start, again on every `visibilitychange` to visible when the last one is gone or released, and released by `release()`. Every call is wrapped so a missing or refused feature is ignored.
- `PowerPlanPanel.tsx`: a `useEffect` on `running` starts keep awake and releases it when `running` goes false or the panel closes. That covers single runs and Run all Worlds 5 to 8. `saveRunsToStorage` now returns true or false. A new `commitRuns` keeps the list in a ref, shows it, saves it, and sets the red message when the save fails; the next good save clears it (Clear saved clears it too). The message sits in a `role="alert"` bar right under the progress strip, so it shows without scrolling. `MAX_SAVED_RUNS` stays 250 and the batch state save is unchanged.
- `BalanceLabScreen.tsx`: the same `useEffect` on its `running` (covers Balance Lab runs and Test plan runs). Size Check is not covered because it is not part of this prompt.

The message text is the prompt's text with one word changed: the prompt said "then Clear old results", but the button on the screen is named "Clear saved". The shipped text is:
`Results could not be saved on this computer (storage is full). Click Copy results now so nothing is lost, then Clear saved.`

## What was tested (headless Chrome, real workers)

Script: `tools/lab-speed/browser/s112_s113_panel_test.py` (tests `tick`, `hooks`, `savefail`, `lab`, `single`, `alarm`). Hooks wrap `navigator.locks.request`, `navigator.wakeLock.request` and `Storage.prototype.setItem`.

- Elapsed time: over 6 seconds the on-screen time changed 7 times (0.0, 1.0, 2.0 ... 7.0). Before S-113 it changed 32 times (every 0.2 s).
- Web Lock: during a run exactly one request, name `rift-lab-run`, mode shared; after Stop it was released (1 of 1).
- Wake lock: 1 request when the run started. After a simulated "browser released it and the tab came back" a second request was made (2 total). After Stop both were released and a later `visibilitychange` made no new request.
- Save failure: with `setItem` made to throw for the Power Plan key, the run finished and showed on screen, the red message appeared with the exact text above, and it went away after the next good save (stored list then held all 3 runs). The message is in the saved page as an alert bar with red text on a dark red background.
- Same numbers: with S-113 built, W8-L1 Hard Tune (`cc7cef7fe009f12e`), W4-L1 Expert Tune (`cba226883c51b08b`) and the W8-L1 Hard 8-seed alarm (`7ae08d5d8a98c4ce`) give the same whole-result hashes as the unpatched code, and the same Copy results text.
- The regular Balance Lab (W1-L1, Run) still runs to the end (123 s against 121 s before, same machine), its Copy results text is identical to the unpatched build's, and it took the Web Lock and wake lock while running and released both at the end.
- The golden plans check (`tools/studio-tests/golden_plans.ts check golden_82d82d1.json`) on the patched code: 0 plans moved.
- `npm run lint` and the build pass. The diff against 82d82d1 touches only `labTypes.ts`, `labWorker.ts`, `powerPlanPool.ts`, `keepAwake.ts`, `PowerPlanPanel.tsx` and `BalanceLabScreen.tsx`.

Not testable here: that a real laptop screen stays lit, and that Chrome keeps a hidden tab alive. Mr. Scott checks that during a real long run.
