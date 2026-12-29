## S-550: The World 6 boss victory video

Status: ready
Prewritten code: yes (studio-code/S-550: the finished video and one line)
Goes with: Mr. Scott's Overlord clip (Dec 29). Run by itself in a NEW AI Studio chat. Sync now.

Before you paste:
1. Save the finished video, w6-boss-victory.mp4, to your computer (3.3 MB).
2. In AI Studio, start a new chat with the + button.
3. Attach the file to your message, then paste the prompt below with it.

PASTE INTO AI STUDIO:

```
Task S-550: add the World 6 boss victory video. Do only this task.

I attached w6-boss-victory.mp4. It is finished. Do not edit, trim, re-encode, compress or stitch it. Do not open it to work on it. Save it exactly as it is at public/assets/video/w6-boss-victory.mp4. It must be 3,334,983 bytes. If you cannot save it unchanged, stop and tell Mr. Scott.

Add one line to src/App.tsx, in BOSS_VICTORY_VIDEOS, right after the 'w5-l5' line, copied exactly:
    'w6-l5': '/assets/video/w6-boss-victory.mp4',
Leave alone: every other file, every other video, every picture and sound. Change no number.

Must keep working: every level, the other five boss videos and their Skip button, speech checking, voice fits, Spanish supports and save data.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-550: World 6 boss victory video added (studio-code/S-550)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Win Overlord Spire (any difficulty): the video plays after the Level Report, with sound, and Skip works.
3. Sync now.

CLAUDE TESTS AFTER:
The Studio file equals studio-code/S-550/w6-boss-victory.mp4 byte for byte; App.tsx has the one line; tools/studio-tests/s550_w6_video.py 14 of 14 at both sizes.
