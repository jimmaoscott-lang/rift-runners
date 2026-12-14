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

## Progress (December 14, 2026 session)

### Flow setup (done)

- Flow has a new design: a library on the left, a chat helper on the right, and a timeline for each video.
- Three saved characters in the Rift Runner project: **Runner** (from behind, hood up, cyan wristband on the left arm), **Rift Warden** (from Mr. Scott's saved Warden pictures), **Thornking**.
- The Thornking is built from the game sprite (`src/assets/images/sprite_thornking_boss_1795470435149.jpg` in the Studio) and repainted in the painted style. Decision: the video follows the sprite (bark body, vines, branch crown with violet crystals, violet eyes, thorny club), not the character bible's shadow with red eyes.
- Video defaults: Omni 1.2 Flash, 16:9, 2 outputs. Veo 3.1 Lite is the only other choice (lower quality).
- Project memory rule "Cutscene rules", saved in Flow:

```
Rift Runner cutscene rules: Dark atmospheric fantasy, semi-realistic painted cinematic style, never cartoon, for a teen audience. Always 16:9. No text, captions, logos or letters in the picture. Characters never speak and their mouths stay closed. The Runner is only ever seen from behind or in silhouette, face never visible. Light effects swell and fade smoothly over at least one second: no flashing, flickering, strobing, sudden white flashes or flashing red. No gore or blood.
```

### Flashing rules

No more than 2 flashes in any one second. Light swells and fades over about 2 seconds, never pops. No flicker, strobe, full-screen white flash or flashing red. Beams sweep slowly. Avoid the words "explosion", "burst" and "laser" in prompts. Claude measures the finished file frame by frame before it ships.

### Scene plan (changed)

Omni 1.2 Flash makes 4-second clips, and asking for a longer one does not change that. The scene is four 4-second clips joined on the Flow timeline with the + button (each continues from the last frame), about 16 seconds in total.

| Clip | Picture | Voice |
|---|---|---|
| A (made) | Runner raises the wristband; the Thornking cracks with light and the light swells | Leda line 1 (congratulations) |
| B | Beams sweep, the Thornking is gone, sparks fade into moonlight | Leda line 1 |
| C | The Warden walks up beside the Runner in the calm clearing | Leda line 2 (World 2 brief) |
| D | The Warden points her staff toward a far orange glow over black cliffs and a road opening | Leda line 2 |

Each voice line gets about 8 seconds, so 20 to 25 words.

### Flow prompts

Clip A (characters Runner and Thornking attached):

```
Dark atmospheric fantasy, semi-realistic painted cinematic style, deep teal and violet palette, not cartoon. Night, a misty clearing of giant roots at the heart of an ancient pine forest. The Thornking stands in the clearing. In the foreground the Runner is seen only from behind, hood up, wristband glowing cyan, arm raised toward the Thornking. Camera: one slow push-in from behind the Runner. Action: glowing cracks of multicolored light spread across the Thornking's bark body, and over about two seconds the light swells out of him as he dissolves into it. Soft beams of cyan, violet, gold and green sweep slowly through the mist, then gently fade into floating sparks and calm moonlight. Smooth, steady glow only: no flashing, no flickering, no strobing, no sudden white flash. No text, no captions, no dialogue. 16:9 landscape.
```

Clip B (the + after clip A):

```
Continue from the last frame. The Thornking is gone; where he stood, soft beams of cyan, violet, gold and green sweep slowly through the misty clearing, then gently fade into floating sparks drifting upward and calm blue moonlight. The Runner stays in the foreground, seen from behind, hood up, lowering the glowing wristband. Camera: very slow push-in. Smooth, steady glow only: no flashing, flickering or sudden white flash.
```

Clips C and D: to be written once B is made (Rift Warden character attached; her mouth stays closed; she points toward far black cliffs with an orange ember glow and a stone road opening toward them).

### Still to do

1. Clips B, C, D in Flow.
2. Join, download, put the file in Google Drive; Claude checks flashing, length and size.
3. Leda's two voice lines, captions and Spanish captions, for Mr. Scott's approval.
4. Compress (720p, about 1.5 Mbps, no audio track, under about 6 MB).
5. S-prompts: wire the video into the W1-L5 boss victory slot, and record the two Leda clips. Add the beats to `tools/cutscenes/scripts_source.py` and rebuild.
6. Notes for the other seven worlds.

## For Gemini in AI Studio: write the Flow prompts (Dec 14)

Mr. Scott will ask Gemini in AI Studio to write the Flow prompts for this scene. This is a writing job only: no game code changes, no files in the Studio repo. Read `docs/CUTSCENE-SPEC.md` (the cutscene guide: style, character bible, prompt template) and this file first.

### What went wrong with the first clips

Clip A came out almost still. The characters barely moved; only a swirl of light in the middle moved. Mr. Scott wants **beams of light shooting out of the Thornking's body as he dissolves**.

Likely cause: Claude's first prompts said "slow", "gently", "calm" and "smooth, steady" many times to keep the light from flashing. The video model read that as "hardly move."

### The fix: lots of motion, even brightness

Motion and flashing are different things. Flashing means the **whole picture** gets brighter and darker again quickly. Beams can **shoot, spin and sweep fast** as long as the overall brightness of the frame rises once and fades once.

- Use strong action verbs: shoots, splits, bursts outward (for beams, not light), spins, sweeps, shatters, flies, drifts.
- Describe what moves in each part of the 4 seconds (second 1, seconds 2 to 3, second 4).
- Give the camera one clear move (slow orbit, push-in or crane up). A moving camera makes the clip feel alive.
- Keep one safety sentence at the end: "The overall brightness rises once and fades once; no flashing, flickering, strobing or full-screen white flash; no flashing red."
- Do not repeat "slow", "gentle" or "calm" except in the last clip.

### Facts the prompts must keep

- Model: Omni 1.2 Flash, 16:9, 4-second clips. Clips B, C and D are added with the + after the previous clip on the Flow timeline, so each continues from the last frame.
- Saved Flow characters: **Runner**, **Thornking**, **Rift Warden**. Attach the ones in each clip. The project memory rule "Cutscene rules" is already saved in Flow.
- The Runner is only seen from behind, hood up, cyan wristband on the left arm.
- The Thornking: twisted dark brown bark body wrapped in thorny green vines, a crown of jagged branches with violet crystals, violet crystals on his shoulders, a skull-like bark face with glowing violet eyes, a thorny wooden club.
- The Warden's mouth stays closed. Leda's recorded voice plays over the video, so no one speaks on screen.
- No text in the picture. No gore. Teen look, never cartoon or little-kid.

### The four clips (about 16 seconds)

| Clip | Picture |
|---|---|
| A | The Runner thrusts the glowing wristband forward. Bright cracks split across the Thornking's bark. Beams of cyan, violet, gold and green light shoot out of the cracks in every direction and sweep across the forest as his body starts to break apart. |
| B | The Thornking shatters into glowing fragments and sparks that fly outward and upward; the beams spin once around the clearing and shrink back to nothing; sparks drift down in the moonlight. |
| C | The clearing is quiet. The Rift Warden walks up beside the Runner, staff in hand, its cyan crystal glowing. |
| D | The Warden raises her staff and points past the trees to far black cliffs with an orange ember glow; a stone road through the forest lights up toward them. Camera cranes up to show the road. |

### Claude's example for Clip A (Gemini may improve it)

```
Dark fantasy, semi-realistic painted cinematic style, deep teal and violet palette, not cartoon. Night in a misty clearing of giant roots in an ancient pine forest. Attach Runner and Thornking. Second 1: in the foreground the Runner, seen from behind with the hood up, thrusts the glowing cyan wristband toward the Thornking. Seconds 2 to 3: bright cracks split across the Thornking's bark body, and narrow beams of cyan, violet, gold and green light shoot out of the cracks in every direction, sweeping across the trees and mist; bark pieces start to break off and fly outward. Second 4: more beams pour out as his body begins to come apart into light. Camera: a steady push-in past the Runner's shoulder. The overall brightness rises once and stays even; no flashing, flickering, strobing or full-screen white flash; no flashing red. No text, no dialogue.
```

### Before anything ships

Claude measures the joined clip frame by frame for flashing (Mr. Scott puts the file in Google Drive), then writes Leda's two voice lines, the captions and the Spanish captions for approval.
