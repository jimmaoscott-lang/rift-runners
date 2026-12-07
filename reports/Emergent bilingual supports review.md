# Spanish supports are sound; three gaps matter

The Spanish supports built in Rift Runners today follow what the research and the screening-test manuals recommend, and most of them should stay. Three gaps matter more than everything else. No Spanish speaker has reviewed any of the Spanish. Almost all Spanish audio is the Chromebook's computer voice, which may be missing or wrong on school devices. The one safeguard the design called for, a tap check when an accent swap lands on the sound being taught, was never built. With the voice fit on, a student in speak mode passes "chip" for "ship" in the very level that teaches sh and ch. A second layer of smaller problems (wrong cognate tags, mixed-up Spanish game terms, English-only feedback after a miss, no pictures) is cheap to fix. The evidence behind all of this is uneven: strong for teaching decoding to English learners and for adding meaning, mostly expert opinion for Spanish sound tips and cognate callouts, and missing for teens at this reading level and for any game. The game is designed to supplement reading instruction, and nothing here shows that it works.

**How to read this report**

- **Sources were mostly read as search summaries.** The researchers could not open most web pages, so research findings come from search-result excerpts and abstracts. Quotes are close to exact but unchecked. Check any number against the original before it goes in front of anyone.
- **The audit is a code reading.** It covers the Studio build at commit `82d82d1` (December 6, 2026). Nothing was played or heard, so audio quality and screen layout are unverified.
- **Spanish quality flags are an AI's reading.** They do not replace a Spanish speaker's review.
- **Confidence labels:** High (several good sources agree), Medium (reasonable sources, or sound reasoning from them), Low (thin evidence or a judgment call).

## What the research and rules say: decoding is half the job

