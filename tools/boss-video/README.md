# Boss victory videos

Claude makes the finished boss videos from Mr. Scott's clips (AI Studio froze trying to edit video in the browser, Dec 18). Target: 1280 x 720, 24 fps, H.264 + AAC 44.1 kHz stereo, faststart, about 4 MB, no flashes (frame-to-frame brightness change under 51 of 255).

- `debar.py SRC CROPDETECT_Y.txt OUT`: zooms frames that have black bars so they fill the screen. Bar sizes come from `ffmpeg -vf "cropdetect=24:2:0,metadata=print:key=lavfi.cropdetect.y:file=Y.txt"`.
- Clips come from a Drive folder shared "Anyone with the link" (the session needs drive.google.com and drive.usercontent.google.com allowed). List: `https://drive.google.com/embeddedfolderview?id=FOLDER`; download: `https://drive.usercontent.google.com/download?id=FILE&export=download&confirm=t`.
- `join.sh OUT.mov CLIP1 GAIN DISSOLVE CLIP2 GAIN [DISSOLVE CLIP3 GAIN ...]`: joins clips with short dissolves (seconds) and a volume change for each (dB). Then run `finish.sh` on the .mov. Used for W8 (S-556): three clips, 1500 kbits, about 45 seconds to make.
- `finish.sh CLIP OUT [KBITS]`: makes the finished file from one clip in one step (compress, match loudness, fade out). Use 1650, or 2100 when the picture has fine detail such as leaves.
- Game test for any boss video: `tools/studio-tests/boss_video.py` (LEVELS=1-5,7-5). `boss_video_end.py` (same use) lets the video play out with no Skip and checks that the results follow.
- `trim_end.py IN OUT END FADE [KBITS] [ZOOM ANCHOR_Y]`: ends a finished video early with a fade to black; the zoom keeps something at the left edge out of the picture. Commands used are in `studio-code/S-553/README.md`.
- `flash_check.py VIDEO...`: the flash check for finished videos (whole-screen jump, small-area flashes, red). Takes seconds; run one per video at the same time.
- Mr. Scott is keeping the boss videos he has (Dec 29). W1 (S-552), W6 (S-550) and W7 (S-551) are new; W2 to W5 end before the Rift Warden steps in (S-553). Same file names, so no code changes.
- W7 (S-551): one clip, no joins, same settings as W6; notes in `studio-code/S-551/README.md`.
- W6 (S-550): one clip, no joins; settings in the Dec 29 session log entry and `studio-code/S-550/README.md`.
- W5 (S-283): commands in the Dec 18 session log entry; result notes in `studio-code/S-283/README.md`.
