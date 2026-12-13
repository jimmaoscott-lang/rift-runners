# Teacher Report Plan

Started December 13, 2026 (brainstorm with Mr. Scott). This is the working plan for the student code, the records sent to the teacher's Google Sheet, the baseline (the Rift Scan) and the teacher hub. It replaces the phase order in `docs/IT-PROPOSAL.md` ("Dashboard plan") where they differ. Prompts start at S-217.

## Decisions (Mr. Scott, Dec 13)

1. **Going ahead now.** He has not heard back from Cameron (district technology). He is building anyway and will square it afterwards.
2. **Accounts.** The game is built on the Hayden Google account. The report Sheet lives in his work Google Drive (Brazosport ISD).
3. **Students start from home**, most likely on their school Chromebooks, until he can meet with technology. Each gets a code and the website address.
4. **Mic on at home.**
5. **Codes only in the Sheet.** No names. His code-to-name list stays with him, outside the Sheet, the game and both repos.
6. **First group: 3 to 5 of his highest-needs students.** He will warn them that two students on the mic at once can collide on the free speech plan, and that this is not a glitch.
7. **A new computer means game progress starts over.** Accepted.
8. **Other teachers may use it this year.**
9. **The baseline is read at the very start**, before any level, so later comparisons are honest.

Rule change that follows from these: "progress stays on the student's device" now has one exception. Records with a student code and no name go to the teacher's own district Google Sheet. `CLAUDE.md` and `AI-STUDIO.md` say so. The first teacher report prompt tells AI Studio to add it to the Studio `BUILD.md` decisions.

## Checked so far

- His work account's Apps Script "Who has access" menu offers: Only myself, Anyone within Brazosport ISD, Anyone with Google account, Anyone (his screenshots, Dec 13). His separate game hub project runs on "Anyone within Brazosport ISD" and works on the district network with a Google login. Leave that project alone.
- **Not proven yet:** that a script set to "Anyone" really deploys on his work account and takes a record from a device with no district sign-in. A district can still block it at deploy time. This is the first test of the first batch.
- Why "Anyone": the game sends in the background from GitHub Pages and cannot show a Google sign-in page, so a district-only script may refuse it even at school.

## How it works (Claude's design)

1. **Student code.** Random, such as `RR-7K4M`. No initials, ID numbers or class period. The first part of the code picks the teacher, so each teacher has their own Sheet and adding a teacher is one small prompt. The game asks for the code once on first launch and keeps it on the device.
2. **Records.** At the end of each level (and after a Rift Scan or Seal) the game sends one small record: code, date, level, counts, missed words from our own word lists, supports used, and which checker scored reading aloud. Never names, nicknames, audio or free text. Offline records wait on the device and send later.
3. **Receiver.** An Apps Script attached to the Sheet, set to run as the teacher with access "Anyone". It only adds rows. Nothing can be read back through it.
4. **The receiving address is in the game's public code.** Students at home cannot have a teacher type it into settings. The risk is junk rows; the Sheet ignores any code missing from its roster tab.
5. **The hub is the Sheet.** Report tabs sit behind the teacher's district login. No public page ever shows a student's numbers.
6. **Fallback if "Anyone" is blocked:** a "Copy my report" button; the student pastes the text into Google Classroom.

## Baseline: the Rift Scan (Claude's call)

Mr. Scott proposed the first Rift Seal, moved to the start. Changed for one reason: students reread "The Rift Froze" many times at the World 3 boss level, so later scores on it would rise from practice alone.

- **When:** before the first level. Framed as calibrating gear. No name or wording that points at a reading deficit.
- **Pattern check:** a few real and made-up words per pattern across the skill sequence. This is the starting map of reading problems. The Studio's existing placement may be the base for it (to check).
- **Cold reads:** two or three short passages that appear nowhere else in the game, each with two questions. The middle score is kept.
- **Re-scan:** the same passages at set points (for example after each boss). Same text, no practice between.
- **New device:** the Sheet keeps the earliest scan as the baseline and labels later ones re-scans, so starting over cannot overwrite the true starting point.
- **Limits:** tap-mode students get no words-per-minute number. This is the game's own measure and does not line up with district benchmark norms.

## What the Studio build saves today (first look, Studio f69237a, Dec 13)

| The hub needs | Saved on the device today? |
|---|---|
| Each level played: date, win or loss, words, first-try count | Yes (`BattleRecord`) |
| First-try accuracy by pattern | Yes (`patterns`, `levelPatterns`) |
| Supports used (Spanish help, audio, sound checks, voice fits) | Yes (`AccommodationSnapshot`) |
| Placement result | Yes (`PlacementReport`) |
| Rift Seal words per minute | Partly; check `sealReading.ts` |
| Which words were missed | No |
| Which wrong choice was tapped | No |
| Comprehension answers by question type | No |
| Minutes played | No |
| Student code, sending, Rift Scan | No |

The first batch therefore saves the missing items on the device, then sends them.

## The free speech plan

- On a "too busy" answer (429) the code hands the word to Chrome's checker (read in `speech.ts`, not tested live).
- The monthly limit is the bigger risk. Claude recalls about 5 hours of audio a month on the free Azure plan; Mr. Scott should confirm on his Azure page. That is roughly 6,000 to 9,000 word reads, or 15 to 25 levels each for five students.
- When Azure runs out, reads fall to Chrome, which scores more loosely. Every record carries the checker, and the hub never mixes the two silently.

## Hub contents (to design with Mr. Scott once real rows arrive)

Class board (last played, minutes this week, level, flags for 7 days idle or stuck on one pattern); baseline against now; pattern map with real and made-up words apart; trouble words and mix-ups; comprehension by question type; fluency with the scoring note; supports used; small groups by shared need; an IEP-style progress note to copy.

## Build order

1. Opus session: the record format, the Rift Scan (passages, word check, questions), and the first prewritten batch from S-217 (code entry, the new saves, the queue and sender, the Sheet script). First test: a record arrives at an "Anyone" script from a device with no district sign-in. Test on a Hayden account Sheet first, then move to the work Sheet.
2. Students do not start until the code entry, sending and Rift Scan are in, or their baseline is lost.
3. Hub tabs, designed with Mr. Scott.

## Claude's cautions (said once, his call)

- Records with codes going to a district Sheet is the low-risk part.
- Voice clips from home go through his personal Cloudflare and Azure accounts, which nobody at the district has approved. He chose mic on.
