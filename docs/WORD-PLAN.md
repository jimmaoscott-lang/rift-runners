# Word Plan: W3-L4 to W8-L5

Written December 6, 2026 (Claude, Opus). Planning only: no Studio prompts yet. Data: `docs/word-plan.json`. Built by `tools/word_plan/build.py` from `tools/word_plan/levels.py` (design) and `tools/word_plan/pools.py` (hand-picked words); runes are generated and checked by the same script.

## How to read this

- **Locks** are the patterns a level fills (9 of the last 10). Lock progress is kept per level in the Studio build, so a review lock starts at 0 again. **Taught, no lock** patterns appear in words and get a rule card but do not gate the win.
- **Pool size.** Every stand-in map uses 7 words a wave and at least 7 waves, so a level is at least 49 reads. Real words needed = 49 x (1 - rune share) x 1.4; runes needed = 49 x rune share x 1.4 (40 percent spare, so a replay shows fresh words). The math asks for about 20 runes a level, more than the 15 first planned, so each level lists at least that many.
- **Marks:** `*` Spanish cognate. `(h)` heart word. `[ow_cow]`, `[oo_book]`, `[u_e_oo]`, `[ea_short]` set the word's vowelSound (like u_e_oo today). `[ed_t]`, `[ed_d]`, `[ed_id]` give the sound of -ed. Words with hyphens show the syllable tiles.
- **Review** rows carry a pattern from an earlier level (or one taught in this level with no lock) and fill no lock.
- Every real word is in the CMU Pronouncing Dictionary and its vowel and consonant sounds match the spelling rule being taught, so irregular words cannot slip in. Runes are not real words, do not sound like a common real word (team for teme), and never end in v.
- **Tap choices** for every word come with each level's word-list prompt (Sonnet). The Spanish swap sets below are the required ones; the tap rules stay the same (no sound-alike choice, no crude or hurtful sound-alike, no short i and short e pair before m or n, and now no aw or au paired with short o).

## Check results

- `tools/check_decodable.py --plan docs/word-plan.json`: **0 flags** (2444 words and runes checked).
- `tools/studio-tests/word_check.py` on the Studio dump plus the plan: **0 flags** (2702 words in 41 levels, built levels included).
- Ready: every pool shows 0 flags in both checkers (Dec 6). Built Studio lists still 0 flags (391 words), and the old build check still passes.

## Where the leftover World 2 patterns went (CHECKLIST Step 8)

- **W3-L4 Mistveil Gorge:** ng, nk, tch and floss (ff ll ss zz) as the four locks; the other end blends (nt ft lt lk lp lf ld pt ct sk xt) taught with no lock. These all sit on short-vowel words, which makes the level a short-versus-long contrast with silent e review words.
- **W3-L5 The Silver Crown:** three-letter blends (str spr scr spl thr shr squ) as a lock; the rest of the start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu) taught with no lock, alongside soft c and g.
- Also placed: long vowels with no e (kind, old) in W3-L5; igh in W4-L2; kn and wr in W4-L3; y as a vowel in W6-L2; ph in W7-L4. None of these were in the DESIGN.md table.

## Studio work this plan needs before its levels (prompts come later)

- New rule cards and Slow blend sounds for every new pattern key, and speech checking for vowel teams, r-control and longer words (cleanup item C-1, the rule table, should come first).
- New vowelSound keys: ow_cow, oo_book, ea_short, ew_yoo where needed, and ed_t, ed_d, ed_id.
- Syllable tiles from World 6 (each tile a syllable, Slow blend reads syllable by syllable) and word-part tiles in World 7.
- World 8 Forge cards are phrases and sentences built from these pools; they are written with the Seal texts.
- Word lists out of level1.ts into one file per world (cleanup item C-2) makes each level's list easy to check.

## Changes from the DESIGN.md section 5 table

- Worlds 4 to 8 have 4 levels plus a boss in the Power Plan (plannedLevels.ts), not 7 plus a boss. World 4 and World 7 patterns are packed into 4 levels; nothing is dropped.
- W3-L4 and W3-L5 locks changed from the WORLD3-PLAN.md draft (all silent e locks) to the patterns above. Silent e stays as review in both and gets its own locks again at the World 3 boss.
- W8-L4 was "short timed passages". No timers on reading is a hard rule, so it is repeated reading of short passages with words correct per minute shown, never a countdown.

## World 3

### W3-L4 Mistveil Gorge

- **Map:** Own map planned (WORLD3-PLAN.md): a misty gorge, road along the bottom past a waterfall. No Lab stand-in yet.
- **Locks:** ng (sing), nk (think), tch (match), ff ll ss zz after a short vowel (still)
- **Taught, no lock:** end blends (nt ft lt lk lp sk pt ct xt)
- **Rune share 0.32.** At least 49 reads: needs 47 real words and 22 runes. Pool: 62 real words, 24 runes.
- Short or long? The leftover World 2 endings (ng, nk, tch, floss ff ll ss zz) and the other end blends (nt, ft, lt, lk, lp, sk, pt, ct, xt) live on short-vowel words. Silent e words come back as review with no lock, and their tap choice is always the short partner (hope: hop), so the contrast is heard. The locks are short-vowel endings, so silent e review words cannot jam a lock.

| Pattern | Real words |
|---|---|
| ng (sing) | long, thing, song, king, ring, wing, hang, sing, lung, sting, cling, fang |
| nk (think) | think, thank, bank*, link, tank*, sink, rank, blank*, blink, ink, chunk, sank |
| tch (match) | match, catch, pitch, patch, ditch, hatch, fetch, notch, latch, clutch, stitch, batch |
| ff ll ss zz after a short vowel (still) | still, well, off, tell, less, class*, miss, hill, shell, grass, spell, cliff, moss, chill |
| review: a_e | cape* |
| review: end blends (nt ft lt lk lp sk pt ct xt) | help, gift, left, desk, next |
| review: i_e | kite, ride |
| review: o_e | hope, note* |
| review: st | mist |
| review: u_e | cube* |

Runes: ng (sing): freng, sping, grong, veng, frung, theng; nk (think): grank, tenk, nonk, nank, jonk, venk; tch (match): clitch, sputch, shatch, jotch, jetch, stetch; ff ll ss zz after a short vowel (still): fraff, juff, zess, peff, thuss, vuss

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: match: mash, mutch; catch: cash, citch; pitch: pish, patch; patch: pash, pitch; ditch: dish, datch
- b/v: bank: vank, bunk; blank: vlank, blink; blink: vlink, blank
- short i/short e: pitch: petch, patch; ditch: detch, datch; stitch: stetch, statch; still: stell, stall; well: will, woll
- short a/short o: long: lang, ling; song: sang, sing; hang: hong, hing; fang: fong, fung; thank: thonk, think

### W3-L5 The Silver Crown

- **Map:** Own map planned (WORLD3-PLAN.md): summit fortress, longest road in World 3. No Lab stand-in yet.
- **Locks:** soft c (ice, fence), soft g (page, edge), three-letter blends (str spr scr spl thr shr squ), long vowel with no e (kind, wild, old, most)
- **Taught, no lock:** start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu, e after another sound (voice, large)
- **Rune share 0.33.** At least 49 reads: needs 46 real words and 23 runes. Pool: 60 real words, 25 runes.
- Soft c and g (ice, page, edge, fence), three-letter blends (strike, scrape, throne), long vowels without an e (kind, wild, old, most, troll), and the rest of the start blends with no lock (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu). Battle orders start here.

| Pattern | Real words |
|---|---|
| soft c (ice, fence) | since, place, face, nice, chance*, price, space*, race, ice, dance*, twice, prince*, slice, fence |
| soft g (page, edge) | age, page*, stage, huge, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge |
| three-letter blends (str spr scr spl thr shr squ) | strong, spring, strike, split, string, strap, stretch, stroke, scratch, throne, splash, shrink, stripe, scrape |
| long vowel with no e (kind, wild, old, most) | most, find, old, told, kind, post, mind, child, hold, gold, cold, wild, bolt, troll |
| review: start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu | brave, drive, globe*, smile, flame |

