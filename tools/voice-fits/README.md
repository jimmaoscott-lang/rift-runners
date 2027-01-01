# Voice fit tools

- `never.py STUDIO_WORDS.json VOICEFITS.ts [--write]`: finds the game words that one close sound would turn into a rude word, and writes the NEVER list in `voiceFits.ts`. Run it when words are added. Rude words are kept as fingerprints, never spelled out. Needs the `cmudict` package.
- The test `tools/studio-tests/s602/s602.test.mts` needs three files. `words.json`: `tools/studio-tests/dump_words.ts`. `pron.json` (game word: its sounds) and `rude.json` (the sounds of each rude word): run `never.py`'s code and save its `ipa(D[w][0])` for each word, and the keys of `bad`. Keep `rude.json` out of this repo.
