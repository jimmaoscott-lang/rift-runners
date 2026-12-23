# W7-L3 Gilded Crypt test tools

| File | What it is |
|---|---|
| `../w7l3_list.py` | The word list and tap choices (`--ts`, `--table`, `--gloss`, `--mic`, each with a file name) |
| `s395_patch.py` to `s404_patch.py` | Write each prompt's code into a scratch Studio. `mkcopies.sh BASE OUT 395 396 400 401 402 404` builds the chain |
| `s395.test.mts`, `s396.test.mts`, `s400_402.test.mts`, `s404.test.mts` | Unit tests; how to run is at the top of each. After the World batch run s396 with WORLD=1 |
| `w7l3_words_play.py`, `w7l3_play.py` | Headless Chrome, words and world. S404=1 after S-404; CLIPS=1 after S-398 |
| `cliplists.py STUDIO [--write]` | Which clips are missing; writes `docs/drafts/w7l3-*-ipa.json` |
| `s403_looks.py WIDTH HEIGHT PORT PARTS` | S-403 looks: flashing on the real pixels (g glow, r ray, w crowd, s spider), c drawing time (run it alone) |
| `wave7_flash.py WIDTH HEIGHT PORT ray/noray/calm` | Flashing in a real Wave 7 with smart plan A |
| `s405_patch.py STUDIO [OUT]` | Writes S-405 into a scratch Studio (base bd431ac), and its edit file into OUT |