Runes: soft c (ice, fence): drence, rence, brence, prace, thace, plince, slince; soft g (page, edge): dadge, clidge, tradge, smodge, spedge, thodge, studge, ludge, vodge; three-letter blends (str spr scr spl thr shr squ): thramp, splud, sprid, shrud, shrab, sprod, thrip, strup, thrag

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chance: shance, chince; stretch: stresh, strotch; scratch: scrash, scritch; splash: splach, splish; child: shild, chald
- b/v: bridge: vridge, bradge; badge: vadge, budge; bolt: volt, belt; brave: vrave, brive
- short i/short e: bridge: bredge, bradge; edge: idge, odge; ridge: redge, rudge; ledge: lidge, lodge; wedge: widge, wodge
- short a/short o: chance: chonce, chince; dance: donce, dince; badge: bodge, budge; strong: strang, string; strap: strop, strip

### W3-BOSS World 3 boss level (name and map after Level 5)

- **Map:** Planned after W3-L5 (WORLD3-PLAN.md). Flamethrower defender.
- **Locks:** a_e, i_e, o_e, u_e
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 61 real words, 23 runes.
- All silent e words with every World 2 and 3 consonant pattern. The first Rift Seal.

| Pattern | Real words |
|---|---|
| a_e | make, made, take, same, state*, game, name, late, gave, date, trade, safe, base*, lake, scale, grade*, wave, frame, plate*, brave, flame, crane, skate, blaze, shape |
| i_e | time, life, side, line, five, fine, drive, size, wide, ride, prime*, rise, smile, prize, slide, tribe* |
| o_e | home, hope, vote*, code*, note*, broke, rose*, stone, zone*, smoke, spoke, chose, globe*, throne, stove |
| u_e | use*, rule [u_e_oo], tune [u_e_oo], cube*, cute |

Runes: a_e: frafe, dafe, clale, snade, prane, spame; i_e: smipe, plipe, sife, spime, nibe, crife; o_e: bofe, drode, plone, snofe, snote, joze; u_e: fluze, trute, lufe, mume, sluze

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chose: shose, chise
- b/v: vote: bote, vite; broke: vroke, brike; brave: vrave, brive; blaze: vlaze, blize

### World 3 heart words

do, does, one, two, who, what, where, there, here, come, some, from, your, are, have, give, he, she, we, me, be, go, no, so, my, by, all, for, or, put, push, pull, full, into, onto, want

### World 3 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): hit (w3-l4), stop (w3-l4), zap (w3-l4), smash (w3-l5), crush (w3-l5), blast (w3-l4), trap (w3-l5), stun (w3-l4), shake (w3-l4), strike (w3-l5), slice (w3-l5), chase (w3-l4), drive (w3-l5), block (w3-l4), grab (w3-l4), spot (w3-l4), scan (w3-l5), hold (w3-l5), fling (w3-l5)
- **Nouns** (first level where it is decodable): troll (w3-l5), bat (w3-l4), imp (w3-l4), gate (w3-l4), path (w3-l4), bridge (w3-l5), stone (w3-l4), flame (w3-l5), spike (w3-l4), crag (w3-l5), cliff (w3-l4), ledge (w3-l5), shell (w3-l4), wing (w3-l4), fang (w3-l4), snake (w3-l5), bolt (w3-l5), rock (w3-l4), blade (w3-l4)

## World 4

### W4-L1 Saltglass Shore

- **Map:** Stand-in: Dawnbreak Terrace (w3-l1)
- **Locks:** ee, ea, ai, ay
- **Rune share 0.25.** At least 49 reads: needs 52 real words and 18 runes. Pool: 60 real words, 20 runes.
- Long e and long a teams. Long e against short i is the main Spanish contrast (sheep, ship).

| Pattern | Real words |
|---|---|
| ee | see, need, feel, keep, free, three, tree, green, deep, sleep, speed, street, steel, wheel, sweep |
| ea | each, team, please, east, eat, sea, speak, clean, reach, dream, heat, seat, steam, teach, least |
| ai | wait, main, paid, pain, train*, claim, brain, chain, rain, paint, trail, plain, sail, grain, faith |
| ay | way, may, day, say, play, pay, stay, gray, bay, clay, spray, tray, stray, sway, ray |

Runes: ee: preef, speeth, cleem, gleeb, seef, deech, dreet, sneel, cleet, fleech, greesh; ai: claid, plaip, zail, snaist, zaik, craim, saip, slaist, staist

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: reach: reash, roach; teach: teash, toach
- b/v: bay: vay, bee
- long e/short i: need: nid, noad; feel: fil, foal; keep: kip, koop; free: fri, froa; three: thri, throa

### W4-L2 The Mirror Shoals

- **Map:** Stand-in: Stonewatch Pass (w3-l2)
- **Locks:** igh, oa, ow (snow and cow), ou
- **Rune share 0.28.** At least 49 reads: needs 50 real words and 20 runes. Pool: 59 real words, 22 runes.
- Long i and long o teams, and the two sounds of ow (snow, cow) next to ou (cloud). Words with ow set vowelSound 'ow_cow' when they say /ow/, like u_e_oo.

| Pattern | Real words |
|---|---|
| igh | right, high, might, night, light, fight, flight, bright, tight, sight, slight, sigh, fright |
| oa | road, goal*, coach, coast*, boat, load, coal, coat, throat, oak, soap, goat, toast, float, roast |
| ow (snow and cow) | show, low, grow, slow, throw, snow, bowl, own, how [ow_cow], now [ow_cow], down [ow_cow], town [ow_cow], brown [ow_cow], crown [ow_cow], crowd [ow_cow] |
| ou | out, house, found, south, ground, sound, round, mouth, proud, count, loud, cloud, mouse, shout, scout, sprout |

Runes: igh: clight, jight, thight, chight, gright, glight, cligh, smigh; oa: thoach, smoan, noaf, droach, smoal, troat, snoad; ou: bround, houn, snoun, clouch, stoud, flound, loun

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: coach: coash, ceech; show: chow, shai; shout: chout, sheet
- b/v: bright: vright, broat; boat: voat, beet; bowl: vowl, bail; brown: vrown, breen

### W4-L3 Siren Reef

- **Map:** Stand-in: Skyreach Bridge (w3-l3)
- **Locks:** oi, oy, aw, au
- **Taught, no lock:** silent k and w (know, wrap)
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 59 real words, 23 runes (brief, Dec 11: one word dropped and six runes swapped, see `docs/BRIEF-W4-L3.md` section 9).
- oi and oy, aw and au. Silent k and w (know, wrap) with no lock. No aw or au choice is ever paired with short o (cot and caught sound alike for many students).

| Pattern | Real words |
|---|---|
| oi | point, oil, choice, voice, join, joint, noise, soil, coin, boil, spoil, foil, coil, hoist |
| oy | boy, joy, toy, soy, ploy, coy |
| aw | law, saw, draw, raw, dawn, straw, jaw, lawn, hawk, crawl, claw, paw, flaw, yawn, drawn, shawl, thaw |
| au | cause*, launch, fault*, fraud*, sauce, pause*, clause, vault, haul, haunt, taunt |
| review: silent k and w (know, wrap) | know, knot, knock, knee, wrap, wreck, write, wrong, knight, wrist, kneel |

Runes: oi: foit, spoit, ploin, foid, zoip, smoit; oy: smoy, thoy, sloy, shoy, droy, gloy; aw: plawk, blawl, trawk, drawk, glawp, vawl; au: vaul, bauth, glaut, zauch, staun

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: choice: shoice, cheece; shawl: chawl, sheel
- b/v: boil: voil, bail; boy: voy, bee; vault: bault, veelt
- short i/short e: wreck: wrick, wrock; wrist: wrest, wrast
- short a/short o: knot: knat, knit; knock: knack, knick
- long e/short i: knee: kni, knoa; kneel: knil, knoal

### W4-L4 Barnacle Wreck

- **Map:** Stand-in: Crucible Bastion (w2-l4)
- **Locks:** oo (moon and book), ew, ue
- **Taught, no lock:** ea says short e (head)
- **Rune share 0.32.** At least 49 reads: needs 47 real words and 22 runes. Pool: 60 real words, 24 runes (brief, Dec 12: praid swapped, three oi review runes moved to ew and ue, see `docs/BRIEF-W4-L4.md` section 9).
- oo with both sounds (moon, book; vowelSound 'oo_book'), ew and ue. The second sound of ea (head) as review with no lock: try the other sound.

