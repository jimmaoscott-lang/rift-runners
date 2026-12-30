# S-587: the second caption comes up when its own words begin

Written and tested by Claude (December 30, 2026) on a scratch copy of the Studio at 34a8f9a with the S-586 clips in. Nothing was pushed to the Studio.

**Why:** a cutscene scene shows two captions, one after the other. The player changed to the second one at the halfway point of the voice clip, wherever the second sentence began. Measured on all 179 scenes with two captions: the change was more than 1 second off in 95 of them, more than 2 seconds off in 40 and more than 3 seconds off in 14 (up to 5.5 seconds early).

| File | What it does |
|---|---|
| `cutsceneCues.ts` | New file, goes to `src/data/cutsceneCues.ts` exactly. A table of 179 scenes: the second at which the second caption's words begin, and the clip's length. One small function, `captionIndexAt`, picks the caption |
| `CutscenePlayer.tsx.edits.txt` | Two edits: one import, and the caption choice inside `onProgress` calls `captionIndexAt` |

How the times were made (`tools/cutscenes/caption_cues.py`): for each clip, find the pauses in the Rift Warden's speech and take the pause where the first caption's words end. 141 scenes were confirmed by two ways of counting. The other 38 (22 older World 1 to 3 scenes whose captions are shorter than the spoken words, and 16 where the two ways disagree) use the pause nearest to where the words should be; they can be up to a sentence off and are still closer than the halfway point.

Safe by design: the table is used only when the clip that is playing has the length the table was measured on (within 0.75 s). Another voice, or a clip recorded again, falls back to the old even split, so nothing can get worse. **Run S-586 first:** four times in the table belong to the trimmed clips.

Checked: `s587.test.mts` 9 of 9; `tools/studio-tests/s587_cues.py` (the real sound in the browser; the clip's own clock is read when the second caption shows); `apply_edits_check.py`; lint; build. Sound not heard by Claude.
