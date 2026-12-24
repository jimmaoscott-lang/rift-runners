# World 5 scout reports: their own questions (S-297, Dec 19)

Mr. Scott found (Dec 18) that every scout report asked "What will come first?" and most opened with "First up is...", so students hunted for the word after "first". World 6 already asks its own questions (S-292, DESIGN.md section 27). This page rewrites all 25 World 5 reports the same way. Source of the code: `tools/studio-tests/w5scout/reports.py`; prewritten code `studio-code/S-297`.

World 5 asks detail questions of four kinds: what comes first, what comes last, which one will not come in this wave, and which one does an action named in the report ("What will charge out?"). No two reports in a row ask the same kind, and the three cards a student sees in one battle (before Waves 3, 5 and 7) ask three different kinds. The text never says "first" or "last" and never opens with the answer; "start", "lead", "at the back" and "at the end" show up in reports of every kind, so no single cue word gives the answer away. Every report follows its wave (main and Easy lists). Wave 2, 4 and 6 reports are written for a later card schedule; students see the Wave 3, 5 and 7 ones.

Reading check: 0 flags, 56 distinct words, every one already has a clip (`tools/word_plan/check_passages.py`). Spanish lines for the questions are in the table.

## Lava Steps (W5-L2)

<!-- check: w5-l2 -->
> Wave 2. The slug and the quick beast will start this wave. The imp and the drake come next. Then the brute will stomp in, and the mite herd is at the back.
> Wave 3. The mite herd will rush out to start this wave. The drake, the quick beast and the brute come next. The float beast and the imp are at the back.
> Wave 4. The drake will lead this wave. Then come the slug, the mite herd, the float beast, the quick beast and the brute. The imp flock is at the back.
> Wave 5. The slug will start this wave, with the brute and the drake close by. The mite herd will rush in next. The float beast, the imp and the quick beast are at the back.
> Wave 6. The slug will be at the back of this wave. The imp flock will lead it, and the drake, the mite herd, the float beast, the quick beast and the brute come next.
> Wave 7. The drake will burst out to start this wave! The mite herd, the brute, the slug, the float beast and the quick beast come next. At the back will be the imp flock.
> What will stomp in?
> What will not come in this wave?
> What will come last?
> What will rush in?
> What will come first?
<!-- end check -->

| Before wave | Kind | Question | Spanish | Right | Wrong choices |
|---|---|---|---|---|---|
| 2 | action | What will stomp in? | ¿Qué va a entrar pisando fuerte? | brute | slug, drake |
| 3 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | slug | drake, imp |
| 4 | last | What will come last? | ¿Qué va a venir al final? | imp | drake, mite |
| 5 | action | What will rush in? | ¿Qué va a entrar corriendo? | mite | slug, drake |
| 6 | first | What will come first? | ¿Qué va a venir primero? | imp | drake, slug |
| 7 | last | What will come last? | ¿Qué va a venir al final? | imp | mite, brute |

## Obsidian Hall (W5-L3)

<!-- check: w5-l3 -->
> Wave 2. A new beast, the shade, will be at the back of this wave. The imp flock will lead it. The drake, the mite herd and the knight come next.
> Wave 3. The shade will slip out to start this wave. The knight, the slug, the imp and the drake come next. The mite herd is at the back.
> Wave 4. To start this wave, the knight will march out. Then come the slug, the shade, the mite herd, the drake and the imp.
> Wave 5. The mite herd will rush out to start this wave. The knight and the shade come next. The drake, the slug and the imp are at the back.
> Wave 6. The mite herd will be at the back of this wave. The drake will lead it, and the shade, the knight, the imp and the slug come next.
> Wave 7. The knight will march out to start this wave. The shade will slip in next. Then the drake will soar in, and the mite herd, the slug and the imp are at the back.
> What will come first?
> What will come last?
> What will march out?
> What will not come in this wave?
> What will soar in?
<!-- end check -->