| Pattern | Real words |
|---|---|
| oo (moon and book) | good [oo_book], look [oo_book], took [oo_book], book [oo_book], food, room, soon, cool, foot [oo_book], wood [oo_book], moon, proof, pool, cook [oo_book], stood [oo_book], tool, roof, tooth, spoon, scoop, boot, hood [oo_book], wool [oo_book], shook [oo_book], bloom, booth, smooth, groove |
| ew | new, few, news, knew, crew, grew, drew, threw, flew, blew, chew, stew, dew |
| ue | true, due, blue, clue, glue, cue, hue |
| review: ea says short e (head) | head [ea_short], bread [ea_short], spread [ea_short], thread [ea_short], breath [ea_short], health [ea_short], wealth [ea_short], sweat [ea_short], meant [ea_short], threat [ea_short], deaf [ea_short], dread [ea_short] |

Runes: ew: snew, twew; ue: frue, smue, strue; oo (moon and book): hoosh, groob, glooch, smoon, cloof, croob, troof; oa: snoak, thoab, stoab, boach; ai: thaid, glaim, paif, praif; oi: thoist, gloik, doip, gloin

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chew: shew, chee
- b/v: book: vook, beek; boot: voot, beet; bloom: vloom, bleem; booth: vooth, beeth; blew: vlew, blee

### W4-BOSS The Leviathan Deep (boss)

- **Map:** Stand-in: The Furnace Core (w2-l5)
- **Locks:** ea, ow (snow and cow), oo (moon and book)
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 69 real words, 23 runes.
- All vowel teams mixed. The locks are the three teams with two sounds. The ea lock counts both ea sounds: the six head words (review in the table) count toward it, as both ow sounds count toward the ow lock and both oo sounds toward the oo lock.

| Pattern | Real words |
|---|---|
| ea | sea, beast, stream, dream, heat, seal, leak |
| ow (snow and cow) | glow, flow, grown, throw, owl [ow_cow], growl [ow_cow], howl [ow_cow], frown [ow_cow], crowd [ow_cow], brown [ow_cow], blown, slow |
| oo (moon and book) | gloom, doom, boom, loom, cool, pool, moon, tooth, hook [oo_book], crook [oo_book], shook [oo_book], brook [oo_book], stood [oo_book], wool [oo_book], hood [oo_book] |
| review: ai | wait, chain, sail |
| review: au | haul, vault |
| review: aw | dawn, hawk, claw |
| review: ay | spray, sway |
| review: ea says short e (head) | head [ea_short], breath [ea_short], dread [ea_short], threat [ea_short], spread [ea_short], wealth [ea_short] |
| review: ee | deep, reef, sweep |
| review: ew | crew, threw |
| review: igh | bright, fight |
| review: oa | float, boat, coast*, foam |
| review: oi | voice, point |
| review: ou | cloud, sound, shout, south |
| review: ue | true, blue |

Runes: oo (moon sound): ploon, sloof, throom, spoom, gloof; ee: cheel, sleen, leem, dreesh; ai: taist, snaif, smaid; oa: poaf, sloam, droash, joat; oi: shoid, croist, floik; igh: vight, snigh; ou: smouch; aw: spawk (brief, Dec 13: five review runes swapped for oo runes; no ea or ow runes, see `docs/BRIEF-W4-L5.md` section 9)

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: shout: chout, sheet
- b/v: beast: veast, boast; breath: vreath, broath; brown: vrown, breen; blown: vlown, blain; brook: vrook, breek
- long e/short i: beast: bist, boast; stream: strim, stroam; dream: drim, droam; heat: hit, hoot; seal: sil, soal

### World 4 heart words

because, school, again, very, many, any, could, would, should, other, mother, brother, once, people, water, great, break, change, strange, laugh, eye, buy, friend, toward, move, prove

### World 4 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): freeze (w4-l1), slow (w4-l2), sweep (w4-l1), heal (w4-l1), float (w4-l2), spray (w4-l1), soak (w4-l2), drain (w4-l1), seal (w4-l1), hook (w4-l4), knock (w4-l3), boost (w4-l4), sink (w4-l1), catch (w4-l1), toss (w4-l1)
- **Nouns** (first level where it is decodable): beast (w4-l1), eel (w4-l1), reef (w4-l1), wave (w4-l1), tide (w4-l1), crab (w4-l1), hound (w4-l2), crow (w4-l2), hawk (w4-l3), squid (w4-l1), wreck (w4-l3), boat (w4-l2), coast (w4-l2), beam (w4-l1)

## World 5

### W5-L1 Cinder Gate

- **Map:** Stand-in: Stonewatch Pass (w3-l2)
- **Locks:** ar, or
- **Rune share 0.25.** At least 49 reads: needs 52 real words and 18 runes. Pool: 60 real words, 20 runes.
- ar and or. Short a against short o is a Spanish contrast, and ar against or carries it (farm, form).

| Pattern | Real words |
|---|---|
| ar | part, start, hard, far, car, large, art*, march, star, park, mark, card, dark, charge, bar, smart, farm, arm, yard, sharp, chart, harm, charm, shark, spark, barn, arch, scar, scarf, carve |
| or | for, or, north*, short, form*, force*, sort, born, port*, sport*, storm, fort*, forth, corn, horn, torn, fork, cord, porch, horse, forge, torch, cork, thorn, scorn, snort, orb, norm*, stork, lord |

Runes: ar: larm, jarth, crart, drarp, grarch, plarth, slarb, slarsh, drarf, flark; or: blorsh, brorf, grorch, prorl, shork, clorb, thorch, grort, thorth, thord

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: march: marsh, murch; charge: sharge, churge; sharp: charp, shurp; chart: shart, churt; charm: sharm, churm
- b/v: bar: var, bur; born: vorn, burn

### W5-L2 Lava Steps

- **Map:** Stand-in: Skyreach Bridge (w3-l3)
- **Locks:** er, ir, ur
- **Rune share 0.28.** At least 49 reads: needs 50 real words and 20 runes. Pool: 58 real words, 22 runes.
- Three spellings of one sound. Scout reports start here.

| Pattern | Real words |
|---|---|
| er | her, per, term*, serve*, nerve*, verse*, clerk, stern, herb, herd, verb*, fern, perch, germ*, perk, merge, swerve |
| ir | first, girl, third, sir, firm*, birth, bird, shirt, dirt, skirt, stir, thirst, birch, swirl, smirk, chirp, twirl, whirl, squirm |
| ur | turn, church, hurt, burn, nurse, burst, curve*, urge*, burnt, fur, purse, surf, curb, turf, blur, curl, spur, churn, lurk, hurl, surge, curt |

Runes: er: sherb, rerth, plerk, sterd, frerf, flerth, sherl, trert; ir: grirn, smirb, virf, pirth, flirb, blirt, grirp; ur: blurp, jurn, drurt, turch, rurd, crurch, grurth

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: perch: persh, porch; shirt: chirt, short; birch: birsh, borch; chirp: shirp, charp; church: shursh, charch
- b/v: verse: berse, varse; verb: berb, varb; birth: virth, barth; bird: vird, bard; birch: virch, borch

### W5-L3 Obsidian Hall

- **Map:** Stand-in: The Furnace Core (w2-l5)
- **Locks:** ore, oar, w rule (want, war, word)
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 57 real words, 23 runes.
- ore and oar, and the w rule: w changes the vowel after it (want, war, word, work).

| Pattern | Real words |
|---|---|
| ore | more, store, score, core, shore, wore, ore, tore, lore, chore, swore, spore, snore, bore, sore |
| oar | board, roar, soar, boar, hoard, coarse, oar |
| w rule (want, war, word) | want, work, world, war, watch, word, worth, wash, worst, worse, squad, warm, ward, warn, swap, swamp, swan, wand, swarm, wasp, worm, squash, warp, squat, wall, wart, swab |
| review: ar | harsh, marsh, starch, stark, tarp |
| review: or | scorch, dorm, gorge |

Runes: ore: plore, jore, grore, brore, zore, trore, slore, drore, prore, smore; oar: floard, stoard, gloarl, froarl, hoart, doard, shoarl, troart, joarf, thoarth, shoard, troarsh, ploarch

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: shore: chore, shire; chore: shore, chire; watch: wash, wutch; squash: squach, squish; harsh: harch, heersh
- b/v: bore: vore, bire; board: voard, burd; boar: voar, bur

### W5-L4 Charger Ridge

- **Map:** Stand-in: Dawnbreak Terrace (w3-l1)
- **Locks:** air, are, ear (near), eer
- **Rune share 0.32.** At least 49 reads: needs 47 real words and 22 runes. Pool: 59 real words, 24 runes.
- air and are (one sound), ear and eer (one sound). ear words here all say /ir/ (near); bear, wear and earth are heart words.

