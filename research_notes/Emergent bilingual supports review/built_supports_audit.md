# Built versus designed: emergent bilingual (Spanish L1) supports in Rift Runners

Method: read-only clone of `jimmaoscott-lang/rift-runners-studio` at commit `82d82d1` (Dec 6, 2026, the newest on Dec 7), plus the planning repo `/home/user/rift-runners`. Code and docs only. Nothing was built, played or listened to, so audio quality and on-screen layout are unverified. No web sources used.

Source link bases used below:
- STUDIO = https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/
- PLAN = https://github.com/jimmaoscott-lang/rift-runners/blob/main/

---

## 1. Which Spanish supports exist in code today

### Takeaway
All five toggles named in the design exist and are wired: Spanish meanings, Spanish L1 voice fit, Slow Blend, "Puente en español" rule tips, and Spanish captions, plus a one-tap preset and teacher-note counts. Everything is an English screen with a small Spanish line added under it; there is no Spanish interface mode, almost all Spanish audio is the Chromebook's computer voice, and every toggle defaults to off.

### Cited Findings

**Settings and entry points**
- Five boolean settings: `spanish` (meanings), `spanishL1Voice`, `slowBlendAudio`, `spanishRules`, `spanishCaptions`. All default to `false` in `DEFAULT_SETTINGS`. — [STUDIO src/lib/metrics.ts lines 300-308](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/metrics.ts)
- `EllSupportModal.tsx` ("Español / ELL Support") holds the five toggles and a "Full Spanish ELL Support" button (`toggleAll`) that sets all five on or off. The modal's own explanations are in English, with only short Spanish tags: "(Ajuste de voz)", "(Audio lento)", "(Significados)", "(Reglas en español)", "(Subtítulos)", "Soporte completo en español". — [STUDIO src/components/EllSupportModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/EllSupportModal.tsx)
- The modal opens from an "Español" button in the Rune Forge header, the title header, the cutscene header and Settings. — [STUDIO BUILD.md line 189](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md); [STUDIO src/components/RuneForgePanel.tsx lines 739-757](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)
- There is no first-launch language question, and no teacher lock on these toggles: the student can change any of them from the Forge. (Design said "default set by the student at first launch" and "a Teacher setting turns it off".) — [STUDIO src/lib/metrics.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/metrics.ts); [PLAN docs/DESIGN.md section 8 and 8.1](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)

