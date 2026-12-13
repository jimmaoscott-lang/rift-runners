# Session prompt: World 1 boss victory scene in Flow

Written December 13, 2026. Mr. Scott pastes the prompt below at the start of a session. The session walks him through making the scene in Flow, step by step, and writes the voice lines.

## Prompt (copy this)

Read CLAUDE.md, docs/STATUS.md, docs/CUTSCENE-SPEC.md (character bible: the Runner, the Rift Warden, the Thornking) and docs/CUTSCENE-SCRIPTS.md first. Then walk me through making the World 1 boss victory scene in Flow, one step at a time. I do not code, so give me short numbered steps and wait for me after each one.

The scene is about 20 seconds, two clips of about 10 seconds each, joined.
- Clip 1: the Runner defeats the Thornking. A big explosion of multicolored light bursts out of him as he dissolves into it. Think laser lights and a cool light show. Leda's congratulations play over this clip.
- Clip 2: a quick brief from the Rift Warden about what is coming up in World 2 (Ashgate Outpost, Cinder Imps, the road opening). Leda's voice plays over this clip.

Do these in order:
1. Write the two Flow prompts. Use the same description of the Runner, Thornking and Warden from the character bible in both, so they match across the join. Tell me how to set up Flow so the second clip starts where the first one ends (a start frame or reference image, if Flow offers it). Tell me what to ask Flow for: 16:9, no text or captions in the picture, no dialogue, and sound off or ignored (the game plays Leda's recorded voice).
2. Give me safety rules for the light show: smooth glows and slow bursts, no rapid flashing or strobing (no more than 2 flashes in any second), because some students are sensitive to flashing. Check my clip description against this before I generate.
3. Write Leda's two voice lines (about 25 words for each clip), plus two captions each and Spanish captions, in the style of docs/CUTSCENE-SCRIPTS.md (no em dashes, spell letters with spaces if the voice reads them badly). Show them to me for approval before anything is recorded.
4. Tell me how to check each clip (teen-appropriate, no gore, the Thornking looks like the bible, nothing looks made for little kids), how to join the two clips, and how to compress the result (720p, about 1.5 Mbps, mp4, under about 6 MB). Give me exact free tool steps.
5. Estimate the file size and tell me what to name the file and where it goes.
6. When I say the clip is ready, write the S-prompt for AI Studio: the video file goes in public/assets (say the folder), the boss victory scene plays it with Leda's voice over it, captions and Spanish captions still work, Skip works, and it falls back to the stand-in picture if the video fails to load. Also the S-prompt to record the two new Leda clips. Mark both "Sync now". Add the new beats to tools/cutscenes/scripts_source.py and rebuild.
7. Suggest what I should do differently for the other seven worlds, once this one works.

Keep every step short. Ask me what I see after each Flow step.

## Notes from the director (Claude)

- The boss victory slot is empty now on purpose (W1-L5, W2-L5, W3-L6, W4-L5). The game skips an empty victory scene. This scene fills the slot, so the empty-skip logic will need a small change for the video version.
- The player can already show a video in place of a still (customVideoUrl in CutscenePlayer.tsx). Check how it works before writing the prompt.
- The old W1-L5 victory words are at the bottom of docs/CUTSCENE-SCRIPTS.md and can be reused for ideas.
- Size estimate: about 4 MB per world at 720p, about 32 MB for all eight.
