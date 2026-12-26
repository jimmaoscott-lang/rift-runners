# W8-L2 Null Field: reading design (draft for the brief, section 10)

Written December 26, 2026 (Claude, Opus). This is the text of the brief's section 10, ready to paste, followed by what the director still has to decide and two questions for Mr. Scott. Reading text: [docs/W8-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-ORDERS.md). Pool: [docs/WORD-PLAN.md, W8-L2](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md).

## 10. Reading design (Claude's call; to be recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 39)

**Lesson:** Greek word parts, and the Greek spelling ph for the sound f.

**Locks (4), two Greek parts each:** tele- and auto-; photo- and micro-; bio- and geo- (with two -ology words); graph and -meter.

**The pool** (`docs/word-plan.json`, written by `tools/word_plan/w8l2_mkpool.py`; `tools/word_plan/w8l2_wordcheck.py` 0 flags). 64 real words, 16 for each lock, and 12 made-up words (share 0.15).

- **tele- and auto-:** telephone telegraph telescope telegram telephoto teleport telecast telepathic, auto automatic autograph autopilot automate automation automotive autobiography
- **photo- and micro-:** photo photon photograph photocopy photographic photogenic photography photoelectric, microscope microphone microwave microchip microbe microfilm microscopic microbiology
- **bio- and geo-:** biology biography biologist biomass bionic biometric biodiversity, geology geography geometry geologist geothermal geometric geographic, and for -ology: ecology zoology
- **graph and -meter:** graph graphic graphics graphite graphing phonograph polygraph infographic, meter thermometer speedometer kilometer centimeter millimeter diameter perimeter
- **Made-up words (tap only):** teleflimp autoblap televump, photoshog microplish photozump, bioclug geoflimp biovump, blapgraph clugmeter zumpgraph. Each is a real Greek part with a made-up base whose clip already works. No base has ch in it.
- **Middle school words: 47 of 64, about three quarters** (Rift Edge had 42). The 17 everyday words: telephone, telecast, teleport, auto, autograph, autopilot, photo, photograph, photocopy, photogenic, microphone, microwave, microchip, graphic, graphics, meter, speedometer.
- **ph says f in 21 pool words** (every photo, graph and phone word), so the ph card has plenty to ride on.

**Left out on purpose**
- **Every word where ch says k:** technology, biotech, biochemist, chronometer (and chemist, mechanic, echo, anchor). The checker has no "ch says k" key, so it refuses all of them. The ch card waits (see "For the director" below). microchip stays in the pool; there ch says ch, as it always has.
- **A part the sequence has not taught, so the checker finds no way to read the word:** television (the short i before -sion), automobile (-ile says "eel"), biosphere (sphere), paragraph (par says "pair"), barometer.
- **Not in the pronouncing dictionary, or too rare for the checker:** autofocus, autocorrect, photocell, photoshoot, biofuel, geode, pictograph, digraph, microgram.
- **Not classroom-safe:** none of the starting words failed this check.
- **Added in their place:** telepathic; auto, automotive, autobiography; photography, photoelectric; microbiology; biologist, bionic, biometric, biodiversity; geographic; zoology; graphing, polygraph, infographic; meter, millimeter.

**Decisions**
1. **A word belongs to the lock of its first Greek part.** telegraph is a tele- word, photograph a photo- word, autobiography an auto- word. No graph or -meter word starts with a part from locks 1 to 3.
2. **The Greek part is its own tile.** It is the first tile in locks 1 to 3 (tele | scope, bio | mass) and the graph or meter tile in lock 4 (pol | y | graph, cen | ti | meter, graph | ite). A one-beat rest is one tile; a longer rest is split into its beats (auto | pi | lot). A second taught part is one tile too: tele | photo, micro | bio | lo | gy, auto | bio | gra | phy, photo | graph | ic.
3. **Four words show beats instead,** because the part runs into the rest of the word: pho | ton and mi | crobe (first beat is the target), and ec | ology and zo | ology, which show -ology as the last tile. biology and geology show bio and geo first (bio | lo | gy), since a tile cannot be both.
4. **The strong beat moves in 16 words, and a part changes its sound.** The pool marks each one (`stressShift`).
   - bio says "BY-oh" in biomass, biometric and biodiversity, and "by-OL" or "by-OG" in biology, biologist, biography, bionic, autobiography and microbiology.
   - geo says "JEE-oh" in geothermal, geometric and geographic, and "jee-OL", "jee-OG", "jee-OM" in geology, geologist, geography and geometry.
   - photo says "FOH-toh" in photograph and photographic, and "fuh-TOG" in photography.
   - -meter says "MEE-ter" in meter, centimeter and millimeter, and "muh-ter" after a strong beat in thermometer, speedometer, diameter and perimeter.
   - kilometer has two accepted readings: "kih-LOM-uh-ter" and "KIL-uh-mee-ter".
