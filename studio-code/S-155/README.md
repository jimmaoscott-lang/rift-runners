# S-155: the Rift Seal's read-aloud check works inside AI Studio's preview

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at c2dbbf3. Nothing was pushed to the Studio.

## Why
Mr. Scott read the Rift Seal aloud and the screen said "The checker is not answering." Inside AI Studio's preview the game talks to the speech worker through a relay in `server.ts` (`/api/speech/...`). The relay had routes for the health check and the one-word check only. The Seal's sentence check (`/api/speech/passage`) did not exist there, so the relay answered 404 and the Seal reader reported `checker`. The published site (GitHub Pages) does not use the relay; it calls the worker directly.

## The change
`server.ts.edits.txt`, 1 edit: a new route `POST /api/speech/passage` beside `/api/speech/check`. It passes the sentence text (`?ref=`) and the recording to the worker's `/passage` and returns the worker's answer and status unchanged. Same limits as the worker: text up to 400 characters of letters, digits and plain punctuation; audio 1,000 bytes to 960 KB. It waits up to 11 seconds (the game gives up at 12).

## Tests (scratch copy)
- The FIND is found once; lint passes.
- Relay run before and after, posting a sentence check: before 404; after, the route answers (502 `worker-timeout` here, because Claude's computer cannot reach the worker; the one-word route gives the same 502 here). Bad text gives 400 `bad-text`, a 1-byte body gives 400 `bad-audio`.

## Not tested
- A real answer from the worker and Azure. Mr. Scott's next Seal read on the mic is that test.
