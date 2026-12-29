# Boss victory videos

Claude makes the finished boss videos from Mr. Scott's clips (AI Studio froze trying to edit video in the browser, Dec 18). Target: 1280 x 720, 24 fps, H.264 + AAC 44.1 kHz stereo, faststart, about 4 MB, no flashes (frame-to-frame brightness change under 51 of 255).

- `debar.py SRC CROPDETECT_Y.txt OUT`: zooms frames that have black bars so they fill the screen. Bar sizes come from `ffmpeg -vf "cropdetect=24:2:0,metadata=print:key=lavfi.cropdetect.y:file=Y.txt"`.
- Clips come from a Drive folder shared "Anyone with the link" (the session needs drive.google.com and drive.usercontent.google.com allowed). List: `https://drive.google.com/embeddedfolderview?id=FOLDER`; download: `https://drive.usercontent.google.com/download?id=FILE&export=download&confirm=t`.
- W6 (S-550): one clip, no joins; settings in the Dec 29 session log entry and `studio-code/S-550/README.md`.
- W5 (S-283): commands in the Dec 18 session log entry; result notes in `studio-code/S-283/README.md`.
