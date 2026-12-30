# S-557: captions on the World 8 boss video

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio c2a1040.

The Rift Warden speaks in the World 8 boss win video, and the video player had no captions. Now her three lines show at the bottom of the picture while she says them. With Spanish captions on, the Spanish line shows under the English one. The words come from Mr. Scott. The video file does not change.

| File | What to do |
|---|---|
| `videoCaptions.ts` | new file: copy whole to `src/data/videoCaptions.ts` |
| `IntroVideoPlayer.tsx.edits.txt` | `src/components/IntroVideoPlayer.tsx`, 4 blocks |
| `App.tsx.edits.txt` | `src/App.tsx`, 1 block |

A video with no entry in `videoCaptions.ts` shows no captions, so the intro and the other seven boss videos look the same as before.

Tests: lint and build pass; the edit files give exactly the tested files; `tools/studio-tests/video_captions.py` 20 of 20 at 1366 x 768 and at 1093 x 500. The line times were measured with an offline listener, not by ear.