| Pattern | Real words |
|---|---|
| air | air*, hair, fair, pair*, chair, stair, flair, lair |
| are | care, share, rare*, square, dare, spare, bare, scare, stare, flare, glare, snare, hare, mare, fare |
| ear (near) | year, near, clear, fear, dear, ear, rear, gear, spear, smear, beard, shear |
| eer | peer, deer, cheer, steer, sheer, veer, sneer |
| review: ar | farm, star, dark |
| review: ir | bird, shirt, first |
| review: oar | board, roar |
| review: or | storm, north |
| review: ore | more, shore, score |
| review: ur | burn, church, turn |
| review: w rule (want, war, word) | warm |

Runes: air: pairf, glairl, pairp, thairt, snairp, shairt, crairch, fairm; are: slare, crare, plare, smare, trare, frare, grare, thare; eer: cheerf, steern, smeerk, pleerb, reerm, veersh, keern, sheerd

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chair: shair, chur; share: chare, shore; shear: chear, shor; cheer: sheer, char; sheer: cheer, shor
- b/v: bare: vare, bore; beard: veard, bard; bird: vird, bard; burn: vurn, barn; board: voard, burd

### W5-BOSS Titan Forge (boss)

**Replaced Dec 17 (W5-L5 brief):** the pool below is the old plan. The level's pool is now in `docs/word-plan.json` (w5-l5): locks by sound (ar; or, ore, oar; er, ir, ur; air, are), 60 words and 22 runes taken from W5-L1 to W5-L4. See `docs/BRIEF-W5-L5.md` section 9 and DESIGN.md section 26.

- **Map:** Stand-in: Crucible Bastion (w2-l4)
- **Locks:** ar, or, er, air
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 61 real words, 23 runes.
- All r-controlled patterns mixed.

| Pattern | Real words |
|---|---|
| ar | spark, charge, march, harsh, sharp, scar, barn, chart, yard, art*, arch |
| or | forge, storm, horn, torch, scorn, sport*, north*, thorn, fork |
| er | stern, serve*, verse* |
| air | air*, chair, stair, flair |
| review: are | share, scare, square, glare |
| review: ear (near) | near, clear, spear, smear |
| review: eer | steer, cheer |
| review: ir | first, birth, third, swirl |
| review: oar | roar, board |
| review: ore | score, shore |
| review: ur | burn, burst, curve*, churn, surge, hurl |
| review: w rule (want, war, word) | war, warm, swarm, worst, world, worth, word, wand, swamp, watch |

Runes: ar: frarb, farch, smarch, plard, zark, sharch; or: blorp, dorl, sporl, drork, trork, crorf; er: crersh, drern, verth, ferf, crerk, flerp; air: fairp, bairp, snairf, plairn, mairt

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: charge: sharge, churge; march: marsh, murch; harsh: harch, heersh; sharp: charp, shurp; chart: shart, churt
- b/v: board: voard, burd; burn: vurn, barn; burst: vurst, borst; birth: virth, barth; verse: berse, varse

### World 5 heart words

four, pour, door, floor, poor, earth, learn, early, heard, search, bear, pear, wear, heart, sure

### World 5 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): burn (w5-l2), scorch (w5-l1), charge (w5-l1), swarm (w5-l3), turn (w5-l2), stir (w5-l2), hurl (w5-l2), burst (w5-l2), warn (w5-l3), start (w5-l1), scare (w5-l4)
- **Nouns** (first level where it is decodable): shark (w5-l1), torch (w5-l1), forge (w5-l1), dart (w5-l1), horn (w5-l1), worm (w5-l3), bird (w5-l2), herd (w5-l2), spark (w5-l1), lord (w5-l1), shore (w5-l3), fern (w5-l2), ward (w5-l3)

## World 6

### W6-L1 Skyport Docks

- **Map:** Skyport Docks (own map, sketched in the brief, Dec 17)
- **Locks:** compound words, VC/CV (bas-ket)
- **Taught, no lock:** two-syllable words
- **Made-up word share 0.15** (rewritten Dec 17 with the W6-L1 brief: docs/BRIEF-W6-L1.md section 10). At least 49 reads: needs 59 real words and 11 runes. Pool: 64 real words, 12 runes.
- First two-syllable words: compound words, then two consonants in the middle split between them (bas-ket). Tiles are syllables. Runes are closed + closed and tap only (noSpeak). Built by `tools/power-plan/step9w6l1/mkpool.py`; 0 flags.

| Pattern | Real words |
|---|---|
| compound words | out-side, in-side, sun-set, air-port*, net-work, bed-room, rail-way, rail-road, mid-night, lap-top, high-way, back-ground, down-town [ow_cow], class-room, light-house, foot-print [oo_book], sun-rise, play-ground, space-ship, ship-wreck, sun-light, air-ship, look-out [oo_book], take-off, sand-storm, moon-light, star-light, wind-mill, sun-burn |
| VC/CV (bas-ket) | pub-lic*, prob-lem*, mar-ket, com-mon, per-fect*, hap-pen, at-tack, for-get, nor-mal*, con-tact*, in-sect*, sis-ter, im-pact*, win-ter, bot-tom, tar-get*, sil-ver, gar-den, bor-der, chap-ter, sig-nal*, but-ton, pat-tern*, plas-tic*, shel-ter, bas-ket, mag-net*, hel-met*, can-non*, con-test*, res-cue*, es-cape, col-lect*, con-nect*, fol-low |

Runes (tap only): VC/CV (bas-ket): hup-jen, vum-fom, rin-fup, jun-dig, bib-vig, nat-fop, kag-teb, rig-min, dop-shob, led-dond, chet-chen, fit-sheg

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: spaceship: spacechip, spiceship; shipwreck: chipwreck, shapwreck; chapter: shapter, chipter
- b/v: bedroom: vedroom, bodroom; background: vackground, bickground; bottom: vottom, bittom; border: vorder, berder

### W6-L2 Hangar Nine

- **Map:** Hangar Nine (own map, brief Dec 19)
- **Locks:** open syllable V/CV (ro-bot), flex VC/V (cam-el), y says long i (fly), y says long e (happy)
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 64 real words, 12 runes (all tap only).
- Open syllables (ro-bot): the first part ends in a vowel, so try the long sound. If that is not a word you know, close the part and try the short sound (cab-in). y as a vowel: long i at the end of a short word (fly), long e at the end of a longer word (happy). Rune share 0.15; runes are tap only (noSpeak).
- Pool rewritten Dec 19 in the level brief (docs/BRIEF-W6-L2.md, section 10); this section was edited by hand to match `docs/word-plan.json`.

| Pattern | Real words |
|---|---|
| open syllable V/CV (ro-bot) | mu-sic*, hu-man*, o-pen, fi-nal*, lo-cal*, ba-sic*, ro-bot*, ti-ger*, pi-lot*, he-ro*, ze-ro*, fo-cus, stu-dent*, se-cret*, pro-tect*, de-fend*, be-gin, bro-ken, bo-nus*, mo-ment*, si-lent*, ra-dar*, gli-der, pro-gram*, ti-ny, na-vy, du-ty, cra-zy |
| flex VC/V (cam-el) | nev-er, sec-ond*, lev-el, sev-en, riv-er, vis-it*, mod-el*, trav-el, sol-id*, fin-ish, lim-it*, plan-et*, cab-in*, com-et*, met-al*, son-ic* |
| y says long i (fly) | try, fly, dry, sky, cry, shy, spy, why |
| y says long e (happy) | hap-py, par-ty, ar-my, plen-ty, twen-ty, hea-vy [ea_short], dir-ty, sun-ny, six-ty, fun-ny, win-dy, fif-ty |

Runes (tap only): pru-feg, gla-chab, smo-jod, pli-rimp, li-chib, vi-dramp, zu-mep, fro-dib, gly, sny, bly, smy

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: finish: finich, fanish
- b/v: basic: vasic, bisic; broken: vroken, briken; visit: bisit, vasit

### W6-L3 Cloud Deck

- **Map:** Cloud Deck (own map, brief Dec 19)
- **Locks:** consonant-le (can-dle), VCC/CV and VC/CCV (hun-dred)
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 64 real words, 12 runes (all tap only).
- Consonant-le: a consonant and le at the end of a word are their own part. Count back three letters and split there (can-dle, ta-ble). If the first part ends in a vowel, the vowel is long. Three consonants in the middle: two of them stay together as a blend (hun-dred, mon-ster, emp-ty). Rune share 0.15; runes are tap only (noSpeak).
- Pool rewritten Dec 19 in the level brief (docs/BRIEF-W6-L3.md, section 10); this section was edited by hand to match `docs/word-plan.json`.

