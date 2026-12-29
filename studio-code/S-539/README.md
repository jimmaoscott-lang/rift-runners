# S-539: the learning card's light follows the voice

Written and tested by Claude (Dec 29, 2026) on a scratch copy of Studio 412fd10.

## Why
Mr. Scott, Dec 27: on the soft c card the voice and the lit tiles do not line up. Measured on every card ([Test 254](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)):
1. The light came on when the game asked for a sound. The sound came later, after it was fetched.
2. Each light stayed on about a quarter second after its sound ended, and the sound row stayed lit through "as in".
3. After the last word every tile stayed lit. A tap on one tile then played its sound and moved no light.

## What it does
- A light comes on when the voice is heard and goes off when the voice goes quiet. The game finds both moments inside the clip.
- All the clips of a card are fetched when it opens.
- A tapped line, sound, tile or word is lit only while it is heard. A newer sound takes the light from an older one.
- The words, the pauses between sounds, the 12 second rule for the buttons and the look of the card do not change.

## Files
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 20 blocks, in order. Each FIND appears once. |
| `SoundRuleModal.tsx.edits.txt` | src/components/SoundRuleModal.tsx, 16 blocks, in order. Each FIND appears once. |
