# Robot voice test for Gilded Crypt (run Dec 24, Test 179)

Saved answers: `replies-w7l3.jsonl`; verdicts with S-404: `scored-w7l3.json`.

Why: S-404 is the mic rule for words with a prefix. It was written from how the checker answered older words. Before it goes into the Studio, five robot voices read 16 Gilded Crypt words right and wrong, so the rule is judged on real answers.

**Can run now** (Dec 24: Azure Speech is on the Standard plan, no monthly limit). The run is under 10 minutes of audio, so it needs no extra yes.

## Steps (Claude)

1. Work in a folder outside both repos. Get the voice and tools as in [the plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/README.md).
2. `python3 gen.py --list` shows the plan. `python3 gen.py` makes the clips and `manifest.json`.
3. Run `../2026-12-23/run.py`. It writes `results.jsonl` and can be stopped and started.
4. Build a scratch Studio with S-404 (`tools/studio-tests/w7l3/s404_patch.py` on the newest Studio). From its root: `RES=results.jsonl OUT=scored.json tsx .../2026-12-23/score.mts`. Score the same answers on the Studio without S-404 too.
5. Save the answers here as `replies-w7l3.jsonl`, so later rule changes replay for free.

## What must hold

- ok 1 (right): the game credits it in at least 4 of 5 voices.
- ok 0 (planned wrong): fewer than 2 of 5 voices are credited. The base alone (lock for unlock) should open the Sound check. Another prefix (dislike read as mislike) should be a miss.
- ok 2: look only. The browser's own short u and short o are close, and a dropped last t may pass.
- Older words: replay the saved answers in `../2026-12-23/` and the four mic fixtures. Nothing may change.
- If it holds, set S-404's Status to "ready" in [the prompts file](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). If not, change the rule, test it again, then set it.