| Pattern | Real words |
|---|---|
| consonant-le (can-dle) | lit-tle, mid-dle, bat-tle*, bot-tle*, set-tle, puz-zle, sim-ple*, sin-gle, han-dle, can-dle, jun-gle*, tem-ple*, an-gle*, tum-ble, hum-ble*, scram-ble, strug-gle, shut-tle, throt-tle, top-ple, hud-dle, ta-ble, ca-ble*, sta-ble*, no-ble*, ti-tle*, a-ble, i-dle, mar-ble, cir-cle*, pur-ple, star-tle, spar-kle, ea-gle*, nee-dle, bee-tle |
| VCC/CV and VC/CCV (hun-dred) | hun-dred, chil-dren, mon-ster*, com-plete*, com-plex*, dis-trict*, ex-tra*, ad-dress, ex-plain, con-flict*, ex-treme*, emp-ty, in-stant*, con-trast*, hun-gry, an-gry, ex-plore*, ex-plode*, in-spect*, for-tress*, sen-try, en-try*, trans-mit*, in-struct*, con-struct*, part-ner, sur-prise*, sand-wich |

Runes (tap only): blup-ple, prug-gle, plap-ple, flud-dle, blib-ble, fla-dle, smi-ble, tem-frop, snin-drid, tril-stot, crun-blen, min-plim

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: children: shildren, chaldren; sandwich: sandwish, sindwich
- b/v: battle: vattle, buttle; bottle: vottle, bettle

### W6-L4 Storm Gantry

- **Map:** Storm Gantry (own map, brief Dec 20)
- **Locks:** three or more syllables, V/V (li-on)
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 64 real words, 12 runes (all tap only).
- Long words: find the vowels, split with the rules already taught one split at a time, read each part, then say the word the way you know it (fan-tas-tic). Two vowels side by side that are not a team: split between them and the first is long (li-on). In a long word, i before a vowel can say ee (ra-di-o). Rune share 0.15; runes are tap only (noSpeak).
- Pool rewritten Dec 20 in the level brief (docs/BRIEF-W6-L4.md, section 10); this section was edited by hand to match `docs/word-plan.json`.
- Stage 2 (Dec 20, S-327): telescope replaces asteroid and thunderstorm replaces disaster (the part "as" said alone is caught by the classroom-safe check); the rune druen replaces bruen (a family name in the word lists). 52 cognates.

| Pattern | Real words |
|---|---|
| three or more syllables | fan-tas-tic*, gi-gan-tic*, mag-net-ic*, e-lec-tric*, ro-bot-ic*, in-ter-cept*, re-mem-ber, gen-er-ate*, in-ter-rupt*, cap-i-tal*, hel-i-cop-ter*, pro-pel-ler, sky-scra-per, sat-el-lite*, tel-e-scope*, al-ti-tude*, hur-ri-cane*, tor-na-do*, vol-ca-no*, un-der-stand, un-der-ground, o-ver-load, o-ver-head, af-ter-noon, an-i-mal*, en-e-my*, fam-i-ly*, en-er-gy*, dif-fer-ent*, dif-fi-cult*, im-por-tant*, pres-i-dent*, doc-u-ment*, ben-e-fit*, es-tab-lish*, ex-am-ple*, hos-pit-al*, nav-i-gate*, cal-cu-late*, en-gi-neer*, vol-un-teer*, in-ter-net*, thun-der-storm, vid-e-o*, i-de-a*, vi-o-lin*, pi-o-neer*, ra-di-o*, stu-di-o*, au-di-o* |
| V/V (li-on) | li-on*, di-et*, qui-et*, gi-ant*, po-em*, po-et*, cru-el*, fu-el, du-el, ne-on*, ri-ot, ru-in*, flu-id*, re-act* |

Runes (tap only): blin-fa-tep, mos-ti-vun, frad-mu-lesh, zin-ko-deb, trel-ba-zom, crun-ti-fesp, sken-ti-vap, plom-pe-rist, vo-em, fli-ad, gri-om, dru-en

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: establish: establich, ostablish
- b/v: benefit: venefit, bonefit; video: bideo, vadeo; violin: biolin, vaolin

### W6-BOSS Overlord Spire (boss)

- **Map:** Stand-in: Stonewatch Pass (w3-l2)
- **Locks:** VC/CV (bas-ket), open syllable V/CV (ro-bot), consonant-le (can-dle), three or more syllables
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 60 real words, 23 runes.
- All syllable types mixed. Story passage with questions.

| Pattern | Real words |
|---|---|
| VC/CV (bas-ket) | pub-lic, prob-lem, mar-ket, com-mon, per-fect, sub-ject, chap-ter, sig-nal, pat-tern, plas-tic, shel-ter, bor-der, cap-tain, win-ter, sil-ver, bat-tle, han-dle, tem-ple*, eag-le, jun-gle, puz-zle, can-dle, bot-tle, cir-cle*, gen-tle, mar-ble, an-gle*, dif-fer-ent*, im-por-tant*, un-der-stand, en-er-gy*, com-mit-tee |
| open syllable V/CV (ro-bot) | ro-bot*, ti-ger*, pi-lot*, he-ro*, ze-ro*, i-tem, fo-cus, cri-sis*, stu-dent*, se-cret*, bro-ken, fro-zen, mu-sic*, hu-man*, fi-nal*, no-ble*, ti-tle*, ca-ble*, fam-i-ly*, pres-i-dent*, ev-i-dence*, cap-i-tal*, en-e-my, an-i-mal*, de-vel-op, strat-e-gy*, o-ver-lord |
| three or more syllables | fed-er-al* |

Runes: VC/CV (bas-ket): mub-vom, nab-ble, vat-me-dun, sim-jan, frup-ple, lab-li-zib, lat-jen, bre-tem, vib-ble, vip-pu-but, shin-nug, chip-ple, rub-za-mim, rib-jemp, meb-ble, fop-ju-mug, chat-fet, snop-ple; open syllable V/CV (ro-bot): bra-smig, di-fen, bu-grid, glo-hig, sto-blen

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chapter: shapter, chipter
- b/v: border: vorder, berder; broken: vroken, briken; battle: vattle, buttle; bottle: vottle, bettle

### World 6 heart words

busy, build, built, listen, island, answer, through, though, thought, enough, touch, young, country, cousin, trouble, double, ocean, lose, whose

### World 6 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): protect (w6-l2), defend (w6-l2), attack (w6-l1), follow (w6-l1), destroy (w6-l2), rescue (w6-l1), complete (w6-l3), collect (w6-l1), connect (w6-l1), explode (w6-l3), escape (w6-l1), target (w6-l1), signal (w6-l1)
- **Nouns** (first level where it is decodable): robot (w6-l2), monster (w6-l3), tiger (w6-l2), dragon (w6-l2), giant (w6-l4), eagle (w6-l2), spider (w6-l2), insect (w6-l1), rocket (w6-l2), cannon (w6-l1), tower (w6-l2), pilot (w6-l2), captain (w6-l1), enemy (w6-l4), magnet (w6-l1), planet (w6-l2), comet (w6-l2), helmet (w6-l1), metal (w6-l2)

## World 7

### W7-L1 Vault Gate

**Rewritten Dec 22, 2026 at the brief: the words below are the Dec 6 draft.** The current pool (64 real, 12 made-up, share 0.15, own map; 12 of the real words are middle school words since stage 2) is in `docs/word-plan.json` and in [the brief, section 10](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L1.md).

- **Map:** Stand-in: The Furnace Core (w2-l5)
- **Locks:** -s and -es, -ed (three sounds), -ing
- **Taught, no lock:** doubling (stopping), drop e (hoping)
- **Rune share 0.25.** At least 49 reads: needs 52 real words and 18 runes. Pool: 60 real words, 20 runes.
- -s, -es, -ed (three sounds) and -ing, with doubling (stopping) and drop e (hoping).

