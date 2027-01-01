# Rift Runners: notes for the technology meeting

Checked against the game code on December 31, 2026 (version 677882d). This replaces the older address list in [IT-PROPOSAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/IT-PROPOSAL.md): the Google Fonts addresses are no longer needed.

## What it is

- A reading game for grades 6 to 12, designed to supplement reading instruction. It has not been tested in classrooms yet.
- It runs in Chrome from a web address. Nothing to install, no extension, no account, no password.
- Game: https://jimmaoscott-lang.github.io/rift-runners-studio/

## How it works

- Students read words to earn crystals, and spend crystals on towers that defend a base.
- 41 levels in 8 worlds. Later levels add phrases, sentences, passages and stories.
- A student can read aloud into the microphone or tap answers. The whole game works by tapping, with no microphone.
- Students can hear the words read aloud. Spanish help is optional.
- No chat, no ads, no purchases, no contact between students.

## Sites to unblock

| Address | What it is for | Needed? |
|---|---|---|
| `jimmaoscott-lang.github.io` | The game, pictures and sounds | Yes |
| `script.google.com` | Sends progress records to the teacher's Google Sheet | Yes, for teacher reports |
| `script.googleusercontent.com` | Google uses it to answer those records | Yes, for teacher reports |
| `rift-runners-speech.jimmaoscott.workers.dev` | Checks reading aloud | Only if students use the microphone |

Reading aloud also needs microphone permission in Chrome for `jimmaoscott-lang.github.io`.

## How it saves

- Game progress saves by itself in Chrome on that Chromebook. There is no cloud save.
- It is lost if the browser data is cleared, or if the Chromebook erases data at sign-out. A new Chromebook starts over.
- After each level, a small record goes to a Google Sheet in Mr. Scott's district Google account. If the Chromebook is offline, the record waits and goes later.

## What it saves

- **On the Chromebook:** levels finished, settings, supports used, practice history, and speech settings.
- **In the teacher's Sheet:** a random student code (such as RR-7K4M), a random device tag, date, level, win or loss, minutes, words right and missed, answers on short questions, supports used, reading check scores and words a minute.
- If a student saves a voice setting for an accent or a speech difference, its name goes to the Sheet too, such as "sh for ch".
- **Never collected:** names, student IDs, emails, birthdays, locations. No tracking or analytics tools.
- The list that matches codes to students stays with Mr. Scott, outside the game and the Sheet.

## What happens to a student's voice

- The microphone is off for every student until I turn it on for that student's code in my Sheet, after a parent signs. With it off, the game does not contact the scoring program at all.
- When it is on, it opens only when the student taps a speak button, and Chrome asks permission first. The light can stay on up to a minute afterward.
- A clip of a few seconds (longer for a passage) goes over a secure connection to a scoring program on Cloudflare, then to Microsoft Azure Speech, which sends back a score.
- The game and the scoring program do not keep the audio. Microsoft says it [does not retain or store](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/speech-to-text/data-privacy-security) audio from this kind of scoring.
- Cloudflare keeps routine records of each request for [at least 31 days](https://developers.cloudflare.com/observability/logs/datasets/), as web hosts do. A record can include the time, the device's internet address, and the word or sentence being read. It holds no recording, name or student code.
- A teacher setting also turns the microphone off for everyone on a device.

## What it teaches

- World 1: short vowels
- World 2: sh, ch, th, wh, ck and blends
- World 3: silent e, word endings such as ng and tch, soft c and g, three-letter blends
- World 4: vowel teams and silent letters
- World 5: vowels with r, and words with w
- World 6: splitting long words into syllables
- World 7: endings, prefixes, suffixes and roots
- World 8: Latin and Greek word parts, sentences, short passages and a story
- Also: word meanings, and short questions about what was read
- A 48-word and three-story reading check near the start, repeated at the end

## Tell them up front

- The game site, the scoring program and the Azure account are Mr. Scott's personal accounts. The Sheet is in his district account.
- The game code is public. It holds no student information.
- Placing towers needs a mouse, touchpad or touchscreen. Keyboard-only play is not finished. It can be added if the district needs it.
- Chrome's own speech recognizer sends audio to Google. It is off, and only a teacher setting can turn it on.

## Ask them

1. Can you unblock the four addresses for students?
2. Do student Chromebooks erase browser data at sign-out? If so, progress is lost each time.
3. May students use the microphone on this site, and what privacy review or parent permission is needed?
4. May I have a student login and a student Chromebook to test on?
5. Do student Chromebooks have a Spanish text-to-speech voice? If not, can one be added?
6. Who gives written approval before students play?

Privacy page: https://jimmaoscott-lang.github.io/rift-runners/privacy.html. Parent letter: https://jimmaoscott-lang.github.io/rift-runners/parent-letter.html
