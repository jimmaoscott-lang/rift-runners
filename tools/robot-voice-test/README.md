# Robot voice mic test (pilot, Dec 17, 2026)

Checks the game's speech rules without a person at the mic. Free offline voices say each word correctly and with planned mistakes, the clips go to the game's own speech checker, and the Studio's `scoreAzureWord` rules give the verdict.

**Status (Mr. Scott, Dec 23): a small run for each new level before its Words batch**, in place of one big run at the end. A sample of every built world ran Dec 23 (`2026-12-23/`, Test 168). Keep the checker's raw answers from every run so later mic rule changes replay for free. See the checklist item "Robot voice mic test". Newest run: `2026-12-25-long-words/` (Test 194). Always include the longest word of a level: a word the checker refuses is a bug no unit test shows. **When a test uses a list of possible mistakes, build the list by rule.** A list taken from the test's own mistakes looks far better than it is.

## Steps the pilot used

1. Voices: `pip install piper-tts`, then download voices from `https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-libritts-high.tar.gz` (904 speakers; 12, 87, 203, 415 and 640 read well). The lessac, ryan and amy voices read poorly for the checker; drop them.
2. `gen.py` makes 16 kHz WAV clips from exact sounds (`[[ dʒˈɑːb ]]` says "job"). Each row: target word, what is said, the sounds, and whether the game should accept it.
3. `run.py` posts each clip to the speech worker's `/check?ref=word`, one at a time. The worker's site must be allowed in the cloud environment (done Dec 17).
4. `score.ts` is bundled with esbuild beside a read-only Studio clone and runs `scoreAzureWord` on each answer. Build line: `npx esbuild score.ts --bundle --platform=node --format=cjs --outfile=score.cjs --banner:js="globalThis.window=globalThis;globalThis.location={hostname:'localhost',search:'',href:'http://localhost/'};globalThis.localStorage={getItem(){return null},setItem(){},removeItem(){}};globalThis.navigator=globalThis.navigator||{};" --define:import.meta.env.BASE_URL='"/"'`

Paths inside the three scripts point at the pilot's scratch folders (`../voices/`, `../studio/`). Fix them when this becomes a real tool.

## Pilot result (Studio 409fc2f, 10 words, 8 voices, 256 clips, 4 min 44 s)

Wrong readings the game accepted: job for jab 2 of 8, jib for jab 4, flarth for flerth 5, florth for flerth 3, sess for zess 6 (the z and s rule), cheb for chib 2, vang for veng 2, sharl for sherl 2. Refused by every voice: nest for next, mot and moss for moth, pig for peg, shell for sherl. Full rows: `pilot-2026-12-17-scored.json`.

## Rules for the full run

- **Standard plan from Dec 24 (Mr. Scott).** The free-hours rule below is retired: no monthly stop, $1.00 per billed audio hour.
- **Price a run by clips (measured Dec 24): 1,800 clips = $1.** Azure rounds every clip up to the next whole second, so a 1.2 second robot clip bills 2 seconds. Cost = clips x 2 / 3600 dollars. A level run of 240 to 500 clips is 13 to 28 cents. Do not price from the audio minutes `gen.py` prints: that comes out about 40% low. Tell Mr. Scott the clip count and dollars before a run. **Changed Dec 29 (the bill reached $18.47 and the budget alert went off): any run over about 200 clips or 5 minutes of audio needs his yes first, with the price and the running total.** The old rule ($2 with no yes) let many small runs add up to about $14. How this was measured: [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md), "Speech costs, measured".
- **Azure errors:** A lone azure-400 is not a sign of a used-up month; retry it and count how many.
- (Retired) **Protect the free hours (Claude, Dec 23).** The free Azure plan stops at 18,000 seconds a calendar month, for the game and the tests together. The Dec 22 and 23 runs used about 6,000 and the game's checker went down for the rest of the month. Before any run: add up the clip length (`gen.py` prints it) and ask Mr. Scott for the month's total (Azure portal, Speech resource, Metrics, Audio Seconds Transcribed, Sum). Over 10 minutes of audio needs his yes. Keep all robot voice tests under 60 minutes a month. An azure-400 on every clip while /health is fine means the hours are gone: stop.
- Test the risky words only: every word with an ending (planned mistakes: another ending, the base alone, "lie" for -ly, a wrong vowel in the base); every made-up word; er, ir, ur, ar and or words; words starting with j, ch, sh or y; short e or i before n, m or ng; x words and blends; z and j words; th, ng and tch endings.
- Send one clip per made-up word first and read the sounds Azure expects, to catch misread spellings (baf as letters, chot as shot).
- Planned mistakes come from each word's own tap `options`, plus one vowel swap.
- Count a wrong word as accepted only when 2 or more voices agree (a voice sometimes says the word wrong itself).
- 12 pilot clips came back `azure-401`; cause not confirmed. Retry those.
- Azure free plan: one clip at a time and 5 audio hours a month (about 600 words at 20 clips a word). Count the words first, then Mr. Scott decides about a paid plan.
- Limit: clean adult voices test "accepts wrong words" well and "refuses right words" only roughly. Mr. Scott's Dec 17 mic list (48 rows) is the evidence for refusals.