| Pattern | Real words |
|---|---|
| -s and -es | days, things, games, hands, rights, points, plans, rules [u_e_oo], songs, steps, facts, box-es, clas-ses, wish-es, chur-ches, match-es, bran-ches, tax-es |
| -ed (three sounds) | star-ted [ed_id], wan-ted [ed_id], asked [ed_t], played [ed_d], turned [ed_d], helped [ed_t], jumped [ed_t], lan-ded [ed_id], vo-ted [ed_id], named [ed_d], stopped [ed_t], planned [ed_d], dropped [ed_t], hoped [ed_t], saved [ed_d], tra-ded [ed_id], marched [ed_t], fixed [ed_t], prin-ted [ed_id], mel-ted [ed_id], raised [ed_d] |
| -ing | ma-king, ta-king, u-sing, wri-ting, get-ting, sit-ting, run-ning, stop-ping, ho-ping, play-ing, slee-ping, thin-king, stan-ding, spen-ding, sa-ving, dri-ving, tra-ding, vo-ting, plan-ning, lan-ding, mar-ching |

Runes: -s and -es: jomps, slens, slems, sligs, tinds, rups, trogs; -ed (three sounds): druged, voped, shut-ed, lind-ed, glot-ed, rumed, brend-ed; -ing: shog-ing, med-ing, dram-ing, smag-ing, tag-ing, bret-ing

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: wishes: wiches, washes; churches: shurches, chirches; branches: branshes, brinches; marched: marshed, mirched; marching: marshing, mirching
- b/v: boxes: voxes, bixes; branches: vranches, brinches; voted: boted, vited; voting: boting, viting

### W7-L2 Rune Hall

**Rewritten Dec 22, 2026 at the brief: the words below are the Dec 6 draft.** The current pool (64 real, 12 made-up, share 0.15, own map; 21 of the real words are middle school words) is in `docs/word-plan.json` and in [the brief, section 10](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md).

- **Map:** Stand-in: Dawnbreak Terrace (w3-l1)
- **Locks:** -er and -est, -ly, -ful and -less, -ness and -ment
- **Taught, no lock:** change y to i (happiness)
- **Rune share 0.28.** At least 49 reads: needs 50 real words and 20 runes. Pool: 60 real words, 22 runes.
- -er, -est, -ly, -ful, -less, -ness, -ment. Change y to i (happiness) with no lock.

| Pattern | Real words |
|---|---|
| -er and -est | fas-ter, fas-test, har-der, stron-ger, stron-gest, big-ger, big-gest, dee-per, lon-gest, sa-fer, dar-ker, far-mer, tea-cher, lea-der, spea-ker, hap-pi-er |
| -ly | quick-ly, clear-ly, near-ly, main-ly, slight-ly, sud-den-ly, bad-ly, deep-ly, sad-ly, free-ly, o-pen-ly, hap-pi-ly, ea-si-ly, firm-ly |
| -ful and -less | care-ful, help-ful, pain-ful, faith-ful, pow-er-ful [ow_cow], thank-ful, hope-ful, use-ful, harm-ful, end-less, hel-pless, care-less, fear-less, home-less, rest-less |
| -ness and -ment | dark-ness, kind-ness, sick-ness, weak-ness, sad-ness, hap-pi-ness, good-ness [oo_book], treat-ment*, pay-ment, ag-ree-ment, ship-ment, pun-ish-ment, set-tle-ment, a-mend-ment*, state-ment |

Runes: -er and -est: teg-est, plep-est, dob-est, glen-er, frun-est, jed-est; -ly: pen-ly, kap-ly, pag-ly, drend-ly, plond-ly, kip-ly; -ful and -less: dap-less, mob-ful, vit-less, blat-ful, thub-ful; -ness and -ment: drem-ment, crod-ment, club-ness, clog-ment, glon-ness

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: teacher: teasher, toacher; shipment: chipment, shapment; punishment: punichment, pinishment
- b/v: bigger: vigger, bagger; biggest: viggest, baggest; badly: vadly, bidly

### W7-L3 Gilded Crypt

**Replaced Dec 23 (brief):** the final pool is in `docs/word-plan.json` and `docs/BRIEF-W7-L3.md` section 10 (64 real words, 12 made-up words, share 0.15, split at the prefix). The list below is the Dec 6 draft.

- **Map:** Stand-in: Stonewatch Pass (w3-l2)
- **Locks:** un-, re-, pre-, dis- and mis-
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 60 real words, 23 runes.
- Prefixes un-, re-, pre-, dis-, mis-.

| Pattern | Real words |
|---|---|
| un- | un-lock, un-known, un-fair, un-hap-py, un-safe, un-com-mon, un-clear, un-like, un-paid, un-seen, un-real, un-luck-y, un-told, un-fold, u-na-ble, un-pack, un-load, un-wrap |
| re- | re-turn, re-place, re-peat*, res-tart, re-fill, re-set, re-use*, re-make, rew-rite, re-pay, re-gain, re-new, ret-reat, re-charge, rep-lay, re-count |
| pre- | pre-fix*, pre-set, pre-paid, pre-teen, pre-war, pre-sea-son, pre-vent*, pre-sent*, pre-serve*, pre-tend*, pre-pare* |
| dis- and mis- | dis-like, di-sag-ree, di-sarm, dis-count, di-sor-der*, di-strust, di-splace, dis-grace*, dis-loy-al*, dis-res-pect, mis-take, mis-lead, mi-suse, mis-match, mis-fit |

Runes: un-: un-kom, un-plat, un-snug, un-prind, un-temp, un-lib; re-: re-thud, re-land, re-freg, re-lud, re-thump, re-pad; pre-: pre-nund, pre-drid, pre-kog, pre-clan, pre-pug, pre-clat; dis- and mis-: dis-crut, dis-seb, dis-hund, dis-stind, mis-spet

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: recharge: resharge, rocharge

### W7-L4 Shifting Sands

- **Map:** Stand-in: Crucible Bastion (w2-l4)
- **Locks:** -tion and -sion, -ture, -able and -ible, roots (port, struct, ject, rupt, spect, dict, tract, form, graph)
- **Taught, no lock:** ph says f
- **Rune share 0.32.** At least 49 reads: needs 47 real words and 22 runes. Pool: 60 real words, 24 runes (brief, Dec 12: praid swapped, three oi review runes moved to ew and ue, see `docs/BRIEF-W4-L4.md` section 9).
- -tion, -sion, -ture, -able and -ible, and roots (port, struct, ject, rupt, spect, dict, tract, form) with their common prefixes. ph says f (photo, graph) with no lock.

| Pattern | Real words |
|---|---|
| -tion and -sion | ac-tion*, na-tion*, sta-tion*, sec-tion*, mo-tion*, men-tion*, fic-tion*, op-tion*, e-lec-tion*, pro-tec-tion*, di-rec-tion*, at-ten-tion*, va-ca-tion*, ten-sion*, ver-sion*, in-va-sion*, ex-plo-sion* |
| -ture | pic-ture*, fu-ture*, na-ture*, cul-ture*, cap-ture*, fea-ture, mix-ture, crea-ture*, ad-ven-ture*, struc-ture*, tex-ture*, frac-ture* |
| -able and -ible | rea-dab-le, wash-ab-le, en-joy-ab-le, ag-re-eab-le, fix-ab-le, re-mar-kab-le, rea-so-nab-le, af-for-dab-le, tea-chab-le |
| roots (port, struct, ject, rupt, spect, dict, tract, form, graph) | tran-sport*, ex-port*, im-port*, re-port, con-struct*, in-struct*, in-ject*, re-ject*, sub-ject, in-ter-rupt*, dis-rupt, in-spect*, res-pect*, pre-dict*, ex-tract*, con-tract*, sub-tract*, trans-form*, pho-tog-raph* |
| review: three or more syllables | vis-ib-le*, pos-sib-le* |
| review: ph says f | graph |

Runes: -tion and -sion: zo-tion, cho-tion, gla-tion, so-tion, ha-tion, ku-tion, vi-tion, chi-tion; -ture: se-ture, pli-ture, ru-ture, la-ture, bli-ture, fle-ture, fi-ture, bro-ture; -able and -ible: lag-a-ble, plag-a-ble, pleb-a-ble, rod-a-ble, shag-a-ble, pund-a-ble, plemp-a-ble, vet-a-ble

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: washable: wachable, wishable; teachable: teashable, toachable
- b/v: vacation: bacation, vication; version: bersion, vorsion; visible: bisible, vasible
- short a/short o: graph: groph, griph

### W7-BOSS Keeper Throne (boss)

- **Map:** Stand-in: Skyreach Bridge (w3-l3)
- **Locks:** -ed (three sounds), -tion and -sion, re-, roots (port, struct, ject, rupt, spect, dict, tract, form, graph)
- **Rune share 0.30.** At least 49 reads: needs 49 real words and 21 runes. Pool: 55 real words, 23 runes.
- All word parts mixed. Passage with vocabulary questions.