5. **How tiles and the mic should treat the shift (proposal; stage 2 writes the code).**
   - A tap on a part tile always plays the part's clear form ("BY-oh", "MEE-ter"). That is the form the rule card teaches and the meaning hangs on.
   - A tap on the whole word plays it the way it is said. The 16 words get a small mark on the strong beat, and one card says "The strong beat can move in a long word: photograph, photography." This is the World 6 flex again: try it one way, then the other, and keep the one that is a word.
   - The game already has a way to play a part "as said in the word" (`PART_SOUNDS` in the Studio's `src/lib/audio.ts`, used for an | i | mal). Stage 2 can use it for the second tap on a tile if the clear form alone confuses students.
   - **Mic:** the word as it is said is right. A part-by-part read with every part in its clear form ("BY-oh-LOH-jee") opens the Sound check and never counts as a miss by itself, like the base read with no prefix on Rift Edge. Both readings of kilometer are right. A different part (geology for biology) is a miss.
6. **Each part card gives the meaning in one line,** with a Spanish note. Every part is the same or nearly the same in Spanish (tele, auto, foto, micro, bio, geo, -logía, -grafo and -grafía, -metro), so this is another strong level for emergent bilingual students. One caution on the ph card: Spanish spells this sound with f (foto, teléfono, gráfico), and the note says so.
7. **The meaning is only claimed where the parts add up.** telescope (far, look), microscope, thermometer and biology do. The cards do not use automotive or graphite to teach a meaning.
8. **Tap choices keep one part and change the other,** the World 7 rule: telescope with microscope and telegraph; biology with geology and biography; thermometer with speedometer and thermal. Real words get real words. Written at stage 2.
9. **Phrase cards go on at about 1 Forge card in 4,** one step longer: 4 to 6 words (Rift Edge had 3 to 5). 16 phrases, four for each lock. Each holds a pool word. Each wrong choice changes exactly one word: the first changes a word near the start, the second changes the last word, so the whole phrase has to be read. No pair that the mic cannot split (no last and lost). Rules as on Rift Edge: two reads, pays for two words, counts toward the lock of its pool word, no timer.
10. **Scout reports keep inference questions** (3 to 4 sentences, one thing left unsaid). The six drafts still need their wave lines (see below).
11. **No new heart words and no Rift Seal** on this level.

**Rule cards (draft text, checked at stage 2).** One card for each lock, plus three that are never locks.
- **tele- and auto-:** "tele- means far: telephone, telescope. auto- means self: automatic, autograph." Spanish note: son iguales en español: teléfono, telescopio, automático, autógrafo.
- **photo- and micro-:** "photo- means light: photograph, photon. micro- means tiny: microscope, microchip." Spanish note: en español foto- se escribe con f: fotografía, fotón, microscopio.
- **bio- and geo-:** "bio- means life: biology, biography. geo- means earth: geology, geography." Spanish note: biología, biografía, geología, geografía.
- **-ology (card only):** "-ology means the study of: biology, ecology." Spanish note: en español es -logía: biología, ecología.
- **graph and -meter:** "graph means write or draw: telegraph, photograph. -meter means measure: thermometer, speedometer." Spanish note: -grafo, -grafía y -metro: telégrafo, fotografía, termómetro, kilómetro.
- **ph says f (card only):** "ph says f: photo, graph, phone." Spanish note: en inglés ph suena como la f de foto y teléfono. En español se escribe con f.
- **The strong beat moves (card only, new):** "The strong beat can move in a long word: photograph, photography." Spanish note: pasa igual en español: fotógrafo, fotografía.
- **Read a phrase (built on Rift Edge, unchanged):** "Read the words in one group, the way you would say them."
- **ch can say k (waits):** "ch can say k in Greek words: technology, chemist." Spanish note: en español se escribe con c o qu: tecnología, químico. It can not ship until the checker can read these words.
- Checked with `check_passages.py`: every content word in the lines above passes except technology and chemist. The checker also stops on the part names and letter names themselves (ology, ph, f, ch, k), on "says" and on "group"; those are in rule cards the game already shows.

**Cards a student reads** ([docs/W8-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-ORDERS.md); `check_passages.py` 0 flags, 295 distinct words; order tool `tools/battle-orders/w8l2_orders.py`, 48 orders and 16 phrases ok)
- 48 battle orders, 12 for each lock. The key of every order is a pool word of that lock (the tool checks it). All three choices fit the words next to the blank, and "a" or "an" never gives the answer away (the tool checks it).
- 16 phrase cards, 4 to 6 words.
- 6 scout reports with inference questions. **They are not checked against the waves yet:** the draft waves file was not there when they were written, so they say only what is certain about the two new creatures and the Photon Spire, and name no wave. Each needs one line naming its wave's beasts once the waves are drafted.
- Intel and tower card text for the Null Swarm, the Mirror Knight, the Photon Spire and its two specialties.
- **Names on the cards:** "the photon mast", "a photon", "the photon chain", "the photon cannon" (it was "the light cannon" on Rift Edge), "the null swarm", "the glass knight", "plates", "the shell", "a beam", "zap", "the shock trap", "the null zone", "the camp".
- **Words the checker refuses, and what the cards say instead:** spire: "mast". mirror: "glass". shield: "shell". field: "zone". armor: "plates". laser: "beam". small: "tiny". arc: the Photon Arc card leaves the word out. six: no card gives the number. nothing: "can not hurt it". as, speck, memory, walk, odd and group also fail and are not used. photon, null, knight, swarm, chain, web and lens pass.
- **What the card text says about the game (stage 2 checks each against the built numbers):** zap can not hurt a null swarm (electricResist 1); a beam can not hurt a glass knight (laserResist 1: the Laser Turret, Prism Tower, Orbital Laser and Ion Beam); the knight's plates and shell make shots weak; a photon goes through the plates and is not bounced back (the planned Photon Spire does "true" damage). The cards give no chain numbers.

**Clips stage 2 will need** (counted against both sound manifests in the Studio at 7c82bbf, `words` and `words2`)

| Kind | Count | New clips |
|---|---|---|
| Real words | 64 | 63 (telescope has one) |
| Made-up words | 12 | 12 |
| Word parts (tiles) | 81 different tiles | 30 new: auto, bio, cen, ec, film, geo, gist, gra, graph, ics, ite, ki, mate, meter, mi, micro, mil, nic, ology, pho, phone, photo, phy, pol, ric, scop, tele, ther, y, zo. 34 tiles already have a part clip. 17 more have only a whole-word clip (cast, chip, mass, mat, me, path, port, speed, wave, crobe and the seven made-up bases); stage 2 decides if those serve. |
| Tap choices | 128 (2 for each real word) | Not written yet (stage 2). If every choice is a pool word or a word with a clip, 0. |
| Card words (orders, their choices, Intel, scout reports) | 295 different words | 27 that are not pool words: ask, away, beat, bounce, could, darts, give, glance, knights, lens, masts, moves, null, parked, photons, photos, plays, record, rest, rocks, runner, said, shows, spent, study, sums, wants |
| Phrases | 16, with 32 wrong choices | 48 |
| **Total** |  | **about 180, plus any new tap choices** |

## For the director to decide

0. **Scout reports and the waves.** `tools/power-plan/step9w8l2/waves_draft.json` did not exist after a 20 minute wait, so the six reports name no wave. Reports 1 and 6 say a null swarm (and glass knights) are "on the way"; put them before waves where that is true. Report 4 has a knight drop to one knee when a photon hits it, which is flavor. The glass knight's speed is not mentioned anywhere.

1. **The ch card.** The checker (`tools/phonics.py`) has no key for "ch says k", so technology, biotech, biochemist, chemist and every word like them fail both checkers. Two ways forward: (a) leave the card out of this level and carry "ch says k" to a later level; or (b) add a `ch_k` key to the analyzer at stage 2, then swap in technology for zoology, biotech for bionic and biochemist for biometric (chronometer is not in the dictionary, so it needs a sound entry too). The pool as written is (a). I would pick (b) only if the checker work is small, because section 33 of DESIGN.md promises this card.
2. **The Mirror Knight's shield.** The task note says the shield "soaks the first hits". The Studio engine's `shielded` flag halves every hit except zaps, beams, blasts and true damage, for the whole fight. The Intel text is written so it is true either way ("the plates and the shell make shots and darts weak"). Please confirm which one the level uses.
3. **"The photon mast".** spire fails the checker. "mast" is my pick; "the photon tower" also passes now, but no card has said "tower" since World 6.
4. **"The glass knight".** World 5 cards call the Obsidian Knight "the knight", so this one always carries "glass".
5. **The strong-beat card and the tile sounds** (decision 5). It adds one card that is never a lock. The other choice is to say nothing and let the whole-word clip teach it.
6. **Words that stretch far:** autobiography, microbiology and biodiversity have six beats; photoelectric has five. They are real middle school words and every beat is taught. Swap candidates that pass the checker if they are too much: telethon, automaker, micron, biographer, geographer.
7. **The level name on cards.** field fails the checker, so cards say "the null zone".

## Questions worth asking Mr. Scott (reading side)

1. **Science words his students already meet.** Which of these come up in their science, math and social studies classes this year: biology, geology, geography, geometry, ecology, perimeter, diameter, thermometer? Words they are meeting in class are the best ones to put on phrase cards.
2. **Six-beat words.** autobiography and microbiology are the longest words in the game so far. Would his students enjoy taking those apart, or would he want them held for the boss?
