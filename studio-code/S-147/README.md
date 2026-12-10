# S-147: the mic stops listening sooner in a noisy room

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 169eaa7. Nothing was pushed to the Studio.

## Why
Mr. Scott's test (Dec 10): a mic result took 2 to 3 seconds with the TV off and 3 to 5 seconds with it on. The end-of-speech check in `src/lib/speech.ts` used one fixed loudness line (`voiceThreshold = 0.013`). TV sound sits above that line, so the game kept hearing "speech" and waited for its 4.2 second cap (`SPEECH_SCORE_CONFIG.maxListenMs`) before sending the word to Azure. A classroom will do the same.

## What it does
- The warm mic already runs between words (it closes after 60 seconds unused). While it is idle, a new `NoiseFloor` learns the room's steady noise: it climbs slowly (a short game sound, cough or word barely moves it) and drops fast when the room goes quiet.
- At each Say It, the voice line is twice the room noise, never below 0.013 (today's line) and never above 0.04. Both the start-of-speech and end-of-speech checks use it, as they used 0.013 before.
- Until about half a second of idle mic has been heard (the first word after the mic opens), the line is 0.013, exactly as today. Opening or closing the mic forgets the room.
- Nothing else changes: the 0.65 second quiet wait, the 4.2 second cap, the recording sent to Azure, scoring, voice fits, Spanish help, Tap only.

## Files
- `noiseFloor.ts`: new file, copy whole to `src/lib/noiseFloor.ts`.
- `speech.ts.edits.txt`: 6 edits to `src/lib/speech.ts`.

## Tests (scratch copy of 169eaa7)
- Edits apply (every FIND found once); lint and build pass.
- `tools/studio-tests/s147_endpoint.mts` drives the real `SpeechVerifier` with a fake mic and a virtual clock (48 kHz, 1024-sample frames, levels as RMS), old code against new. Time from Say It until the word is sent to the speech worker:

| Case | Old | New | Voice line |
|---|---|---|---|
| A quiet room, normal read | 1.56 s | 1.56 s | 0.013 |
| B quiet room, soft reader | 1.56 s | 1.56 s | 0.013 |
| C quiet room, 0.5 s pause mid word | 2.16 s | 2.16 s | 0.013 |
| D TV, normal read | 4.22 s (cap) | 1.56 s | 0.036 |
| E TV, reader starts after 2.5 s | 4.22 s (cap) | 3.76 s (0.65 s after the word) | 0.036 |
| F TV, 0.5 s pause mid word | 4.22 s (cap) | 2.16 s (not cut off at the pause) | 0.035 |
| G TV, soft reader barely above the TV | 4.22 s (cap) | 4.22 s (cap, same as today) | 0.037 |
| H loud room, normal read | 4.22 s (cap) | 1.56 s | 0.04 |
| I TV, first word after the mic opens | 4.35 s (cap) | 4.35 s (same as today) | 0.013 |
| J TV, only 0.2 s between result and next Say It | 4.22 s (cap) | 1.56 s | 0.036 |
| K TV, 1 s game sound while idle | 4.22 s (cap) | 1.56 s | 0.035 |
| L TV with two loud bursts after the word | 4.22 s (cap) | 2.56 s | 0.036 |
| M quiet room, stretched final s | 2.16 s | 2.16 s | 0.013 |

  Every quiet-room case is identical to today. In noise, no case ends sooner than today's 0.65 seconds after the last loud sound, and the worst cases fall back to today's 4.2 second cap. Case I first ran at 1.56 s with a stale floor from the room before; edit 6 (forget the room when the mic closes) fixed that.
- Azure scoring and the saved mic tries are not affected: the scoring code is untouched, and in noise the clip only ends sooner.

## Not tested
- A real mic, a real TV or classroom, and a Chromebook. The levels (TV about 0.02, speech about 0.08) are estimates; Mr. Scott's by-hand check is the real test.
