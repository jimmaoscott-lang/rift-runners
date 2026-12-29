# Rift Scan tools

**The 64-word scan was cancelled (Mr. Scott, Dec 29). These files are kept for history.**

- `scan_words.py STUDIO_FOLDER`: the 64 words, their tap choices, mic keys and sounds, and every check on them (never used, only taught patterns, one reading, classroom-safe, choices sound different). `--ts` prints the rows for `riftScan.ts`; `--clips` prints the clips still missing. For the never-used check, use a Studio folder from before S-535 (commit e979713).
- Clip lists for AI Studio: `docs/drafts/rift-scan-words-ipa.json` (S-536) and `docs/drafts/rift-scan-choices-ipa.json` (S-537).
- Voice test: `tools/robot-voice-test/rift-scan/`. `gen_send.py` makes and sends the readings, `score.mts` scores them, `replies.jsonl` holds the 916 answers behind the final list. All runs together, with the words that were tried and dropped: 2,698 clips, about $1.50.
- Browser test: `tools/studio-tests/s535.py` with `s535_snap.mts`. Logic test: `studio-code/S-535/s535.test.mts`. Sheet test: `tools/apps-script/report/gs_test.cjs`.
