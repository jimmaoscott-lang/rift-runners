# S-510: the first and last words of a Rift Seal or Rift Scan sentence (Dec 27, 2026, Test 228)

- `s510_patch.py STUDIO_COPY [OUT]`: writes the code; with OUT, the edit files.
- `gen.py`, `gen2.py`: right and wrong readings in natural computer voices (piper, see `../../robot-voice-test/README.md`). Run in a scratch folder with `voice/*.onnx` and an empty `clips/`. They write `sents.json` and `wrong.json`.
- `run.mts MODE START TAP OUT`: one sentence through the game's recorder and the live checker. START is when the voice begins after the mic opens, TAP is when Next is tapped after the last sound (negative is early), in thousandths of a second. MODE `old` reads as the Seal did, `new` as S-510 does. AMP makes the voice softer.
- `two.mts MODE START TAP GAP`: four sentences in one read. `wrong.mts old|new`: wrong and dropped words must still be marked.
- Run them from that scratch folder with ROOT=<Studio copy> and the Studio's `node_modules/.bin/tsx`.
- `s510_scan_play.py WIDTH HEIGHT PORT`: a Scan story in headless Chrome. It is the working Scan test; `s219_221.py` is out of date since S-261.