| Pattern | Real words |
|---|---|
| -ed (three sounds) | star-ted [ed_id], marched [ed_t], vo-ted [ed_id], tra-ded [ed_id], lan-ded [ed_id], prin-ted [ed_id], planned [ed_d] |
| -tion and -sion | na-tion*, sta-tion*, e-lec-tion*, in-va-sion*, di-rec-tion*, pro-tec-tion*, ac-tion*, mo-tion*, ver-sion* |
| re- | re-turn, re-place, ret-reat, re-form*, res-tart, re-gain, re-new, re-pay, re-port, res-pect* |
| roots (port, struct, ject, rupt, spect, dict, tract, form, graph) | tran-sport*, ex-port*, im-port*, con-struct*, in-spect*, pre-dict*, ex-tract*, con-tract*, trans-form*, in-ter-rupt* |
| review: dis- and mis- | di-sag-ree, mis-take |
| review: -ful and -less | pow-er-ful [ow_cow], care-ful |
| review: -ness and -ment | treat-ment*, set-tle-ment, a-mend-ment*, ag-ree-ment, state-ment |
| review: -s and -es | tax-es, rights |
| review: -ture | cul-ture*, fu-ture*, pic-ture*, na-ture*, ad-ven-ture* |
| review: un- | un-fair, un-known, un-com-mon |

Runes: -ed (three sounds): tind-ed, gliped, frot-ed, plend-ed, gliged, sland-ed, flaged, trind-ed; -tion and -sion: la-tion, ve-tion, ju-tion, re-tion, da-tion, tha-tion, pra-tion, bre-tion; re-: re-clund, re-fland, re-shag, re-shup, re-rut, re-rig, re-snen

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: marched: marshed, mirched
- b/v: voted: boted, vited; version: bersion, vorsion

### World 7 heart words

special, ancient, women, question, machine, science, government, colonel, measure, treasure, soldier

### World 7 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): attacked (w7-l1), defended (w7-l1), protected (w7-l1), destroyed (w7-l1), returned (w7-l1), retreated (w7-l1), repaired (w7-l1), disarmed (w7-l1), unlocked (w7-l1), reloaded (w7-l1), replaced (w7-l1), inspected (w7-l1), constructed (w7-l1), transported (w7-l1), interrupted (w7-l1), reported (w7-l1)
- **Nouns** (first level where it is decodable): invasion (w7-l4), explosion (w7-l4), creature (w7-l4), structure (w7-l4), station (w7-l4), defender (w7-l1), protection (w7-l4), direction (w7-l4), adventure (w7-l4), statement (w7-l1), shipment (w7-l1), settlement (w7-l1), fortress (w7-l1), weakness (w7-l1)

## World 8

### W8-L1 Rift Edge

- **Map:** Stand-in: Dawnbreak Terrace (w3-l1)
- **Locks:** phrase reading
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 65 real words, 15 runes.
- Phrase reading. Forge cards are short phrases built from this pool (written later with the Seal texts).

| Pattern | Real words |
|---|---|
| review: ai | trail |
| review: ar | march* |
| review: start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu | bridge |
| review: doubling (stopping) | mapped [ed_t] |
| review: ea | east |
| review: -ed (three sounds) | ex-plored* [ed_d], crossed [ed_t], marched [ed_t], camped [ed_t] |
| review: -ing | cros-sing |
| review: mp | camp* |
| review: three or more syllables | set-tle-ment, col-o-ny*, riv-er-bank |
| review: open syllable V/CV (ro-bot) | be-fore, be-hind, be-low, be-side, wi-thout, wi-thin, a-long, u-pon, de-sert*, ca-nal*, de-fend*, de-feat |
| review: or | north*, fort* |
| review: ou | south |
| review: -s and -es | plains |
| review: st | west |
| review: -ture | cap-ture* |
| review: VCC/CV and VC/CCV (hun-dred) | ex-plore*, high-land, high-way, land-mark, coast-line, hill-side, farm-land |
| review: VC/CV (bas-ket) | ac-ross, af-ter, un-der, in-side, out-side, un-til, es-cape, moun-tain*, king-dom, bor-der, home-land, wes-tern, eas-tern, nor-thern, dis-tance*, tun-nel*, rail-road, ret-reat, at-tack*, can-non*, sun-set |
| review: flex VC/V (cam-el) | trav-el*, riv-er, for-est*, wag-on, cab-in* |

Runes: VC/CV (bas-ket): dib-jib, sot-lemp; consonant-le (can-dle): chid-dle, smob-ble; three or more syllables: then-mu-thum, bon-chi-jen; -ing: frund-ing, thib-ing; -tion and -sion: snu-tion, tro-tion; un-: un-flib, un-clop; re-: re-hamp, re-spind; -ly: slon-ly

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: march: marsh, murch; marched: marshed, mirched
- b/v: before: vefore, bofore; behind: vehind, bohind; below: velow, bolow; beside: veside, boside; border: vorder, berder
- short i/short e: bridge: bredge, bradge
- short a/short o: camp: comp, cimp
- long e/short i: east: ist, oast

### W8-L2 Null Field

- **Map:** Stand-in: Stonewatch Pass (w3-l2)
- **Locks:** punctuation
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 65 real words, 15 runes.
- Punctuation: commas, periods, question marks change how a sentence sounds.

| Pattern | Real words |
|---|---|
| review: a_e | state* |
| review: start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu | branch, trade |
| review: three-letter blends (str spr scr spl thr shr squ) | strike |
| review: drop e (hoping) | ru-ling |
| review: -ed (three sounds) | e-lec-ted [ed_id], pro-tec-ted [ed_id] |
| review: ee | free-dom |
| review: -er and -est | vo-ter, wor-ker |
| review: three or more syllables | a-mend-ment*, re-pub-lic*, de-moc-ra-cy*, can-di-date*, e-qual-i-ty*, in-du-stry*, im-mig-rant*, doc-u-ment*, in-de-pen-dence*, col-o-nist*, rep-re-sent*, rep-re-sen-ta-tive*, ex-ec-u-tive*, fed-er-al*, cit-i-zen, lib-er-ty*, pres-i-dent*, cap-i-tal* |
| review: o_e | vote* |
| review: open syllable V/CV (ro-bot) | pro-test*, e-qual*, re-form*, de-bate*, com-ma*, ve-to*, e-lect*, pro-gram* |
| review: ph says f | tel-eg-raph* |
| review: -s and -es | rights, tax-es, can-di-dates |
| review: -tion and -sion | e-lec-tion*, con-sti-tu-tion*, seg-re-ga-tion*, in-ven-tion*, rev-o-lu-tion*, na-tion* |
| review: V/V (li-on) | pa-tri-ot*, loy-a-list |
| review: VCC/CV and VC/CCV (hun-dred) | suf-frage*, ex-claim*, con-gress* |
| review: VC/CV (bas-ket) | prog-ress*, sen-tence, sup-reme*, mar-ket, im-port*, ex-port*, jus-tice*, pub-lic*, prob-lem* |
| review: flex VC/V (cam-el) | sen-ate*, prof-it* |
| review: y says long e (happy) | trea-ty, coun-ty |

Runes: VC/CV (bas-ket): lap-jim, chap-lim; consonant-le (can-dle): cred-dle, breb-ble; three or more syllables: jem-li-bab, bit-jo-rab; -ing: stun-ing, trog-ing; -tion and -sion: di-tion, ti-tion; un-: un-brod, un-flen; re-: re-jon, re-dren; -ly: chimp-ly

Spanish swap tap sets (word: choice that shows the swap, far choice):

- b/v: vote: bote, vite; voter: boter, viter; branch: vranch, brunch; veto: beto, voto
- short a/short o: branch: bronch, brunch

### W8-L3 Hydra Pools

- **Map:** Stand-in: Skyreach Bridge (w3-l3)
- **Locks:** dialogue and expression
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 66 real words, 15 runes.
- Dialogue and expression.

