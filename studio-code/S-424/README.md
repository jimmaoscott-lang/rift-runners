# S-424: eleven picked sounds, added as ready-made audio

Made by Claude (December 24, 2026) from Studio b196000. Nothing was pushed to the Studio. The same way as S-180: no recording, no encoding, only a byte append and manifest values.

## Mr. Scott's picks (blend sound pick page, Dec 24)

| Key | Pick | How it was made | Sound | New words2 value |
|---|---|---|---|---|
| snd:sl | sl1 | s from slide, then a held l | 0.40 s | [1413.377, 0.535] |
| snd:sm | sm1 | s from small, then a held m | 0.36 s | [1414.145, 0.5] |
| snd:sn | sn2 | cut from snack | 0.31 s | [1414.865, 0.445] |
| snd:fl | fl2 | f from fly, then a held l | 0.41 s | [1415.537, 0.545] |
| snd:sk | sk1 | a held s, then k | 0.44 s | [1416.305, 0.575] |
| snd:dr | dr2 | d from drip, then a held r | 0.30 s | [1417.097, 0.435] |
| snd:tr | tr2 | t from trip, then a held r | 0.33 s | [1417.745, 0.465] |
| syl:zhun | zh1 | the end of explosion | 0.46 s | [1418.441, 0.6] |
| syl:frac | fr1 | fra from fracture, then k | 0.51 s | [1419.257, 0.64] |
| syl:ni | ni3 | cut from the start of nit | 0.29 s | [1420.121, 0.43] |
| flimption | fm2 | flimp from flimpture, tion from vumption | 1.11 s | [1420.769, 1.25] |

`snd:sc` is the same sound as `snd:sk` and gets the same value. Every sound is cut and joined from Leda clips already in the game (`tools/blend-pick/make.py`), so it is the audio he heard on the pick page.

## What changes in the Studio

- `public/assets/audio/words2/sprite.mp3`: the eleven frame files are appended in order, 01 to 11. 11,306,733 bytes becomes 11,377,581 bytes. No older byte changes.
- `public/assets/audio/words2/manifest.json`: 12 "en" values are set (10 new keys; `syl:zhun` and `syl:frac` get new values). 1054 clips become 1064.
- `public/assets/audio/words/manifest.json`: 8 "en" entries are removed (snd:sl, snd:sm, snd:sn, snd:fl, snd:sk, snd:sc, snd:dr, snd:tr), so each sound lives only in words2. 3919 clips become 3911. `words/sprite.mp3` is closed and is not touched.

## Files

- `s424-apply.mjs`: does all of it. From the Studio root: `node s424-apply.mjs FOLDER`, where FOLDER holds `s424-data.json` and the frame files. It checks every size and SHA-256 first and changes nothing if one is wrong. A second run says the sounds are already in and changes nothing. Do not keep it in the Studio.
- `s424-data.json`: sizes, SHA-256 values and the manifest values the script reads.
- `01-sl1.frames.mp3` to `11-fm2.frames.mp3`: bare MP3 frames (no ID3 tag, no Xing header), 24 kHz mono 64 kbps like the sprite. Each `.b64.txt` is the same bytes as base64 text, in case only text can be read; the script uses it when the binary file is missing or damaged.

| File | Bytes | SHA-256 |
|---|---|---|
| `01-sl1.frames.mp3` | 6,144 | `d58d749ce9281c0116a834508727c65363cbe241fed7319cbf1bb2cd8829e9f1` |
| `02-sm1.frames.mp3` | 5,760 | `c6243dd6f11faac92f99ed8a05d00dba7e7040a78b4551014370a788c1a5c547` |
| `03-sn2.frames.mp3` | 5,376 | `29f84d214d47cde4d5a60d530906505e64826040fe29c09e47a12c229ff821c7` |
| `04-fl2.frames.mp3` | 6,144 | `3c0e920891a0676995cee91adf6498a797fe5fe2abc3babb0fc9e756d6b6538a` |
| `05-sk1.frames.mp3` | 6,336 | `2977fc74c832993e9acee7681d0219b194450c6b5654df318fcd1d61bbb4ed40` |
| `06-dr2.frames.mp3` | 5,184 | `195f300c8686ab8265c913fd0f6679e7e393ee2ad0f31a4f68a05b8265e16875` |
| `07-tr2.frames.mp3` | 5,568 | `6e92205a8faf84f4aa1c55974213a26b39b2e3d8c539a368265e71080bc746ce` |
| `08-zh1.frames.mp3` | 6,528 | `b9ecf36fef9459e87f68f3250843df58e1de123061268ea433d2669967192dc0` |
| `09-fr1.frames.mp3` | 6,912 | `0c6ca7662ebadc35fef71ec48679eb1fa98eebcaabacc7ea1c5eff1bccf74184` |
| `10-ni3.frames.mp3` | 5,184 | `8d813c323c060e0f0204ed16de27babeef661b5db2735afc39241f1ada827f7d` |
| `11-fm2.frames.mp3` | 11,712 | `7d3e372e65669baa9c57106b2b538c2c94b96fe3a4a036dddc6c2c476011b00b` |

Sprite before: 11,306,733 bytes, SHA-256 `5296170ebb9995576731d3ceb9a274badddffe34d7dbe5c0bd91096495ca875a`.
Sprite after: 11,377,581 bytes, SHA-256 `f81b7bccfd663522d48b5c8b8eef423eeff4437a175c55828591a6571387a494`.

By hand, if the script cannot run: append the eleven files' bytes to words2/sprite.mp3 in order, check the size and SHA-256 above, set the 12 values from "set" in `s424-data.json`, and remove the 8 keys in "removeFromWords" from words/manifest.json.

## Tests (scratch copy of b196000)

- After the append the older audio decodes the same, sample for sample (ffmpeg). Each new sound was found in the new file by matching its own samples (match 0.99 or better).
- `tools/rule-card-check/clip_check.py`: every new sound is 0.30 to 0.50 s (flimption 1.04 s), with quiet before and after and no cut end. `snd:dr` starts at once, as a d does.
- `npm run check:audio`: 201 problem clips before, 199 after (flimption and syl:ni are no longer missing). None of the twelve keys is flagged.
- Browser, the real build with the three changed files: `w7l4_words_play.py` with CLIPS=1, 34 of 34 (it was 33 of 34: flimption had no clip).
- The script: a second run changes nothing; a wrong starting file changes nothing.
- Not tested: audio by ear. Claude cannot hear. Mr. Scott picked each one by ear on the pick page.

Made with `tools/blend-pick/append.py`.