**Teach decoding directly, and do not wait for spoken English.** The federal practice guides rate explicit small-group instruction in foundational skills as strong evidence for English learners ([IES 2007 guide](https://web.stanford.edu/~hakuta/Courses/Ed205X%20Website/Resources/IES%20Pracitce%20Guide%202007.pdf)). The National Literacy Panel found that English learners' word reading can equal that of native speakers, while comprehension "rarely" does ([Colorín Colorado summary](https://www.colorincolorado.org/node/54345)). Almost all of the trials come from kindergarten to grade 3. Confidence: High for the principle, Low for teens at this level.

**Meaning has to ride along with decoding.** A native speaker who decodes "ship" lands on a word already known. A beginner in English often lands on nothing. Claude Goldenberg, a leading researcher, calls a program where the only English taught is the decoded words "an impoverished ELD curriculum" ([Education Week, 2022](https://www.edweek.org/teaching-learning/the-science-of-reading-and-english-language-learners-what-the-research-says/2022/04)). The American Federation of Teachers guide recommends teaching the meaning of every word used in phonics practice ([AFT](https://www.aft.org/node/101820)). The 2023 joint statement from The Reading League and the National Committee for Effective Literacy agrees that English learners need explicit phonics along with oral language and connections to the home language ([EdSource](https://edsource.org/2023/english-learner-and-science-of-reading-advocates-sign-on-to-joint-statement/698233)). Confidence: High.

**Home-language word meanings help, and a picture helps more.** A gloss is a short meaning shown beside a word. Studies of language learners (mostly older students and adults learning a foreign language) found that home-language glosses beat English-only glosses ([Yanagisawa et al. 2020](https://www.cambridge.org/core/product/38124150D59DF3039EE1FF5AE88FE922)), and that a home-language word plus a picture beat either alone on an immediate test, with a smaller edge later ([Zhang et al. 2025](https://researchonline.lse.ac.uk/id/eprint/127744)). No study tested glosses inside a decoding activity. Confidence: Medium.

**Cognates are a small bonus at this level.** A cognate is a word that looks and means nearly the same in both languages (map and mapa). Students do not spot cognates without being shown ([Lubliner and Hiebert 2011](https://textproject.org/wp-content/uploads/2022/07/Lubliner-Hiebert.pdf)). The evidence is for longer academic words in upper elementary and beyond. Short decodable words are mostly not cognates, and the build's own count bears that out: 40 flagged of 313. Confidence: Medium.

**Spanish-to-English sound tips are expert advice with no trial behind them.** The patterns themselves are well documented: English v, both th sounds, z, sh, j, h and English r are missing from Spanish ([ASHA inventory](https://prep.asha.org/siteassets/uploadedfiles/spanish-phonemic-inventory.pdf)), most English short vowels have no Spanish match ([Words Their Way sample chapter](https://www.pearsonhighered.com/assets/samplechapter/0/1/3/2/013223968X.pdf)), Spanish speakers add an "e" before s-blends, and they drop or soften final consonants ([Gorman](https://bilinguistics.com/wp-content/uploads/2013/01/abad_1001.pdf)). No study was found that tests teaching these contrasts against the same phonics without them. Confidence: High for the patterns, Low for the teaching payoff.

**Made-up words are fine for checking and doubtful for teaching.** Timothy Shanahan's advice on teaching nonsense words is "Don't do it," while he accepts them for assessment ([Shanahan](https://readingrockets.org/blogs/shanahan-literacy/teaching-nonsense-words)). Experts are reported as extra cautious with English learners, who cannot tell a made-up word from a real one they have not met yet ([Collaborative Classroom](https://www.collaborativeclassroom.org/blog/pseudowords-reading-instruction/)). No trial settles it. Confidence: Low to Medium.

**An accent is never scored as a reading error.** DIBELS 8 says students "are not penalized for varied pronunciation due to consistent dialect, accent, or articulation differences," and gives a Spanish-speaker example ([DIBELS 8 guide](https://dibels.uoregon.edu/sites/default/files/2023-02/UO_Dibels_8_Scoring_Guide_2023.pdf)). Acadience says the same and adds that someone who knows the student's speech should retest when it is hard to understand ([Acadience](https://acadiencelearning.org/?p=12933)). Neither manual makes an exception for the sound being taught. Confidence: High.

**The speech engine is a rough listener.** The game uses Microsoft's Azure speech service. Microsoft's own page says it compares speech "to native speakers" ([Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/pronunciation-assessment/characteristics-and-limitations-pronunciation-assessment)). Microsoft tells teachers using its Reading Progress tool that it "may not recognize accents and dialects well" and to override it ([Microsoft Support](https://support.microsoft.com/en-us/education/learning-accelerators/getting-started-with-reading-progress-in-teams)). No independent test of Azure was found for single words, made-up words, Spanish accents or teen voices. That is the largest unknown in this whole review. Developer reports describe errors both ways: correct sounds scored low and wrong words scored high ([Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5707709/azure-speech-pronunciation-assessment-word-and-pho)).

**Rules that touch the game.** Texas law has said "emergent bilingual" since 2021 ([SB 2066](https://capitol.texas.gov/tlodocs/87R/billtext/pdf/SB02066F.pdf)), and for a student in both programs the ARD committee and LPAC must plan together ([TEA](https://tea.texas.gov/special-populations-and-support/special-education/programs-and-services/state-guidance/guidance-related-ard-committee-and-lpac-collaboration)). The researchers assumed a Texas school; tell Claude if that is wrong. The STAAR "Content and Language Supports" require that a student "routinely and effectively" uses such supports in class ([TEA](https://txassessmentdocs.atlassian.net/wiki/spaces/ODCCM/pages/2793210199)), so a count of support use is useful evidence for a committee. The federal 2015 guidance letter on English learners was withdrawn in August 2025, and the duties under Lau, the Equal Educational Opportunities Act and Castañeda are reported as unchanged ([Chalkbeat](https://www.chalkbeat.org/2025/08/20/trump-administration-rescinds-school-guidance-for-serving-english-learners/)). The updated federal children's privacy rule counts voiceprints as personal information for children under 13 ([Federal Register](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)), which reaches some 6th graders. This is not legal advice.

**Three kinds of students need different things.** This is reasoning from the research; no study tested it directly. Confidence: Medium.

| Student | What helps most | What helps least |
|---|---|---|
| Reads Spanish, new to English | Written Spanish meanings, cognates, sound tips | Slow pacing through easy patterns |
| Speaks Spanish, reads little in any language | Spoken Spanish and pictures | Written Spanish with no audio |
| Raised in U.S. schools, fluent spoken English | English meanings, pictures, sound tips | Spanish translations |

A fourth case: some students from Guatemala and southern Mexico speak Mam, K'iche' or Mixtec, and schools often record them as Spanish speakers ([The Century Foundation](https://tcf.org/content/commentary/improving-identification-screening-processes-indigenous-latinx-english-learners/)). Pictures are the only support that needs no language.

## What is built today: five switches, all off, mostly computer voice

All five Spanish switches from the design exist and work in the code, along with a one-tap preset and teacher-note counts ([EllSupportModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/EllSupportModal.tsx)). **Every switch starts off, and the game never asks about language** ([metrics.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/metrics.ts)). A Spanish-speaking student gets nothing unless someone finds the Español button.

**Built and working (by code reading)**

- [x] Spanish meanings on all 313 real words (308 from the main table, 5 from a fallback), with tap to hear ([ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts))
- [x] A plain English definition on tap (text only, no audio)
- [x] A "(cognate)" tag on 40 words
- [x] Spanish voice fit: accepts sh/ch, b/v, th said as t, s, f, d or z, an added "e" before s-blends, and short i said as "ee" ([speech.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts))
- [x] Slow Blend audio
- [x] "Puente en español" sound tips for 51 patterns ([SoundRuleModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/SoundRuleModal.tsx))
- [x] Spanish captions under English for story scenes (Worlds 1 to 3), the Level 1 tutorial, defender cards and creature cards
- [x] Teacher note listing which supports were on, plus three counts
- [x] Tap mode in every level, with Spanish-swap wrong choices in the sh/ch, th and World 3 Level 4 lists ([level1.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts))
- [x] A per-student voice check after a miss that can save a fit for one sound or one word ([QuickVoiceCheckModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/QuickVoiceCheckModal.tsx))
- [x] A Spanish label on made-up words: "Runa mágica · palabra inventada"

**Designed in `docs/DESIGN.md` section 8 and 8.1 but missing from the build**

- [ ] **The tap check.** The design says a swap on the taught sound "is neither a miss nor an automatic pass" and that the game shows two tap choices (ship / chip). No such code exists ([DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)).
- [ ] **A review by a Spanish speaker.** Neither repo records one. Every mention says a review is still needed.
- [ ] **Recorded Spanish audio.** About 12 of 313 meanings play a recorded clip. About 301 use the computer voice, as do all sound tips and tutorial lines ([word audio manifest](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/public/assets/audio/words/manifest.json)). 36 recorded Spanish interface clips sit unused.
- [ ] Pictures for concrete words
- [ ] The "you already know this one" cognate moment (only the English word "(cognate)" shows)
- [ ] Automatic turn-on when a student picks Spanish, with a teacher off-switch
- [ ] Spanish for menus, Settings, Results, and the feedback a student sees after a miss
- [ ] Targeted practice on the hard sound pairs
- [ ] A voice-fit count kept apart from other counts (it is mixed with personal voice profile matches)
- [ ] The planned Spanish-swap tap choices for World 3 Level 5

No open item in `CHECKLIST.md` tracks these missing pieces, so they are at risk of being forgotten.

## Verdicts: keep most, fix nearly all, drop little

| Built support | Verdict | Why | How sure |
|---|---|---|---|
| Spanish meanings | Keep, fix | The best-supported Spanish feature. It arrives after the reading attempt, so it cannot replace decoding. Fix: human review, one sense per word where possible, bigger text (now 12 px), recorded or verified audio. | Medium to High |
| "(cognate)" tag | Fix | Some tags look wrong: "dance: bailar" and "chance: oportunidad" show a Spanish word that is not the cognate. "much: mucho" is a look-alike. Several tags sit on two-meaning lines. A wrong tag teaches a false link. | High that these need a check |
| English "Meaning" definition | Keep, add audio | Serves students fluent in spoken English. The definition cannot be heard today, which conflicts with the "every word can be heard" rule. | Medium |
| Spanish voice fit | Keep, fix | Matches the screening manuals and Microsoft's own advice. Problems: no tap check, no cover for dropped final consonants, "seat" for "sit" passes while "set" for "sit" fails though both are documented Spanish patterns ([Escudero and Boersma, as summarized](http://www.lingref.com/cpp/hls/15/paper2879.pdf)), and th said as s or f had no source in the notes. | High to keep, Medium on the details |
| Per-student voice check | Keep | This is the manuals' own rule: judge the student in front of you. | High |
| Tap mode with swap choices | Keep, extend | The fairest check the game has, since it needs no speech. Add the planned World 3 Level 5 sets. | High |
| Slow Blend | Keep | No research on it was gathered. It carries no known risk. | Low |
| "Puente en español" tips | Keep, fix | Clear, teen-appropriate, and aimed at real transfer problems. Fix a few weak tips (th treats two sounds as one; short u gives no anchor), add tips for b/v, z, j, h and final blends, and give them real audio. | Medium to keep, Low on payoff |
| Spanish captions | Keep, fix | The Spanish reads as grammatical and teen-appropriate. Problems: three names for the same game terms, English tower names mixed in, tiny text, and a developer line ("Load MP4") in a student caption. | High |
| One-tap preset | Keep, rename | "ELL" is a label Texas dropped, and "Soporte" is a tech anglicism ("Apoyo" is more natural). A neutral name avoids marking a student. | Medium |
| Teacher note counts | Keep, fix | Useful for LPAC and ARD records. Split voice-fit matches from personal profile matches, name which swap fired, and add a caution line. | Medium |
| Made-up word label | Keep, fix | The label is right, and made-up words get no Spanish meaning, which is correct. "Mágica" may read young, and nothing explains why made-up words are there. | Medium |
| Switches default off | Keep, fix the path | Off by default matches Lexia, where a teacher turns language support on per student ([Lexia](https://community.lexialearning.com/powerup-faq-124/how-do-students-access-language-support-in-powerup-975)). The gap is that nothing prompts anyone to turn it on. | Medium |
| Unused clips and stale data | Drop or use | 36 unused Spanish clips, an unused Spanish-definition field, and stale cognate flags in the level file. Use the clips or remove them. | High |

## Recommended changes, most important first

| # | Change | Why it ranks here | How sure |
|---|---|---|---|
| 1 | **Get a Spanish speaker to review every Spanish line before students see it.** Start with the 313 meanings and the cognate tags. | A project rule that has never been met. Human translation is the market norm ([Newsela](https://newsela.com/about/blog/how-to-use-spanish-texts-on-newsela)). Single-word translations are where AI drafts go wrong most. | High |
| 2 | **Build the tap check.** When speech shows a swap on the sound that level teaches, show two tap choices in place of a pass or a miss. Do the same for short a/o and short i/e misses. | Today the fit hides whether a student can read sh versus ch. Strict vowel scoring can also mark an accent as an error. The tap check solves both without speech. | High on the idea, Medium on details |
| 3 | **Make Spanish audio dependable.** Check a school Chromebook for a Spanish voice, record the meanings and tips, fix the 4 clip names that no longer match, and tag Spanish text so screen tools read it as Spanish ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)). | Students who speak Spanish and do not read it depend on audio. With no Spanish voice on the device, the support is silent. | High that it matters; device status unknown |
| 4 | **Fix the wrong cognate tags and two-meaning lines.** Say the cognate note in Spanish, short and plain. | Cheap, and a wrong tag misteaches. | High |
| 5 | **Change how misses read.** Use wording that blames the microphone ("I didn't catch that"), add a Spanish line under miss coaching, and after two spoken tries offer tap with the same reward. | Feedback after a miss is the one place with no Spanish at all. Pronunciation anxiety is strongly tied to unwillingness to speak (r = −.60 in one study of Polish students) ([Baran-Łucarz](https://www.researchgate.net/publication/276887286_The_Link_between_Pronunciation_Anxiety_and_Willingness_to_Communicate_in_the_Foreign-Language_Classroom_The_Polish_EFL_Context)). No study covers U.S. teens. | Medium |
| 6 | **Decide how supports get turned on.** Use a neutral name, a private way to set it, each switch separate, and one neutral language question at first launch for every student. | Supports nobody finds help nobody. A visible "ELL" label can embarrass a teen. | Medium |
| 7 | **Add pictures for concrete words.** | Strongest gloss condition in the research, and the only support for students with little Spanish. Evidence comes from other kinds of learners. | Medium |
| 8 | **Widen and sharpen the voice fit.** Cover dropped final consonants, settle the short i rule, give the teacher per-sound switches, and log which swap fired. | Final-consonant changes are well documented and will cause false misses in short words. | Medium |
| 9 | **Run a small accuracy check with adult volunteers** who speak Spanish-accented English, reading the game's word lists against a human scorer. No student recordings. | Nobody has measured how Azure handles this. Every speech verdict rests on that unknown. | High on value |
| 10 | **Clean up captions.** One Spanish name per game term, remove the "Load MP4" line, raise Spanish text size. | Cheap and visible. | High |
| 11 | **Update the teacher note.** Separate counts, neutral wording, and a caution: "Speech checking can mishear accents. Use with other evidence." | Keeps support use from reading as a deficit score. | Medium |
| 12 | **Explain made-up words once in Spanish and keep them a small share.** | Expert caution only; no trial either way. | Low to Medium |
| 13 | **Add the planned swap choices to World 3 Level 5.** | Finishes a design already made. | Medium |
| 14 | **Plan for meaning beyond single words:** short sentences, spelling the word, and the path into longer words. Describe the game to teachers as one part of instruction. | The federal grades 4 to 9 guide rates decoding with spelling built in as strong evidence and aims at multisyllable words ([WWC](https://ies.ed.gov/ncee/wwc/Docs/practiceguide/WWC-OverviewReadingInterven4-9.pdf)). How to do it in a game is untested. | High on need, Low on method |
| 15 | **Write a one-page Spanish family note** (human-reviewed) and confirm that student audio is not kept by the speech service. | Good practice for families and for the under-13 privacy rule. Not legal advice. | Medium |

**What only you can do, Mr. Scott**

1. Find a Spanish-speaking colleague, ideally a bilingual teacher on campus, for the review in item 1.
2. Open the game on a school Chromebook, turn on Español, tap a Spanish meaning, and tell Claude whether a Spanish voice plays.
3. Tell Claude roughly which of the three student types above fits most of your students. That decides whether pictures or translations come first.
4. Confirm the school is in Texas, so the right state rules apply.
5. Say how you want the Spanish supports turned on: by you, by the student, or by one question at first launch.

## Conclusion

The build has more Spanish support than Lexia PowerUp, the comparable teen product, which limits home-language help to directions. That lead is also a warning: the features furthest ahead of the market (per-word meanings, cognate tags, sound tips, an accent-aware speech fit) are the ones with the least research behind them and the least outside checking. The first two changes on the list close that gap with people and with tap choices, and neither depends on new research.

The review also changes how the voice fit should be understood. It was designed as a fairness feature. With Azure unmeasured on these voices and errors reported in both directions, speech scoring is best treated as a first guess, with tap mode as the trusted check. Teachers should read a student's in-game decoding record with that in mind, and a strong record should never be taken as proof that comprehension is in place.