| Pattern | Real words |
|---|---|
| review: ai | claim |
| review: start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu | plot, quote |
| review: doubling (stopping) | ad-mit-ted [ed_id], snapped [ed_t], shrugged [ed_d], nod-ded [ed_id] |
| review: e_e | theme* |
| review: ea | rea-son, scream |
| review: -ed (three sounds) | shou-ted [ed_id], in-sis-ted [ed_id], de-man-ded [ed_id], plea-ded [ed_id], grum-bled [ed_d], bo-asted [ed_id], asked [ed_t], yelled [ed_d], ex-plained [ed_d], com-plained [ed_d], groaned [ed_d], gasped [ed_t], warned [ed_d], joked [ed_t], sighed [ed_d], screamed [ed_d], cheered [ed_d], en-ded [ed_id], whis-pered [ed_d], re-marked [ed_t], ad-ded [ed_id], or-dered [ed_d], smiled [ed_d], frowned [ow_cow], hissed [ed_t], growled [ow_cow], roared [ed_d] |
| review: ee | speech |
| review: er | spea-ker |
| review: long vowel with no e (kind, wild, old, most) | told |
| review: -ly | shar-ply, soft-ly, loud-ly, qui-et-ly |
| review: three or more syllables | pro-tag-o-nist*, ev-i-dence*, ar-gu-ment* |
| review: o_e | tone* |
| review: oi | voice |
| review: oo (moon and book) | mood |
| review: open syllable V/CV (ro-bot) | he-ro*, stan-za, the-sis*, cli-max*, be-gan, be-gin* |
| review: ph says f | met-a-phor* |
| review: V/V (li-on) | po-em*, po-et* |
| review: VCC/CV and VC/CCV (hun-dred) | con-flict*, con-trast* |
| review: VC/CV (bas-ket) | ar-gued, set-ting, chap-ter |
| review: flex VC/V (cam-el) | nov-el* |
| review: y says long e (happy) | stor-y* |

Runes: VC/CV (bas-ket): shad-tab, zon-zib; consonant-le (can-dle): sig-gle, plab-ble; three or more syllables: mab-su-fud, sap-thi-thud; -ing: chit-ing, steb-ing; -tion and -sion: bro-tion, clo-tion; un-: un-fot, un-zat; re-: re-plip, re-crat; -ly: snup-ly

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: shouted: chouted, shiuted; chapter: shapter, chipter; speech: speesh, spoach; cheered: sheered, choered; sharply: charply, shirply
- b/v: boasted: voasted, biasted; began: vegan, bogan; begin: vegin, bugin
- short a/short o: plot: plat, plit
- long e/short i: speech: spich, spoach; scream: scrim, scroam

### W8-L4 Leech Hollow

- **Map:** Stand-in: Crucible Bastion (w2-l4)
- **Locks:** short passages, read again
- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: 69 real words, 15 runes.
- Repeated reading of short passages with questions. DESIGN.md said 'short timed passages'; there is no timer (hard rule). Words correct per minute is shown, never a countdown.

| Pattern | Real words |
|---|---|
| review: a | map* |
| review: ar | chart |
| review: are | square |
| review: au | cause* |
| review: end blends (nt ft lt lk lp sk pt ct xt) | next |
| review: consonant-le (can-dle) | an-gle*, cir-cle*, sam-ple* |
| review: ea | rea-son |
| review: ir | third, first |
| review: -ly | fi-nal-ly |
| review: three or more syllables | in-fer-ence*, ev-i-dence*, en-er-gy*, vol-ca-no*, min-er-al*, hab-i-tat*, en-vi-ron-ment, re-cy-cle, grav-i-ty*, how-ev-er [ow_cow], ex-am-ple* |
| review: open syllable V/CV (ro-bot) | re-sult*, de-scribe*, pre-dict*, de-tail*, se-quence*, e-vent*, da-ta*, cli-mate*, to-tal*, la-bel, re-cord*, re-port |
| review: ph says f | graph* |
| review: -tion and -sion | con-clu-sion*, so-lu-tion*, e-ro-sion*, pol-lu-tion*, frac-tion* |
| review: V/V (li-on) | i-de-a*, tri-an-gle*, di-ag-ram* |
| review: VCC/CV and VC/CCV (hun-dred) | con-trast*, ex-plain, con-clude* [u_e_oo], in-stead [ea_short] |
| review: VC/CV (bas-ket) | ef-fect*, com-pare*, in-fer*, prob-lem*, time-line, sup-port, ob-serve*, fos-sil*, mag-net*, or-bit*, un-less, sur-face*, pat-tern*, chap-ter |
| review: flex VC/V (cam-el) | plan-et*, meth-od*, sec-ond*, prod-uct*, vol-ume*, mod-el*, top-ic* |

Runes: VC/CV (bas-ket): hob-kump, hag-simp; consonant-le (can-dle): snig-gle, stod-dle; three or more syllables: sheg-sha-zag, sug-ta-hap; -ing: pep-ing, plad-ing; -tion and -sion: sme-tion, cli-tion; un-: un-slug, un-speb; re-: re-glog, re-brund; -ly: brob-ly

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: chart: shart, churt; chapter: shapter, chipter
- b/v: volcano: bolcano, vilcano; volume: bolume, vilume
- short i/short e: next: nixt, noxt
- short a/short o: graph: groph, griph; map: mop, mip

### W8-BOSS Heart of the Rift (final boss)

- **Map:** Stand-in: The Furnace Core (w2-l5)
- **Locks:** story cards and the final Seal
- **Rune share 0.10.** At least 49 reads: needs 62 real words and 7 runes. Pool: 65 real words, 15 runes.
- Final boss. Story cards and the last Rift Seal.

| Pattern | Real words |
|---|---|
| review: three-letter blends (str spr scr spl thr shr squ) | strength |
| review: end blends (nt ft lt lk lp sk pt ct xt) | rift |
| review: consonant-le (can-dle) | bat-tle |
| review: ea | seal |
| review: -ed (three sounds) | sealed [ed_d], shat-tered [ed_d], de-fen-ded [ed_id], pro-tec-ted [ed_id] |
| review: ee | free-dom |
| review: -ing | thun-der-ing |
| review: three or more syllables | des-ti-ny*, de-fen-der, re-mem-ber, to-geth-er, sac-ri-fice*, be-gin-ning, ul-ti-mate*, pow-er-ful [ow_cow], un-stop-pab-le, un-bro-ken, com-man-der*, a-wa-ken, u-ni-ted* |
| review: open syllable V/CV (ro-bot) | si-lence*, fi-nal*, pro-tect*, de-feat, de-stroy*, bla-zing, ri-sing, u-nite*, re-turn* |
| review: ore | core |
| review: -tion and -sion | e-rup-tion* |
| review: V/V (li-on) | cham-pi-on*, re-u-nite, he-ro-ic* |
| review: VCC/CV and VC/CCV (hun-dred) | dark-ness, for-tress, end-less, ex-plode*, migh-ty, crum-bling |
| review: VC/CV (bas-ket) | res-cue, thun-der, por-tal*, wis-dom, en-ding, hope-ful, fear-less, res-tore, col-lapse*, es-cape, war-den, run-ner, sun-rise, rec-laim, res-tart, mid-night, star-light, sun-light, home-land, strong-hold |
| review: flex VC/V (cam-el) | shad-ow, glow-ing |

Runes: VC/CV (bas-ket): dup-bon, thet-bump; consonant-le (can-dle): pat-tle, zab-ble; three or more syllables: rob-zo-mum, rab-bo-pap; -ing: kimp-ing, don-ing; -tion and -sion: gru-tion, chu-tion; un-: un-dram, un-pred; re-: re-drend, re-crad; -ly: dram-ly

Spanish swap tap sets (word: choice that shows the swap, far choice):

- sh/ch: champion: shampion, chimpion; shadow: chadow, shidow; shattered: chattered, shittered
- b/v: battle: vattle, buttle; beginning: veginning, boginning; blazing: vlazing, blizing
- short i/short e: rift: reft, raft
- long e/short i: seal: sil, soal

### World 8 heart words

iron, sword, foreign, rhythm, victory, legend, journey, territory, region, guardian, warrior, although

### World 8 verbs and nouns (for battle orders, scout reports, Rift Seals)

- **Verbs** (first level where it is decodable): advance (w8-l1), surround (w8-l1), command (w8-l1), capture (w8-l1), retreat (w8-l1), reinforce (w8-l1), deploy (w8-l1), defeat (w8-l1), explore (w8-l1)
- **Nouns** (first level where it is decodable): cavalry (w8-l1), fortress (w8-l1), invasion (w8-l1), revolution (w8-l1), victory (w8-l1 (heart)), defeat (w8-l1), treaty (w8-l1), colony (w8-l1), independence (w8-l1)

