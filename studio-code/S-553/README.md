# S-553: four boss victory videos end before the Rift Warden steps in

Made by Claude on Dec 29, 2026 from the videos already in the Studio (2b9f9c3). Mr. Scott's decision: keep these videos, take the Rift Warden off the ends, fade to black. AI Studio does not edit them. No game code changes.

Each file goes to `public/assets/video/` under the same name, byte for byte.

| File | Bytes | Old length | New length | Ends on |
|---|---|---|---|---|
| `w2-boss-victory.mp4` | 2,837,864 | 15.9 s | 11.8 s | the boss gone, his hammer on the bridge, sparks drifting |
| `w3-boss-victory.mp4` | 2,878,739 | 16.0 s | 12.0 s | the rift closed and the sky clearing (before the last light burst and the flying dragon) |
| `w4-boss-victory.mp4` | 3,251,334 | 16.0 s | 13.5 s | the beast sunk, sun on the ruins |
| `w5-boss-victory.mp4` | 4,094,511 | 19.3 s | 17.0 s | the Titan breaking apart over the Runner |

In Worlds 4 and 5 the Warden is at the left edge while the ending is still going, so the picture pushes in slowly toward the Runner and she stays out of it. Everything before that is the same as it was.

Made with `tools/boss-video/trim_end.py IN OUT END FADE KBITS ZOOM ANCHOR`:

- W2: `11.75 1.0`
- W3: `11.958 0.9`
- W4: `13.5 0.8 1800 12.2:0,13.0:0.03,13.15:0.07,13.5:0.17 0.5`
- W5: `17.0 0.8 1800 14.9:0,15.6:0.03,16.0:0.10,16.4:0.17,17.0:0.27 0.6`

Checks: the left side of the closing frames, brightened, shows no Warden and no staff. Biggest brightness change between frames 3.3, 29.4, 21.8 and 16.9 of 255 (limit 51); fast flashing on at most 2.5, 8.9, 9.0 and 9.8 percent of the screen (limit 25). Loudness -16.3, -15.0, -15.9 and -15.6 LUFS. Scratch copy of Studio 2b9f9c3 with the four files: lint and build pass; `tools/studio-tests/boss_video.py` 14 of 14 for Worlds 2 and 3 and 14 of 14 for Worlds 4 and 5, at 1366 x 768 and at 1093 x 614.
