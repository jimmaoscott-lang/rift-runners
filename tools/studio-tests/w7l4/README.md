# W7-L4 Shifting Sands test tools

| File | What it is |
|---|---|
| `../w7l4_list.py` | The word list and tap choices; `--mic FILE` writes the sounds for the mic tests |
| `s415_patch.py` to `s422_patch.py`, `partscore.ts.txt` | Write each prompt's code into a scratch Studio. `mkcopies.sh BASE OUT 415 416 420 421 422` builds the chain. Base: Studio 1e670fa |
| `s415.test.mts`, `s416.test.mts`, `s420_422.test.mts` | Unit tests; how to run is at the top of each. After the World batch run s416 with WORLD=1. For s420_422, BASE is a Studio with S-416 |
| `built_vs_draft.mts` | The built level against the Lab draft in `tools/power-plan/step9w7l4`; must show 0 different |
| `w7l4_words_play.py`, `w7l4_play.py` | Headless Chrome, words and world. CLIPS=1 after S-418; SPANISH=1 for the mic part with the Spanish voice fit |
| `cliplists.py`, `cardwords.mts`, `card_ipa.json` | Which clips are missing; writes `docs/drafts/w7l4-*-ipa.json` |
| `../mic_same.mts OLD NEW FILES` | Saved checker answers on two Studios; must show 0 different |
| `s430_patch.py STUDIO [EDITS_OUT]`, `s430_e2e.py` | S-430 (Dec 24, Test 187): a miss before the ending lights the missed tile. Base 45606ff. Unit test: `studio-code/S-430/s430.test.mts`. Browser: fake mic and saved replies, 84 checks at three sizes |