**Spanish meanings (glosses) and cognates**
- `WORD_GLOSSES` in `src/data/ellSpanish.ts` has 313 entries. Each has `es` (Spanish gloss) and `enDef` (a one-sentence plain English definition). The type allows `esDef` (a Spanish definition) but 0 entries have one. — [STUDIO src/data/ellSpanish.ts lines 9-14, 288-602](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
- Coverage: the level lists in `src/data/level1.ts` hold 313 unique real words. 308 have a `WORD_GLOSSES` entry; the other 5 (bed, leg, set, beg, let) fall back to the `es` field on the word entry itself (cama, pierna, poner, rogar, dejar) with no English definition. So every real word shows some Spanish gloss. 5 gloss entries (frill, frost, men, ten, length) match no level word. (Counts from a script over the two files.) — [STUDIO src/data/level1.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts); [STUDIO src/data/ellSpanish.ts `getWordGloss`](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
- What the student sees (Rune Forge, only when `settings.spanish` is on and the word is real): a small cyan line under the word with a speaker icon, the Spanish gloss, the English text "(cognate)" when flagged, and an English link "Meaning" / "Hide". Tapping it speaks the gloss in Spanish and toggles the English definition box. The gloss is 12px text (`text-xs`), the definition 11px. — [STUDIO src/components/RuneForgePanel.tsx lines 923-966](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)
- 40 of the 313 entries are flagged `cognate: true`: block, bus, clip, club, fresh, gas, lab, map, much, pack, rich, rock, band, camp, lamp, ramp, cape, line, pine, note, code, zone, vote, cube, mule, fuse, use, tube, dune, theme, bank, tank, blank, class, chance, space, dance, prince, page, globe. — [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
- The cognate marker is only the English word "(cognate)". The designed "you already know this one" moment is not in the Studio code (no such string found). — [STUDIO src/components/RuneForgePanel.tsx line 950](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx); [PLAN docs/DESIGN.md section 8](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- Cognate flags that look wrong or weak (my reading; needs a Spanish speaker):
  - `dance: bailar` flagged cognate. "bailar" is not a cognate of dance; the cognate is "danza / danzar".
  - `chance: oportunidad` flagged cognate. The gloss shown is not a cognate (Latin American Spanish does use "chance", but the line shows "oportunidad (cognate)").
  - `much: mucho` flagged cognate. Similar look and meaning, but historically unrelated words (a look-alike, usable as a memory hook, not a true cognate).
  - `blank: en blanco`, `fresh: fresco / nuevo`, `pack: paquete / mochila`, `club: club / garrote`, `clip: clip / sujetador`, `fuse: fusible`, `globe: globo terráqueo`: the flag sits on a two-meaning gloss where only one half is the cognate, so "(cognate)" is ambiguous. "sujetador" also means bra in Spain.
  - In the level data (not the table) `pin: alfiler`, `mix: mezclar`, `chat: charlar` and `math: matemáticas` are flagged cognate. `getWordGloss` prefers the table, where those four are not flagged, so the wrong "alfiler (cognate)" does not display. The stale flags remain in `level1.ts`.
  - Likely cognates not flagged: throne / trono, rank / rango, lake / lago, troll / trol, math / matemáticas, vet / veterinario, price / precio, rule / regla, judge / juez, stage is not one. False-friend risks not noted anywhere: rude (rudo = rough), brave (bravo = fierce/angry in Mexico), large is not in the list. — [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts); [STUDIO src/data/level1.ts lines 790-805, 2949-2955, 4154](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts)
- Gloss style: 72 entries use "a / b" and about 25 later ones use "a o b" (two separators for the same job). Many give two unrelated senses with no context (for example `fan: ventilador / aficionado`, `match: fósforo o partido`, `left: izquierda o se fue`, `well: bien o pozo`), because the word appears alone with no sentence to pick the sense. — [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)

**Spanish audio**
- Gloss audio: `sound.speakWord(gloss.es, 'es')` looks the gloss text up in the word audio manifest's `es` map and otherwise calls `speakFallback(word, 'es-MX')`, which is the browser's built-in speech synthesis. — [STUDIO src/lib/audio.ts lines 574-600, 417-430](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/audio.ts)
- The word manifest has 1,102 English clips and 16 Spanish clips (alfiler, cavar, cierre, descarga, en forma, etiqueta, ganar, gas, golpe rápido, golpear, laboratorio, mapa, mezclar, rasgar, taxi, ventilador o aficionado). Four of those keys no longer match the table text (table has "gas / gasolina", "cierre / pasar rápido", "en forma / quedar bien", "ventilador / aficionado"), so about 12 of 313 glosses play a recorded Spanish clip and about 301 use the computer voice. — [STUDIO public/assets/audio/words/manifest.json](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/public/assets/audio/words/manifest.json)
- The UI manifest has 36 Spanish clips (forge, hero, hud, numbers, rule lines), but no caller in `src` passes `'es'` to `speakUI` (grep), so they appear unused. — [STUDIO public/assets/audio/ui/manifest.json](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/public/assets/audio/ui/manifest.json); [STUDIO src/lib/audio.ts line 750](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/audio.ts)
- "Puente en español" audio and the tutorial's Spanish speaker button both call `speakFallback(..., 'es-MX')` directly: computer voice only, and only if the Chromebook has a Spanish voice. — [STUDIO src/components/SoundRuleModal.tsx line 227](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/SoundRuleModal.tsx); [STUDIO src/components/SpotlightTutorial.tsx lines 446-462](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/SpotlightTutorial.tsx)
- Cutscene narration, battle narration, feedback lines and rule-card narration are English audio only; Spanish there is text only. — [STUDIO src/components/CutscenePlayer.tsx lines 375+](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/CutscenePlayer.tsx)

**"Puente en español" sound tips**
- `SPANISH_RULE_TIPS` has 51 keys, each with `labelEs`, `tipEs` (mouth placement) and `bridgeEs` (closest Spanish sound): a, e, i, o, u; sh, ch, th, wh, ck; bl, cl, fr, gr, sp, st, nd, mp; a_e, i_e, o_e, u_e, e_e; ng, nk, tch, floss; lp, ft, xt, sk_end, st_end; soft_c, soft_g, blend3, long_closed; br, cr, dr, tr, pr, gl, pl, sl, sm, sn, sw, sk, sc, fl, tw. Shown inside `SoundRuleModal` as a box headed "Puente en español: {label}" when `spanishRules` is on. — [STUDIO src/data/ellSpanish.ts lines 25-286](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts); [STUDIO src/components/SoundRuleModal.tsx lines 216-238](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/SoundRuleModal.tsx)
- Full text of the main tips (verbatim, tip then bridge):
  - a: "Abre la boca bien amplia y baja la lengua al frente, como entre la "a" y la "e" del español." / "Es más abierta que la "a" del español. Practica con "cat" y "map"."
  - e: "Abre la boca a la mitad con los labios relajados para una "e" rápida y clara." / "Se parece mucho a la "e" del español, pero un poco más corta, como en "red" y "pen"."
  - i: "Relaja los labios sin sonreír demasiado para lograr un sonido corto entre "i" y "e"." / "En español solo existe la "i" larga. Aquí es más relajada y rápida, como en "pig" y "sit"."
  - o: "Abre la mandíbula hacia abajo y lleva el sonido hacia atrás, parecido a una "a" profunda." / "En inglés americano la "o" corta suena cerca de una "a" abierta, como en "top" y "hot"."
  - u: "Mantén la boca y la lengua relajadas en el centro para un sonido breve y suave." / "Es distinta a la "u" del español; suena más suave y corta, como en "cup" y "sun"."
  - sh: "Redondea un poco los labios y deja salir un flujo de aire suave y continuo, como al pedir silencio." / "Sin golpear con la lengua al principio. Es un aire largo y liso, como en "ship" y "rush"."
  - ch: "Apoya la lengua arriba un instante y suéltala con un pequeño golpe de aire limpio." / "Igual que la "ch" del español en "chico" o "noche". Practica con "chip" y "much"."
  - th: "Coloca la punta de la lengua suavemente entre los dientes de arriba y deja pasar el aire." / "No bloquees el aire como en una "t" o "d"; deja que el aire pase por la lengua, como en "thin" o "this"."
  - wh: "Forma un círculo pequeño con los labios y desliza el sonido directo hacia la vocal." / "Suena como una "u" rápida antes de la vocal (similar a "hu" en "hueso"), como en "whip"."
  - ck: "Termina la palabra con un golpe rápido y seco desde la parte trasera de la lengua." / "Las dos letras juntas hacen un solo sonido /k/, como la "c" fuerte en "casa", al final de "lock"."
  - sp: "Empieza directo con una "s" limpia seguida de "p", sin poner una vocal "e" antes." / "En español decimos "especial", pero en inglés empieza directo en "s", como en "spin" y "spot"."
  - st: "Haz una "s" rápida y toca enseguida con la lengua para la "t", sin agregar "e" al principio." / "A diferencia de "estar" en español, aquí empieza directo con "s", como en "stop" y "step"."
  - nd: "Deja sonar la "n" al final de la vocal y cierra con una "d" clara." / "En inglés pronunciamos ambas letras al final de la sílaba, como en "hand" y "sand"."
  - mp: "Cierra los labios para la "m" y ábrelos con un toque rápido de "p" al terminar." / "Escucha el cierre completo de "m" seguido de "p" al final, como en "camp" y "lamp"."
  - a_e: "La "e" al final no suena, pero hace que la "a" diga su nombre en inglés: "ei"." / "Compara "cap" (a corta) con "cape" (a larga /ei/). Practica con "cake", "lake" y "tape"."
  - u_e: "La "e" al final es muda. La "u" dice su nombre en inglés, "iu", como en "cube", o dice "u", como en "rule"." / "Compara "cub" (u corta) con "cube" (u larga). Practica con "cute", "tube" y "rule"."
  - ng: "Deja que el sonido vibre en la parte de atrás de la boca y en la nariz. La "g" queda en silencio." / "Es la "n" de "banco" o "tengo", pero al final de la palabra. Compara "sin" con "sing" y "thin" con "thing"."
  - floss: "Las letras dobles se dicen una sola vez. Mantén el sonido final claro antes de parar." / "En inglés la "ll" suena como una "l" normal, sin la "y" de "calle". Practica con "hill", "well" y "still"."
  - soft_c: "Cuando la "c" está antes de "e", "i" o "y", suena como "s". No suena como "k"." / "Es la misma "c" de "cena" y "cine" en Latinoamérica: suena como "s". En "ice" y "face" suena igual."
  - soft_g: "Cuando la "g" está antes de "e", suena como la "j" de "jump". Las letras "dge" también suenan así." / "Cuidado: en español "ge" suena como en "gente". En inglés "ge" suena como la "ch" con voz, como en "page" y "edge"."
  - blend3: "Junta las tres consonantes sin vocales entre ellas. No agregues una "e" al principio." / "Di "strike", no "estrike". Lo mismo con "spring", "scratch" y "throne"."
  - sk_end: "Haz una "s" larga y cierra con una "k" seca." / "Pronuncia las dos letras al final de la palabra, como en "desk". En inglés no se agrega una "e" al final."
  - r-blends (fr, gr, br, cr, dr, tr, pr) all carry the same bridge idea: "...pero con la "r" suave del inglés sin vibrar...". s-blends (sl, sm, sn, sw, sk, sc) all say "No agregues una "e" antes de la palabra: di "slip", no "eslip"." — [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
- There is no tip keyed for b versus v, for z, for j/y, for h, or for final consonant voicing; tips exist only for patterns that have a Sound Rule card. — [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)

**Spanish captions (`spanishCaptions`)**
- Translated, shown as a smaller cyan line under the English:
  - Cutscene captions: `SPANISH_CUTSCENE_CAPTIONS` for W1 L1-5, W2 L1-5, W3 L1-5 and Basic Training (open, victory, defeat beats). — [STUDIO src/data/ellSpanish.ts lines 779-1062](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
  - Level 1 tutorial: 15 steps, each with an `es` line and a Spanish speaker button. — [STUDIO src/data/tutorial.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/tutorial.ts)
  - Defender names and descriptions for all 10 defender types, each with two specialties (`SPANISH_DEFENDERS`), on the quick bar, the loadout picker and the upgrade popover; 3 hero powers (`SPANISH_HERO_POWERS`) as hover tooltip text only. — [STUDIO src/App.tsx lines 1436-1470, 1790-1866](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/App.tsx); [STUDIO src/components/BattleHUD.tsx lines 290-300, 839-960](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/BattleHUD.tsx)
  - Creature intel cards: `esDoes` and `esBeats` for 18 creatures. — [STUDIO src/data/intel.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/intel.ts); [STUDIO src/components/RiftIntelModal.tsx lines 234-396](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RiftIntelModal.tsx)
  - A handful of inline lines: placement hint ("Colocando {torre} en terreno abierto / sobre el sendero"), target priority labels (Primero, Último, Fuerte, "Objetivo"), "Construye o mejora torres antes de la siguiente palabra.", victory prompts ("¡Grieta sellada!", "Continue · Continuar"), loadout hint, tutorial skip prompt, one Settings line. — [STUDIO src/App.tsx lines 1533-1540, 1795](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/App.tsx); [STUDIO src/components/BattleHUD.tsx lines 148-151, 1002-1074](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/BattleHUD.tsx)
- English only (no Spanish found by search of the components): title screen and world/level select (apart from the "Español" button), the Settings modal (apart from one line), the ELL menu's explanations, Rune Forge buttons and labels (SAY IT, Forge, Slow, Meaning/Hide, "(cognate)"), all Forge feedback and miss coaching ("Clean read.", "Second try, and it landed.", "Look at the ..., then try again."), the English body of every Sound Rule card, the Quick Voice Check modal, HUD wave text, Rift Lock labels, the Results screen, the Level Report, the Basic Training placement report, and all narration audio. — [STUDIO src/components/RuneForgePanel.tsx lines 355-445, 559](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx); [STUDIO src/components/ResultsScreen.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/ResultsScreen.tsx); [STUDIO src/components/TitleScreen.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/TitleScreen.tsx)

**Teacher reporting**
- `buildAccommodationSnapshot` in `metrics.ts` records which ELL supports were on ("Spanish L1 Voice Fit", "Slow Blend Audio", "Spanish Meanings & Glosses", "Bilingual Sound Rules", "Dual-Language Captions") on every battle record, plus three use counts: `slowBlendUsed`, `meaningTapped`, `voiceFitMatches`. The copyable teacher note prints "ELL supports active: ..." and "Slow Blend: n", "Spanish meanings tapped: n", "Voice-fit matches: n". The Results screen shows the same. — [STUDIO src/lib/metrics.ts lines 340-445](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/metrics.ts); [STUDIO src/components/ResultsScreen.tsx lines 113-136, 415-442](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/ResultsScreen.tsx)
- `voiceFitMatches` is not Spanish-specific: `scoreAzureWord` sets `usedProfile: Boolean(activeProfile || usedSpanishL1)`, so personal voice profiles and Spanish L1 fits land in one count. No count exists for which swap was accepted (sh/ch versus b/v and so on). — [STUDIO src/lib/speech.ts lines 1723-1790](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- `LevelReportOverlay.tsx` has no ELL-specific content (it only passes `spanishCaptions` through to a child). — [STUDIO src/components/LevelReportOverlay.tsx lines 47, 542](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/LevelReportOverlay.tsx)

### Inferences
- "Share of student-facing strings translated": not measured exactly. By screen, Spanish covers the story captions, the tutorial, tower and creature cards and the sound tips; it does not cover the reading feedback loop itself (what the game says after a miss), the results, or any menu. A student who cannot read English gets Spanish help on game mechanics and on mouth placement, and none on corrective feedback.
- The support model is "English first with a Spanish subtitle", which fits an English decoding game, but the size of the Spanish text (9 to 12 px in many places) is far smaller than the reading-font rule used for English words.
- Because all toggles default to off and no language question is asked, a Spanish-speaking student gets nothing unless a teacher or the student finds the Español button.

### Gaps
- Could not hear any audio; whether Chromebooks in the classroom have an `es-MX` synthesis voice is unknown. Without one, Spanish audio is silent or wrong-accented.
- Did not run the build; visibility and legibility of Spanish lines at 1366 x 768 are unverified.
- The search for inline Spanish used the caption flag and accented characters; an unaccented Spanish line outside those sites could have been missed.

---

## 2. How the Spanish L1 voice fit works in speech scoring

### Takeaway
The fit is a set of fixed exceptions inside `scoreAzureWord`: five swap families (short i as /i/, sh/ch both ways, th as t/s/f or d/z/t, b/v both ways, weak s in s-blends plus an "e + word" transcript) are accepted outright whenever the toggle is on, in every level. The designed "tap check" for levels where the swap is the target sound is not built, so in the sh/ch level a Spanish L1 student passes "chip" for "ship" in speak mode.

### Cited Findings
- **When it is on:** `App.tsx` calls `speech.setSpanishL1Mode(Boolean(settings.spanishL1Voice))`; the flag is also kept in localStorage key `rift_runners_spanish_l1_v1`. It is independent of the Spanish meanings toggle. Default off. Applies to real words and runes, all levels, and the Settings mic tester. — [STUDIO src/App.tsx lines 398-399](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/App.tsx); [STUDIO src/lib/speech.ts lines 268-292](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **Short i heard as /i/ ("sheep" for "ship"):** when the wanted vowel is /ɪ/, /i/ is added to the accepted list. `spanishShortIOK` is true when Azure's top heard vowel is /i/, or its second guess is /i/ with score 48 or more. That alone makes the vowel pass. — [STUDIO src/lib/speech.ts lines 855-876, 919-930](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **sh / ch:** when the expected sound is /tʃ/ and Azure's top heard consonant is /ʃ/, or the reverse, the read is "accommodated" and that consonant's score is raised to at least 78. No threshold on how confident Azure is. — [STUDIO src/lib/speech.ts lines 985-1022](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **th:** unvoiced /θ/ accepted when the top heard sound is t, s or f; voiced /ð/ accepted when it is d, z or t. Score raised to 78. — [STUDIO src/lib/speech.ts lines 1040-1084](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **b / v:** expected v heard as b or β, or expected b heard as v or β: accepted, score raised to 78. — [STUDIO src/lib/speech.ts lines 1214-1222](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **e before s-blends:** two parts. (a) Phoneme level: for a word starting s + p, t, k, c, l, m, n or w, if the first /s/ scored 24 to 71 and s is Azure's first or second guess, the score is raised to 72. (b) Transcript level: `matchesSpanishSBlendEpenthesis` passes the word when Chrome or Azure text contains "e" + the word ("estop") or "e"/"eh" followed by the word. Used in both the Chrome path and the Azure path. — [STUDIO src/lib/speech.ts lines 296-310, 1223-1229, 2313-2317, 2456-2458](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- **Clear-wrong-consonant rule:** the general rule fails a word when Azure's first guess for a consonant is a different sound at 85 or more and the right sound is under 60. Sounds counted as the same for everyone: z/s and dʒ/tʃ (j/ch). Added in Spanish L1 mode: v/b and ð/d. /ʃ/ and /tʃ/ are skipped by this rule entirely. — [STUDIO src/lib/speech.ts lines 1657-1674](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts); [STUDIO BUILD.md line 42](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md)
- **Whole-word effect:** `wordPass` is true automatically when `usedSpanishL1` is set, so the overall Azure word accuracy floor is waived for that read. Vowel and other-consonant checks still run. The result note carries "[Spanish L1 fit]"; the student sees "Clean read (matched your voice profile)." in English. — [STUDIO src/lib/speech.ts lines 1675-1682, 1776-1786](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts); [STUDIO src/components/RuneForgePanel.tsx lines 425-445](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)
- **Tap check on the target sound: not found in the Studio code.** No function, state or string for a two-choice check after a detected swap (searched speech.ts, RuneForgePanel.tsx, App.tsx, metrics.ts for tap check, contrast check and related names). The sh/ch acceptance has no exception for levels whose pattern is sh or ch. The design requires it: "speech that shows the swap is neither a miss nor an automatic pass. The game shows two tap choices (ship / chip)". — [STUDIO src/lib/speech.ts lines 985-1022](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts); [PLAN docs/DESIGN.md section 8.1](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- **A second, per-student route exists:** after a miss, `QuickVoiceCheckModal` can save a sound-level "voice fit" (`saveSpeechAccommodation`, `allowContrastOverlap`) or a word-level override; its text names "accents (such as Spanish ch/sh transfer)". This works with the Spanish toggle off. — [STUDIO src/components/QuickVoiceCheckModal.tsx line 826](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/QuickVoiceCheckModal.tsx); [STUDIO BUILD.md line 185](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md)
- **Not covered by any Spanish L1 code** (nothing found for these):
  - Final consonant cluster reduction ("han" for hand, "des" for desk). Only a general rule for all students: if only the final consonant scores low, it passes when a neighbor sound is in Azure's top 3 (`SOFT_FINAL_NEIGHBORS`, for example t/d, p/b, n/m/ŋ/d) and the score is 4 or more. That gives partial cover for final devoicing of d and b, for everyone.
  - Final devoicing beyond that general rule (g to k, v to f); final m to n as an L1 item.
  - z as s is accepted, but for every student (general rule), so it is not logged as an L1 fit.
  - j heard as ch is accepted for every student; j or y confusion (yes/jess) is not handled.
  - Short u (/ʌ/), schwa, English r, h as /x/, w as gw.
  - Vowel pairs: short a heard as /ɑ/ or short o (and the reverse), short e heard as /i/ or /eɪ/, short i heard as /ɛ/ (only a general "relaxed short i" rule: top guess ɛ/ə with ɪ a close second at 35 or more), long vowels said as pure Spanish vowels (/e/ for a_e, /o/ for o_e).
  - Silent e said aloud ("ca-pe"): not an L1 rule; the VCe check instead fails a read when Azure transcribes the short-vowel word. — [STUDIO src/lib/speech.ts lines 424-475, 876-930, 1630-1674](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts)
- Design intent behind the split: "the vowel is the skill being checked, so it gets the strict check and the consonants get a lenient one, so an accent never fails a correct read." — [PLAN docs/DESIGN.md section 6, Azure scoring](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)

### Inferences
- In World 2 Level 1 (sh and ch are the lock patterns) with the fit on, speak mode cannot tell whether a student decoded sh or ch. The tap choices still carry that contrast (section 3), but only for students using tap mode.
- Short i as /i/ is accepted without limit, yet short i versus short e (named in the design as the hardest pair) gets no L1 handling, so a Spanish speaker's "set" for "sit" is a normal miss while "seat" for "sit" passes.
- The fit is all-or-nothing per toggle, with no per-sound switches and no record of which swap fired, so a teacher cannot see which sounds a student is leaning on it for.

### Gaps
- Not tested with real audio; how often Azure's top guess actually shows these swaps for Spanish-accented teens is unknown. The planning docs say headless tests cannot reach the mic or the speech worker.
- I read the consonant and vowel paths that mention Spanish, not all 2,660 lines of `speech.ts`; a general leniency elsewhere could cover an item listed as "not covered".

---

## 3. How tap mode wrong-answer choices are built for Spanish speakers

### Takeaway
Tap choices are fixed data: each word carries two hand-written `options`, the same for every student whatever the Spanish settings. Spanish swap choices exist in three built levels (sh/ch in W2-L1 and W2-L5, th as t/d in W2-L2 and W2-L5, and the "18 swap sets" in W3-L4); they are absent from the s-blend level and from W3-L5.

### Cited Findings
- Each `WordEntry` has `options: [a, b]`; there is no code that builds or swaps choices based on `spanish` or `spanishL1Voice`. — [STUDIO src/data/level1.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts)
- The "18 Spanish swap sets" are the W3-L4 (Mistveil Gorge) sets in the word plan: sh/ch 5 (match: mash; catch: cash; pitch: pish; patch: pash; ditch: dish), b/v 3 (bank: vank; blank: vlank; blink: vlink), short i/short e 5 (pitch: petch; ditch: detch; stitch: stetch; still: stell; well: will), short a/short o 5 (long: lang; song: sang; hang: hong; fang: fong; thank: thonk). Format is "word: choice that shows the swap, far choice". — [PLAN docs/WORD-PLAN.md lines 65-70](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md)
- Session log: "the 18 swap sets are all kept in the tap choices; pitch carries sh/ch and ditch carries short i/e, since a word has only two choices." — [PLAN docs/SESSION-LOG.md line 212](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SESSION-LOG.md)
- Found in the Studio W3-L4 data by script: b/v 3 (bank:vank, blank:vlank, blink:vlink); tch as sh on 10 real words (match:mash, catch:cash, pitch:pish, patch:pash, hatch:hash, fetch:fesh, notch:nosh, latch:lash, clutch:clush, batch:bash) and 6 runes; 8 short i/e one-letter contrasts; 7 short a/o contrasts. — [STUDIO src/data/level1.ts lines 5201-5300](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts)
- Earlier levels (script counts of choices that differ from the word by exactly one Spanish-swap feature):
  - W1 (short vowels): choices are vowel contrasts. Level 1: mostly a/u. Level 2: a/o 7, o/u 6. Level 3: short i/e on 14 of 20 real words and 8 of 9 runes. No consonant swaps.
  - W2-L1 (sh, ch): ship:chip, shop:chop, shin:chin, chip:ship, chop:shop, chin:shin (6 of 20 real words) and all 10 runes (shab:chab and so on).
  - W2-L2 (th, wh, ck): thin:tin, path:pat, bath:bat, math:mat, then:ten, then:den, plus runes thab:tab, thip:tip.
  - W2-L3 (l and r blends) and W2-L4 (sp, st, nd, mp): 0 b/v choices and 0 "e + s-blend" choices (no "estop"-type choice, which would not be a pronounceable tap choice anyway); W2-L4 has no cluster-reduction pair flagged by my script beyond what its authors chose (for example band: bad, camp: cap, which do test the final blend).
  - W2-L5: ship:chip, shop:chop, thin:tin, this:dis, path:pat/pad, math:mat/mad.
  - W3-L1 to L3 (silent e): choices are short versus long vowel (cape: cap), no Spanish swap choices.
  - W3-L5 (soft c, soft g, three-letter blends): the planned sets (chance: shance; stretch: stresh; bridge: vridge; badge: vadge; bolt: volt; brave: vrave; bridge: bredge; edge: idge ...) are not in the Studio data. `chance` has options chant, chin. Only globe:glove is a b/v pair. — [STUDIO src/data/level1.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/level1.ts); [PLAN docs/WORD-PLAN.md lines 88-94](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md)
- A planning log entry for a later word-list prompt says: "Left out on purpose: the Spanish swap tap sets in WORD-PLAN.md (the Studio has no place for them yet)". — [PLAN docs/SESSION-LOG.md line 142](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SESSION-LOG.md)
- Design for the World 3 boss level (not built in the Studio at this commit; no boss word list exists there): "Spanish swap sets are the choices for five words (chose, vote, broke, brave, blaze)... A student on Spanish L1 mode passes bote for vote in speak mode by design (b and v count as the same there), and the tap choice is where the swap shows." — [PLAN docs/DESIGN.md section 16](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- Tap choices are heard, not only read: the older design note says computer voices blur close vowels and "pin" and "pen" merge on the Gulf Coast, so wrong choices use far-apart vowels and never pair short i and short e before m or n. — [PLAN docs/DESIGN.md section 6, tap mode sound choices](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md); [PLAN docs/WORD-PLAN.md line 12](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md)

### Inferences
- The swap choices test perception and decoding of the contrast for all students, which is the stated design ("the tap choice is where the swap shows"). It only does that job for a student in tap mode; a speak-mode student with the fit on never meets them.
- Spanish-contrast distractors are uneven across levels: strong for sh/ch and th, present for b/v in one level, absent where b or v words appear elsewhere.

### Gaps
- My script flags only one-feature swaps; a human review of every option pair was not done.
- I did not confirm which prompt the "left out on purpose" log line refers to (likely the W3-L5 list).

---

## 4. Designed but not built, and built but not designed

### Takeaway
Most of section 8.1 is built. The missing pieces are the tap check, automatic turn-on with a teacher off-switch, picture support, a real Spanish interface toggle, recorded Spanish audio, the cognate "you already know this one" moment, targeted sound practice, and the human review. The Studio added two things the design does not list: plain English definitions on tap and the Spanish "made-up word" label on runes.

### Cited Findings
Designed in `docs/DESIGN.md` section 8 / 8.1, status in Studio code:

| Design item | Status at 82d82d1 |
|---|---|
| Spanish toggle for instructions, menus, story text, glossary; set at first launch | Partly. Captions under English for story, tutorial and cards. Menus, settings, results and feedback are English only. No first-launch choice. |
| Every word heard in English; glossary heard in Spanish | Built, but Spanish is the computer voice for about 301 of 313 glosses. |
| Picture support for concrete words | Not built. No word images in the Forge. |
| Cognate highlight with "you already know this one" | Partly. "(cognate)" text only, in English. |
| Targeted sound practice (short i/e, a/o, sh/ch, v/b, final clusters, silent e) | Not built as practice. Covered only through rule-card tips and tap choices. |
| Forgiving speech recognition; tap always available | Built (voice fit; tap mode). |
| Oral vocabulary support: short meanings | Built as `enDef`, English only. |
| 8.1 Spanish L1 voice fit (sh/ch, v/b, th, e + s-blend) | Built, plus short i as /i/ (in the Studio, not in the design list). |
| 8.1 "Turns on automatically when the student picks Spanish; a Teacher setting turns it off" | Not built. Separate student-reachable toggle, default off. |
| 8.1 "Uses of the fit are logged apart from decoding scores" | Partly. Counted in `voiceFitMatches`, mixed with personal voice profile matches. |
| 8.1 Tap check on the sound being taught | Not built. |
| 8.1 Bilingual sound tips with Spanish audio | Built; audio is the computer voice. |
| 8.1 Spanish captions everywhere a student reads instructions | Mostly built for the listed places (tutorial, defender and creature cards, hero powers as tooltips, placement hints, upgrade popups). |
| 8.1 One-tap ELL preset | Built. |
| 8.1 Teacher note lists supports and use counts (meanings, fit matches, tap checks, Slow Blend) | Built except tap checks. |
| 8.1 Slow Blend | Built (`slowBlendAudio`). |
| 8.1 Spanish review by a Spanish-speaking colleague or student | No record found (section 5). |

— [PLAN docs/DESIGN.md lines 482-502](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md); [STUDIO src/components/EllSupportModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/EllSupportModal.tsx); [STUDIO src/lib/speech.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/speech.ts); [STUDIO src/lib/metrics.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/lib/metrics.ts)

- In the code but not in DESIGN section 8: the tap-for-"Meaning" English definition; the rune label "Runa mágica · palabra inventada"; short i as /i/ in the fit; the per-student Quick Voice Check fits; the `esDef` field (unused); ð/d and v/b in the clear-wrong-consonant rule (that one is recorded in the Studio BUILD.md decisions list). — [STUDIO src/components/RuneForgePanel.tsx lines 923-966](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx); [STUDIO BUILD.md lines 42, 185-195](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md)
- Section 8.1 was written for the old build ("build after the mic fix, about 2 Sonnet sessions") and its review rule points at `game/data/strings.json`, the frozen old build, not at the Studio's `ellSpanish.ts`. — [PLAN docs/DESIGN.md line 493, 502](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- The design's skill sequence does order World 1 with Spanish speakers in mind: "Level 2 adds short o (a/o is a hard pair for Spanish speakers). Level 3 adds short e (i/e is the hardest pair)." — [PLAN docs/DESIGN.md line 131](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- The Studio BUILD.md "Mr. Scott's decisions" list contains one Spanish item (the b/v and d/th same-sound rule, Nov 30). The planning `AI-STUDIO.md` decisions list and `CHECKLIST.md` have no open EB item apart from the W3-L4 Spanish tips already done (S-101). — [STUDIO BUILD.md line 42](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md); [PLAN CHECKLIST.md line 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md)

### Inferences
- The tap check is the one reading-instruction safeguard in 8.1, and it is the piece missing. Without it the fit trades accuracy of the decoding record for fairness on accent in exactly the levels that teach sh/ch and th.
- No open checklist item tracks the unbuilt EB pieces, so they are at risk of being forgotten.

### Gaps
- I did not read the full prompt archive, so a cancelled or pending prompt for the tap check may exist; a search of the planning docs for "tap check" found only the design text and one archived log line saying it was designed.

---

## 5. Has a Spanish speaker reviewed the Spanish?

### Takeaway
No record of any human Spanish-speaker review exists in either repo. Every mention says a review is needed or that the file is laid out to make one easy.

### Cited Findings
- Design rule: "Mr. Scott does not speak Spanish, and AI-drafted Spanish can be off... A Spanish-speaking colleague or student reviews the Spanish lines ... before students see them." — [PLAN docs/DESIGN.md line 502](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- Studio BUILD.md: all Spanish lives in one file "for easy review by native Spanish speakers". Studio session log: placed in one file "so a native Spanish-speaking colleague can review or refine all text in one place." Neither says a review happened. — [STUDIO BUILD.md line 189](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/BUILD.md); [STUDIO docs/SESSION-LOG.md line 1193](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/docs/SESSION-LOG.md)
- Planning archive, repeated across at least six old-build sessions: "New Spanish lines need a Spanish speaker's check." Also "Spanish text from AI Studio is a draft until a Spanish speaker reviews it." — [PLAN docs/archive/SESSION-LOG-ARCHIVE.md lines 799-1278](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/SESSION-LOG-ARCHIVE.md); [PLAN docs/archive/WORK-ORDERS.md line 12](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/WORK-ORDERS.md)
- Not all Spanish is in the "single reviewable file": tutorial lines are in `src/data/tutorial.ts`, creature cards in `src/data/intel.ts`, 5 fallback glosses in `level1.ts`, and about ten inline strings in `App.tsx`, `BattleHUD.tsx`, `RuneForgePanel.tsx`, `RiftIntelModal.tsx`, `SettingsModal.tsx`, `SpotlightTutorial.tsx`. — [STUDIO src/data/tutorial.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/tutorial.ts); [STUDIO src/data/intel.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/intel.ts)

### Inferences
- All Spanish in the Studio build is AI-drafted (Gemini, with later lines specified by Claude in prompts such as S-101) and unreviewed by a person.

### Gaps
- A review could have happened offline without being logged; Mr. Scott would have to confirm.

---

## 6. Meaning, vocabulary, oral language and comprehension; how runes are explained

### Takeaway
Meaning support is a one-line Spanish gloss plus an optional one-sentence English definition, for single words out of context. There are no pictures, no example sentences, no Spanish definitions, no oral language tasks and no comprehension work in the Studio build. Runes get a five-word Spanish label and nothing else.

### Cited Findings
- Per-word data is `es`, `enDef`, optional unused `esDef`, optional `cognate`. No image, sentence, part of speech or audio-definition field. Sample definitions: bus "A large vehicle that carries many passengers."; chin "The bottom front part of your face below your mouth."; grit "Tough courage and persistence, or tiny grains of stone." — [STUDIO src/data/ellSpanish.ts lines 9-14, 288+](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts)
- The English definition is shown as text only; the tap speaks the Spanish gloss, not the definition. — [STUDIO src/components/RuneForgePanel.tsx lines 934-962](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)
- No picture support in the Forge (no image element tied to the word; design item "Picture support for concrete words where possible" is unbuilt). — [STUDIO src/components/RuneForgePanel.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx); [PLAN docs/DESIGN.md line 486](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)
- Runes: with `settings.spanish` on, a rune shows "Runa mágica · palabra inventada" under it. No gloss, and no explanation of why made-up words are being read. The English tutorial and rule cards do not add a Spanish explanation of runes (no other Spanish string mentions runes as invented words; cutscene captions use "Forja de Runas" as a place name). — [STUDIO src/components/RuneForgePanel.tsx lines 923-927](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)
- Comprehension: the planning design has a "Comprehension strand (added Nov 21)" (section 5.3) and the Rift Seal passage read for boss levels from World 3. The Studio has no boss/Seal passage or comprehension component at this commit (no such component file; W3 ends at W3-L5 word lists). — [PLAN docs/DESIGN.md sections 5.3 and 7](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md); [STUDIO src/components](https://github.com/jimmaoscott-lang/rift-runners-studio/tree/82d82d1/src/components)
- Creature intel cards are the only connected English text a student reads (short decodable-leaning sentences, tap-a-word audio, Spanish under them). They are about game play, with no questions. — [STUDIO src/data/intel.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/intel.ts); [STUDIO src/components/RiftIntelModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RiftIntelModal.tsx)
- Meaning use is optional and unrewarded: the gloss tap only increments `meaningTapped`; it does not affect crystals or locks. — [STUDIO src/components/RuneForgePanel.tsx line 937](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/RuneForgePanel.tsx)

### Inferences
- Some glossed words are low-frequency or British for U.S. teens learning English (chap, chum, frock, stag, whim, jut, blot, hem, grub), chosen for decodability. For an emergent bilingual student they are close to nonsense words unless meaning is taught, and the gloss is the only teaching.
- A student could decode every word in a level and attach meaning to none of them; the game does not check or require meaning.

### Gaps
- I did not read the planning repo's section 5.3 in full, so what comprehension work is planned for later worlds is not summarized here.

---

## 7. Sample Spanish lines (verbatim) and quality flags

### Takeaway
The Spanish is grammatical, neutral Latin American with several Mexican choices, uses "tú", and reads as teen-appropriate. The main problems are consistency (three different renderings of the same game terms, English tower names mixed in), a few wrong or doubtful cognate flags, one developer string in a student caption, and masculine-only address.

### Cited Findings
Samples (file in brackets):

1. "Runa mágica · palabra inventada" [RuneForgePanel.tsx]. Flag: "mágica" may read young for teens; no explanation of purpose.
2. Gloss: "chap: tipo / muchacho" [ellSpanish.ts]. Flag: British word.
3. Gloss: "kite: cometa / papalote" [ellSpanish.ts]. Good: gives the Mexican word.
4. Gloss: "mop: trapeador"; "tug: tirar / jalar"; "grass: pasto"; "pen: pluma / bolígrafo" [ellSpanish.ts]. Good Mexican / Latin American usage.
5. Gloss: "match: fósforo o partido" [ellSpanish.ts]. Flag: Mexico says "cerillo"; two senses with no context.
6. Gloss: "jet: avión de reacción" [ellSpanish.ts]. Flag: Spain-leaning; "jet" is common in Latin America.
7. Gloss: "sink: hundirse" [ellSpanish.ts]. Flag: leaves out the everyday noun (lavabo / fregadero).
8. Gloss: "dance: bailar (cognate)" and "chance: oportunidad (cognate)" [ellSpanish.ts]. Flag: gloss shown is not the cognate.
9. Gloss: "clip: clip / sujetador (cognate)" [ellSpanish.ts]. Flag: "sujetador" is unnatural here and means bra in Spain.
10. Gloss: "when: cuándo"; "which: cuál" [ellSpanish.ts]. Flag: accented forms are the question words only.
11. Gloss: "dude: tipo"; "cute: lindo"; "rude: grosero" [ellSpanish.ts]. Fine, neutral.
12. Tip (i): "En español solo existe la "i" larga. Aquí es más relajada y rápida, como en "pig" y "sit"." [ellSpanish.ts]. Flag: Spanish has no long/short vowel contrast, so "i larga" is loose; usable as a student-level explanation.
13. Tip (u): "Es distinta a la "u" del español; suena más suave y corta, como en "cup" y "sun"." [ellSpanish.ts]. Flag: vague; gives no Spanish anchor (the nearest is a short relaxed "a").
14. Tip (th): "No bloquees el aire como en una "t" o "d"; deja que el aire pase por la lengua, como en "thin" o "this"." [ellSpanish.ts]. Flag: treats voiced and unvoiced th as one; misses the easy bridge that the "d" in "nada" is close to the th in "this".
15. Tip (soft_g): "Cuando la "g" está antes de "e", suena como la "j" de "jump"." / "...suena como la "ch" con voz, como en "page" y "edge"." [ellSpanish.ts]. Flag: explains an English sound with an English word the student may misread with Spanish "j"; the bridge line is better.
16. Tip (sp): "En español decimos "especial", pero en inglés empieza directo en "s", como en "spin" y "spot"." [ellSpanish.ts]. Good, clear contrastive tip.
17. Tip (floss): "En inglés la "ll" suena como una "l" normal, sin la "y" de "calle"." [ellSpanish.ts]. Good.
18. Tutorial: "Bienvenido, Runner. Las criaturas salen de la grieta justo aquí." [tutorial.ts]. Flag: "Runner" left in English here, "Corredor" in cutscenes ("Gran trabajo, Corredor."); masculine only.
19. Tutorial: "Presiona Say It y lee la palabra en voz alta. O toca cada sonido y luego presiona Forge." [tutorial.ts]. Fine; keeps English button names on purpose.
20. Tutorial: "Lee bien las palabras para llenar los Candados de la Grieta. Los candados llenos abren la ola final." [tutorial.ts]. Flag: Rift Locks are "Candados de la Grieta" here and "Sellos de Grieta" in cutscenes; final wave is "ola final" here and "Oleada Final" in cutscenes.
21. Cutscene: "Llena los dos Sellos de Grieta a la izquierda con lecturas claras de "a" e "i" cortas." [ellSpanish.ts]. Fine apart from the term mismatch.
22. Cutscene: "Puedes cargar un video final en cualquier momento usando Load MP4." [ellSpanish.ts, l05-vic-v1-2]. Flag: developer instruction in a student caption.
23. Cutscene: "Usa el botón Loadout para elegir tus 6 defensores y sella los dígrafos "th", "wh" y "-ck"." [ellSpanish.ts]. Flag: "dígrafos" is teacher vocabulary; acceptable but worth a check.
24. Cutscene (W3): "Las criaturas del rift cruzaron el paso. Reagrúpate e inténtalo de nuevo." [ellSpanish.ts]. Flag: "rift" untranslated here, "grieta" everywhere else.
25. Defender: "Gólem Sísmico: Cada golpe golpea a todas las criaturas que sostiene." [ellSpanish.ts]. Flag: clumsy repetition ("golpe golpea"); "sostiene" is odd for "is holding back".
26. Defender: "Gólem de Piedra: Se para en el camino y detiene enemigos. Se reconstruye si cae." [ellSpanish.ts]. Fine in Mexican usage ("pararse" = stand).
27. Intel card: "Vuela sobre el camino. Los Spike Pits y los Golems no lo alcanzan." [intel.ts]. Flag: intel cards keep English tower and creature names (Spike Pits, Ember Cannons, Wisps, "The Thornking gobierna el bosque") while the tower cards call them "Fosos de Púas", "Cañón de Brasas". A student sees two names for the same thing.
28. Inline: "Tu victoria y tus estrellas ya están guardadas. Sella la grieta para terminar o ..." [BattleHUD.tsx]. Fine.
29. ELL menu: "Soporte completo en español" [EllSupportModal.tsx]. Flag: "soporte" for support is an anglicism common in tech; "apoyo" is more natural.

— [STUDIO src/data/ellSpanish.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/ellSpanish.ts); [STUDIO src/data/tutorial.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/tutorial.ts); [STUDIO src/data/intel.ts](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/data/intel.ts); [STUDIO src/components/BattleHUD.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/BattleHUD.tsx); [STUDIO src/components/EllSupportModal.tsx](https://github.com/jimmaoscott-lang/rift-runners-studio/blob/82d82d1/src/components/EllSupportModal.tsx)

### Inferences
- Nothing in the samples looks childish or offensive. Vocabulary in the tower and story captions is fairly advanced Spanish ("desfiladero", "viaducto", "ráfagas súbitas", "ralentiza", "alquitrán"), which assumes the student reads Spanish well; students with interrupted schooling or limited Spanish literacy may not, and most of that text has no Spanish audio except by computer voice.
- The term mismatches come from the Spanish being written in separate batches across four files.

### Gaps
- These flags are an AI reading, not a native speaker's review. Regional judgments (Mexican versus other Latin American usage) should be confirmed by a person from the students' community.
- I sampled the 313 glosses rather than judging each one.