| Before wave | Kind | Question | Spanish | Right | Wrong choices |
|---|---|---|---|---|---|
| 2 | first | What will come first? | ¿Qué va a venir primero? | imp | drake, knight |
| 3 | last | What will come last? | ¿Qué va a venir al final? | mite | knight, imp |
| 4 | action | What will march out? | ¿Qué va a salir marchando? | knight | slug, shade |
| 5 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | brute | knight, drake |
| 6 | first | What will come first? | ¿Qué va a venir primero? | drake | shade, mite |
| 7 | action | What will soar in? | ¿Qué va a entrar volando? | drake | knight, shade |

## Charger Ridge (W5-L4)

<!-- check: w5-l4 -->
> Wave 2. The mite herd will rush out to start this wave. The knight, the shade and the rock beast come next. A new beast, the hound pack, will run in at the end.
> Wave 3. To start this wave, the rock beast will charge out. The hound pack, the drake, the mite herd and the knight come next, and the shade is at the back.
> Wave 4. The hound pack will run out to start this wave. The rock beast and the shade come next. The drake, the mite herd and the knight are at the back.
> Wave 5. The drake will be at the back of this wave. The shade will lead it, and the rock beast, the hound pack, the knight and the mite herd come next.
> Wave 6. The knight will march out to start this wave. The hound pack, the rock beast, the drake and the shade come next. The mite herd will be at the back.
> Wave 7. The rock beast will charge out to start this wave, with the hound pack close by. Then come the shade, the knight and the drake. The mite herd is at the back.
> What will come last?
> What will charge out?
> What will not come in this wave?
> What will come first?
<!-- end check -->

| Before wave | Kind | Question | Spanish | Right | Wrong choices |
|---|---|---|---|---|---|
| 2 | last | What will come last? | ¿Qué va a venir al final? | hound | knight, shade |
| 3 | action | What will charge out? | ¿Qué va a salir a la carga? | beast | hound, drake |
| 4 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | slug | hound, knight |
| 5 | first | What will come first? | ¿Qué va a venir primero? | shade | beast, knight |
| 6 | last | What will come last? | ¿Qué va a venir al final? | mite | hound, shade |
| 7 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | imp | hound, drake |

## Titan Forge (W5-L5)

<!-- check: w5-boss -->
> Wave 2. The slug will start this wave. Then the shade will slip out, and the hound pack and the blaze come next. The imp flock is at the back.
> Wave 3. The rock beast will charge out to start this wave. The blaze, the drake and the hound pack come next. The knight is at the back.
> Wave 4. The shade will slip out to start this wave. The blaze and the slug come next, and the mite herd will rush in at the end.
> Wave 5. The imp flock will be at the back of this wave. The knight will lead it, and the blaze, the rock beast and the hound pack come next.
> Wave 6. The drake will soar out to start this wave. The blaze, the shade and the slug come next. The mite herd is at the back.
> Wave 7. The blaze will start this wave. The knight, the rock beast and the hound pack come next. The drake will be at the back.
> Wave 7. To start this wave, the forge lord will rise! The blaze, the knight, the rock beast, the hound pack and the drake come next.
> What will slip out?
> What will not come in this wave?
> What will come last?
> What will come first?
> What will rise?
<!-- end check -->

| Before wave | Kind | Question | Spanish | Right | Wrong choices |
|---|---|---|---|---|---|
| 2 | action | What will slip out? | ¿Qué va a salir sin hacer ruido? | shade | slug, hound |
| 3 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | mite | blaze, knight |
| 4 | last | What will come last? | ¿Qué va a venir al final? | mite | shade, blaze |
| 5 | first | What will come first? | ¿Qué va a venir primero? | knight | blaze, imp |
| 6 | not in the wave | What will not come in this wave? | ¿Qué no va a venir en esta ola? | hound | blaze, slug |
| 7 | last | What will come last? | ¿Qué va a venir al final? | drake | knight, hound |
| 7 (final) | action | What will rise? | ¿Qué se va a alzar? | lord | blaze, drake |
