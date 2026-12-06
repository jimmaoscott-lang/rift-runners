# AI Studio Prompts: Archive

Prompts that were tested or cancelled. Kept for history. Do not run any of these. Moved December 2, 2026.

## S-117: Long vowel words must be read with the long vowel (speech check, one line)

Status: tested (Test 59, Studio 1ebcb62)
Goes with: Test 56 problem 3 (odd passed for old on one of four voice profiles in AI Studio's S-107 benchmark)

Why: for the long vowel words with no silent e (find, kind, mind, child, wild, old, told, hold, gold, cold, bolt, most, post, troll), S-106 made the speech check trust whatever vowel Azure lists in the word, instead of the vowel the word should have. If Azure lists the wrong vowel for the word (it did for "odd" said for "old" on the male test voice), a short vowel reading passes. Claude tested the one-line fix below on a scratch copy of speech.ts: the logged "odd for old" reading now misses, every correct reading, every other swap and all 150 saved mic readings score exactly as before.

PASTE INTO AI STUDIO:

```
Task S-117: in the speech check, a long vowel word with no silent e must be judged against the long vowel. One line in src/lib/speech.ts. Do only this task.

Files to change: src/lib/speech.ts (one line in scoreAzureWord), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in speech.ts, every other file, word lists, audio, save data.

1. In scoreAzureWord, find this line:
   const want = explicitKey === 'long_closed' ? v.p : shortVowel(target) || v.p;
   Replace it with:
   const want = explicitKey === 'long_closed' ? (/[aeiou]/.exec(String(target).toLowerCase())?.[0] === 'i' ? 'aɪ' : 'oʊ') : shortVowel(target) || v.p;
   That means: for a long_closed word, the wanted vowel is aɪ when the word's vowel letter is i (kind, find, mind, child, wild) and oʊ when it is o (old, told, hold, gold, cold, bolt, most, post, troll). Nothing else changes.

2. Check it with the Azure benchmark you already have (BUILD.md section 4 B, 4 voice profiles):
   a. All 14 long_closed words read correctly: every word must pass on all 4 profiles as it did in S-107 (find, old, told, kind, post, mind, child, hold, gold, cold, wild, bolt, troll, most). If any word that passed in S-107 now fails when read correctly, stop, do not ship the change, and tell Mr. Scott which word and the phoneme list.
   b. The swaps that must miss: odd for old (must now miss on all 4 profiles), kin for kind, mint for mind, hole for hold, cot for cold, will for wild, mist for most. Report the table.
   c. Run your saved Azure replays for the other patterns (short vowels, silent e, ng, nk, tch, double letters, end blends, start blends) and confirm every outcome is unchanged.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-117: long vowel words with no silent e are checked against aɪ or oʊ (odd for old now misses)." with the table from step 2. In BUILD.md section 4 C, change the long_closed line to say: "long_closed is never inferred, only set by a word's own pattern, and its wanted vowel is aɪ for an i word and oʊ for an o word."
```

CLAUDE TESTS AFTER:
- The line in speech.ts is exactly as written and nothing else in the file changed (diff against e34f25e).
- Claude's scratch table (tools/studio-tests/s117_long_closed.mts in this repo): odd for old, "kihnd" and "kin" miss; every correct long vowel reading passes; all 150 saved mic readings and the 92 start-blend readings score the same in plain, grace and Spanish modes.
- AI Studio's benchmark in the session log: 14 of 14 correct words pass 4 of 4; odd for old misses 4 of 4.

---

## S-108: Lab speed 1: stop copying tower stats; creatures keep their own data (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 A and B; CHECKLIST Lab speed

PASTE INTO AI STUDIO:

```
Task S-108: Make the Balance Lab's battle step faster. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, labRunner.ts, powerPlanRunner.ts, any level, tower, creature, word, speech checking, Spanish supports or save data. The real game (CanvasBattleEngine.ts) must not change. Nothing a student sees may change.

The rule: every number the Lab prints must stay exactly the same, to the last digit. Do not reorder any math, change any formula, round anything, or "tidy" nearby code.

1. Stop copying tower stats. In sim.ts, function getDefenderStats, change
      return { ...cfg.spec[def.spec].stats };
   to
      return cfg.spec[def.spec].stats;
   and change
      return { ...cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)] };
   to
      return cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)];
   Put this comment on the line above the function:
      // Returns the tower data's own stats object. Read only: never write to it.
   Then check: nothing in sim.ts may ever write to the object getDefenderStats returns (for example st.range = ..., st.dmg *= ...). Today nothing does. Do not add any.

2. Each creature keeps its own data record.
   a. In the CreatureRuntime interface, add this line right after "type: CreatureType;":
      cfg: SimExtraCreatureDef;
   b. In spawnCreature, the creature object (const cr: CreatureRuntime = { ... }) gets "cfg," on the line right after "type,". The local variable cfg already holds this.getCreatureDef(type) there.
   c. Replace every this.getCreatureDef(X.type), where X is a creature (cr, a, b, o, c, v, cand or primary), with X.cfg. There are 19 of them, including the one inside isCreatureFlying. Examples:
      this.getCreatureDef(cr.type).slowResist   becomes   cr.cfg.slowResist
      const aCfg = this.getCreatureDef(a.type);  becomes   const aCfg = a.cfg;
   d. Leave these 3 alone: this.getCreatureDef(grp.type) (two places, grp is a wave group) and this.getCreatureDef(type) inside spawnCreature.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add this line to BUILD.md under the Balance Lab notes: "sim.ts getDefenderStats returns the data's own stats object (read only, S-108). Creatures carry cfg from spawnCreature."

Done when: lint and build pass; the Balance Lab tab still runs a level and the Power Plan tab still runs a Tune to ramp; the game itself plays the same. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: diff of sim.ts matches fast_patch.py A and B; `lab_cells.mts` hashes at seeds 101 and 202 identical to the unchanged copy; golden check identical; W4-L1 Expert and W8-L1 Hard Tune to ramp hashes identical.

---

## S-109: Lab speed 2: faster range checks with the same answers (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 C

PASTE INTO AI STUDIO:

```
Task S-109: Faster "is this creature in range" checks in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. In sim.ts, add these two functions just above the line "class HeadlessBattleSim {". Copy them exactly, including the 1.000001 and 0.999999 numbers and the Math.hypot fallback lines. The fallback is what keeps the answers identical; never remove it.

// Same answer as Math.hypot(dx, dy) <= r (r must be 0 or more). The squared test settles every case
// except a hair-thin band at the edge, where the original Math.hypot test decides.
function within(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) <= r;
}
// Same answer as Math.hypot(dx, dy) < r.
function withinStrict(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) < r;
}

2. Inside these three functions only: castHeroPower, maybeCastHeroPowers and stepWaveTick, replace
      Math.hypot(A, B) <= R     with   within(A, B, R)
      Math.hypot(A, B) < 150    with   withinStrict(A, B, 150)
   Keep A, B and R exactly as written. There are 23 places: 21 with "<=" and 2 with "< 150". Example:
      Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
   becomes
      within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
   Do not change any other Math.hypot in the file: the placement checks near the top (the "< 70", "< 76", "< 46", "< 72", "< 78", "< 48" ones) and any Math.hypot that works out a distance or a direction stay as they are.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "sim.ts range checks use within() and withinStrict() (S-109). They must keep the Math.hypot fallback."

Done when: lint and build pass; sim.ts has 21 within( calls and 2 withinStrict( calls inside the three functions; the Balance Lab and Power Plan tabs still run. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: count of within/withinStrict calls (21 and 2) and the helper text; same number checks as S-108.

---

## S-110: Lab speed 3: trail directions worked out once; step helpers become methods (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 E and D

PASTE INTO AI STUDIO:

```
Task S-110: Two more speedups in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. bot.ts has its own copy of the path class: leave bot.ts alone. Do not touch the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. SmoothPath (in sim.ts) works out each trail piece's direction once.
   a. Next to "private cumLen: number[] = [];" add four lists:
      private segDx: number[] = [];
      private segDy: number[] = [];
      private segTx: number[] = [];
      private segTy: number[] = [];
   b. At the end of the constructor, after "this.totalLen = Math.max(1, acc);", add:
      for (let i = 0; i < this.samples.length - 1; i++) {
        const dx = this.samples[i + 1].x - this.samples[i].x;
        const dy = this.samples[i + 1].y - this.samples[i].y;
        const d = Math.hypot(dx, dy) || 1;
        this.segDx.push(dx);
        this.segDy.push(dy);
        this.segTx.push(dx / d);
        this.segTy.push(dy / d);
      }
   c. In pointAt, keep the search for lo and hi and the frac line exactly as they are. Replace the part from "const a = this.samples[lo];" to the end of the return statement with:
      const a = this.samples[lo];
      if (hi !== lo + 1) {
        // Only possible on a path with a single sample; keep the original arithmetic.
        const b = this.samples[hi];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const d = Math.hypot(dx, dy) || 1;
        return { x: a.x + dx * frac, y: a.y + dy * frac, tx: dx / d, ty: dy / d };
      }
      return {
        x: a.x + this.segDx[lo] * frac,
        y: a.y + this.segDy[lo] * frac,
        tx: this.segTx[lo],
        ty: this.segTy[lo],
      };

2. The two small helper functions made inside stepWaveTick on every step become ordinary methods.
   a. Delete the two arrow functions "const tagNewProjectiles = () => { ... };" and "const mergeSplitChildren = () => { ... };" from inside stepWaveTick.
   b. Add these two methods to the class, just above "private stepWaveTick(dt: number)":
      private tagNewProjectiles(prevDef: DefenderRuntime | null, projStartIdx: number): void {
        if (!prevDef) return;
        for (let i = projStartIdx; i < this.projectiles.length; i++) {
          this.projectiles[i].owner = prevDef;
        }
      }

      private mergeSplitChildren(allCreatures: CreatureRuntime[]): void {
        if (this.creatures !== allCreatures) {
          for (const c of this.creatures) {
            if (!allCreatures.includes(c)) allCreatures.push(c);
          }
        }
      }
   c. They are called in two places today, each as "mergeSplitChildren();" then "tagNewProjectiles();". Change both places to:
      this.mergeSplitChildren(allCreatures);
      this.tagNewProjectiles(prevDef, projStartIdx);
      Same two places, same order, same variables as today. Do not move the calls.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Lab speed S-108 to S-110 are in sim.ts. Any later sim.ts change must keep them."

Done when: lint and build pass; the Balance Lab and Power Plan tabs still run; the game plays the same. Sync to GitHub now (end of Batch A: S-108, S-109, S-110).
```

CLAUDE TESTS AFTER: sim.ts diff against fast_patch.py E and D; full same-number checks for Batch A (lab_cells hashes at seeds 101 and 202 over every built level, golden check, two Tune to ramp cells), and timing before and after.

---

## S-103: Start blends: stop failing blank, blink and frog when read right

Status: tested (Test 53, Dec 6; Studio 7c7dc69; new version, replaced the stopped first version)
Goes with: Test 51 problem 1, Test 52 problem 1

Why: AI Studio's benchmark (Studio session log, "S-103 ... stopped at Step 2") showed 9 of 60 correct readings of start-blend words failing: blank (2 voices), blink (2), frog (2), freng (2) and frung (1). Two things cause it. When Azure hears the b in blank as the l after it, the check wants the b at 99 or more; correct blanks scored 94 and 95, while every dropped-letter reading (lack for black, lock for block) scored 88 or less. When Azure hears the first letter as some other sound (b as u, f as sh or t), the check wants 95 or more, even when the l or r is clean. Claude set three new limits from the table and ran all 92 benchmark readings through a copy of the new code: 58 of 60 correct readings pass (only teen blink, where Azure heard the l as r, and male freng, where the r scored 82, still miss) and all 32 dropped-letter readings still miss, in plain, grace and Spanish modes. Mr. Scott's 150 saved mic readings score exactly the same. The same change closes a gap in grace mode, where lack read for black passes today.

PASTE INTO AI STUDIO:

```
Task S-103: stop the start-blend check from failing blank, blink, frog and freng when they are read right. Do only this task. The numbers are Claude's, set from your S-103 benchmark table; do not change them.

Files to change: src/lib/speech.ts (four constants above scoreAzureWord, and the initial L-blend and R-blend check inside it), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, every other speech check (sh, ch, th, wh, ck, ng, nk, s-blends, end blends, vowels, silent e), the liquid branch of the blend check (the "if" that tests liqSc), src/lib/audio.ts, the battle engine, src/balance/, save data, voice fits.

1. In src/lib/speech.ts, right above "export function scoreAzureWord(", add:

// S-103: first-letter limits for start blends (bl, cl, fr, gr and the rest), set by Claude from the S-103 benchmark table (Dec 6).
// First letter heard as the l or r after it: dropped-letter readings (lack, lock) topped out at 88; correct blank scored 94 and 95.
const BLEND_LEAD_SWALLOW_FLOOR = 92;
// First letter heard as some other sound while the l or r is clean (95 or more): its limit drops from 95 (grace 84) to 75.
const BLEND_CLEAN_LIQUID = 95;
const BLEND_LEAD_CLEAN_LIQUID_FLOOR = 75;
// Real letter swaps keep the old limit (plack for black, vrog for frog, glap for clap).
const BLEND_LEAD_NEAR_SWAPS: Record<string, string[]> = {
  b: ['p', 'd'], p: ['b'], d: ['b', 't'], t: ['d'], k: ['g'], g: ['k'], f: ['v', 'θ'], s: ['ʃ', 'z'],
};

2. In scoreAzureWord, in the initial L-blend and R-blend check, right after the line
      const leadSwapFloor = blendGrace ? 84 : 95;
   add:
      const liquidClean = liqSc >= BLEND_CLEAN_LIQUID && (!liqTop || liqTop === expectedLiquid);
      const leadNearSwap = Boolean(leadTop && (BLEND_LEAD_NEAR_SWAPS[leadPh.p] || []).includes(leadTop));
      const heardDroppedLead = normTokens(res.heard || '').includes(targetLower.slice(1));
      const leadOtherFloor = liquidClean && !leadNearSwap && !heardDroppedLead && !heardSingleWord
        ? Math.min(leadSwapFloor, BLEND_LEAD_CLEAN_LIQUID_FLOOR)
        : leadSwapFloor;

3. In the same check, the lead branch (the "else if" after the liquid branch) has these two lines:
        (mismatchedLead && leadSc < leadSwapFloor) ||
        (leadSwallowedByLiquid && !blendGrace && leadSc < 99)
   Replace them with:
        (mismatchedLead && !leadSwallowedByLiquid && leadSc < leadOtherFloor) ||
        (leadSwallowedByLiquid && (leadSc < BLEND_LEAD_SWALLOW_FLOOR || heardDroppedLead))
   Keep the first line of the condition (leadSc < leadFloor) and the body of the branch exactly as they are. Change nothing else.

4. Run the S-103 benchmark again with the change: the same 15 correct readings and 8 dropped-letter readings, the same 4 voice profiles (92 Azure checks). Put the after table in the session log in the same layout as before. Claude expects 58 of 60 correct readings to pass (teen blink and male freng still miss) and all 32 dropped-letter readings to miss. If any dropped-letter reading passes, undo steps 1 to 3, write the table in the session log, and tell Mr. Scott that Claude needs the numbers.

5. Must keep working: speech checking for every word in Worlds 1 to 3 (the saved Azure results in tools/studio-tests/mic-fixtures in jimmaoscott-lang/rift-runners must score exactly the same), tap mode, Spanish supports, voice fits and Voice Check, rift locks, saved progress, the Balance Lab and Builder Mode.

6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry starting: "S-103: start blend check no longer fails a clean blend when Azure blurs the first letter (blank, blink, frog, freng)." In BUILD.md section 4 C add one line: "Start blends (S-103, Claude's numbers): when Azure hears the first letter as the l or r after it, the first letter needs 92 in every mode, and the reading misses if Azure heard the word without its first letter. When Azure hears the first letter as another sound and the l or r is clean (95 or more), the first letter needs 75, except real swaps (b for p or d, f for v, k for g and the like), which keep 95 (grace 84)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The session log shows the after table: 58 of 60 correct readings pass (only teen blink and male freng miss) and all 32 dropped-letter readings miss.
3. Play a World 2 blend level for a minute: words read right still pass.
4. On a real mic in Mistveil Gorge or a World 2 level: read blank, blink and frog right (should pass), then read "lack" when black comes up (should miss).

CLAUDE TESTS AFTER:
- Diff touches only the four constants, the six new lines and the two changed lines in speech.ts, BUILD.md and the session log.
- tools/studio-tests/s103_table.mts on the built speech.ts, plain, grace and Spanish: 90 of 92 right, 0 dropped-letter passes (same as Claude's scratch copy).
- tools/studio-tests/s103b_trial.mts: 0 problems.
- tools/studio-tests/mic_replay.mts on all three fixtures, three modes: identical to Test 52.
- Compare AI Studio's after table with Claude's expected outcomes row by row.

---

## S-105: Drop "length" from Mistveil Gorge

Status: tested (Test 52, Dec 6; Studio 74bf4c4)
Goes with: Test 51 problem 2

Why: Azure's dictionary accepts "lenth" as a way to say length, so the game cannot tell length from lenth in speak mode, and "lenth" is a tap choice students are told is wrong. Many speakers, including many in the Gulf South, say "lenth." Claude's call: drop the word. The -ng lock keeps 12 words, more than its 9 reads. The length clips stay in the sprite, unused.

PASTE INTO AI STUDIO:

```
Task S-105: remove the word length from World 3 Level 4 (Mistveil Gorge). Do only this task.

Files to change: src/data/level1.ts (the length row in W3_L4_REAL_WORDS only), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: every other word, rune and choice, the audio files and manifests (keep the length and lenth clips), src/data/ellSpanish.ts, src/lib/speech.ts, every other level, the battle engine, src/balance/, save data.

1. Delete the one W3_L4_REAL_WORDS entry whose w is 'length'. Change nothing else in the list.

2. In BUILD.md, Mr. Scott's decisions, add one line: "length was dropped from World 3 Level 4 (Claude, Dec 6, S-105): Azure accepts lenth for it, and many students say it that way. Mistveil Gorge has 62 real words; the -ng lock has 12."
   In docs/DESIGN.md, in the World 3 Level 4 row, change the word count to 62 real words (12 ng).

3. Must keep working: every other Mistveil Gorge word, the four locks, tile sounds, rule cards, speech checking, tap mode, Spanish supports, saved progress, the Balance Lab.

4. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-105: length removed from Mistveil Gorge."

5. This is the last prompt of the batch: remind Mr. Scott to sync to GitHub.
```

Done when (Mr. Scott checks):
1. Lint, build and check:audio pass.
2. Play Mistveil Gorge for a minute: length never comes up; other -ng words do.
3. Synced to GitHub (once, for S-103 to S-105).

CLAUDE TESTS AFTER:
- Dump the words: W3-L4 has 62 real words and no length; everything else matches w3l4_list.py (length removed there too); word_check.py 0 flags.

---

## S-104: Forge hint shows the sound students see, never an internal name

Status: tested (Test 52, Dec 6; Studio 74bf4c4)
Goes with: Test 51 problem 3

Why: after a miss on hill, cliff or moss the Forge says 'Look at the "floss" sound, then try again.' "floss" is the code's name for double letters, and students have never seen it. desk and mist would show "sk_end" and "st_end". The hint should name the letters on the highlighted tile (ll, ff, ss, sk, st), the same letters the tile shows.

PASTE INTO AI STUDIO:

```
Task S-104: make the Forge's try-again hints name the letters students see. Do only this task.

Files to change: src/components/RuneForgePanel.tsx (the two try-again hint lines only), docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/speech.ts, src/lib/audio.ts, src/data/level1.ts, the rule cards, Spanish supports, the battle engine, src/balance/, save data.

1. In RuneForgePanel.tsx add a small helper next to getWordPattern:
   function hintSoundName(entry: WordEntry, pat: string): string {
     if (pat === 'floss' || pat.endsWith('_end')) {
       const tile = entry.tiles && typeof entry.targetTileIdx === 'number' ? entry.tiles[entry.targetTileIdx] : undefined;
       return tile || getPatternRule(pat as PatternKey).shortLabel;
     }
     return pat;
   }
2. Use it in the two hint lines, so they read:
   `Look at the "${hintSoundName(cur, pat)}" sound, then try again.`
   `Let's check the "${hintSoundName(cur, pat)}" sound, then read it again.`
   Keep the pat.length > 1 test and the vowel lines exactly as they are. Every other pattern (sh, ch, bl, nd, a_e, ng, nk, tch, lp, ft, xt and the rest) shows exactly what it shows today.

3. Must keep working: the rule card after a miss, tile sounds, speech checking, tap mode, Spanish supports, rift locks, saved progress.

4. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-104: Forge try-again hints show the tile letters (ll, ff, ss, sk, st) instead of floss, sk_end and st_end."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Teacher Mode, Unlock All Levels, Mistveil Gorge. Tap a wrong choice on hill: the hint says 'Look at the "ll" sound, then try again.'
3. In Skyreach Bridge, miss a word on purpose: the hint reads the same as before (for example "u_e").

CLAUDE TESTS AFTER:
- Diff touches only the two hint lines, the helper and the session log.
- Browser: misses on hill (ll), cliff (ff), moss (ss), desk (sk), mist (st), match (tch) and cube (u_e) show those names.

---

## S-103 (first version, stopped): Start blends: stop failing blank and blink when read right

Status: stopped at step 2, no code changed (Dec 6). Replaced by the new S-103 in docs/STUDIO-PROMPTS.md. Do not run this version.
Goes with: Test 51 problem 1

Why: AI Studio's S-102 benchmark showed blank passing in only 1 of 4 voices, blink in 2 of 4 and the rune freng in 2 of 4, even though the rest of each word scored 92 to 100. The start-blend check fails any bl, cl, fr and similar blend when Azure's top guess for the first letter is the l or r that comes right after it, unless that letter scores 99. In blank the b and l run together, so Azure often guesses l for the b. A student who reads blank right is told it is wrong. This prompt first measures the scores, then lets a clean blend pass. Claude tested the rule on made-up results: blank, blink and freng pass, and lack for black, lank for blank, link for blink, back for black, bank for blank and rog for frog still miss.

PASTE INTO AI STUDIO:

```
Task S-103: stop the start-blend check from failing blank, blink and freng when they are read right. Do only this task.

Files to change: src/lib/speech.ts (the initial L-blend and R-blend check in scoreAzureWord only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, every other speech check (sh, ch, th, wh, ck, ng, nk, s-blends, end blends, vowels, silent e), src/lib/audio.ts, the battle engine, src/balance/, save data, voice fits.

1. Measure first. Change no code in this step. Run the multi-voice Azure benchmark (BUILD.md section 4 B, the same 4 profiles as S-102) and for every reading log: the lead consonant's score (effectiveCons[0]), Azure's top guess for the lead, the liquid's score (effectiveCons[1]) and top guess, the word accuracy, the heard text, and the outcome.
   Correct readings: blank, blink, cling, class, clutch, black, clap, frog, grab, and the runes freng, frung, fraff, grank, grong, clitch.
   Dropped-letter readings that must miss: lack for black, lank for blank, link for blink, lock for block, ling for cling, fog for frog, feng for freng, gab for grab.
   Put the table in the session log.

2. Set the cutoff from the table. Call it BLEND_LEAD_BLUR_FLOOR.
   Take every dropped-letter reading where Azure's top guess for the lead was the l or r. BLEND_LEAD_BLUR_FLOOR = the highest lead score among them, plus 5, rounded to a whole number, and never below 40 or above 60. If none of them had the l or r as the top guess, use 50.
   If any correct reading of blank, blink or freng that failed in step 1 has a lead score below BLEND_LEAD_BLUR_FLOOR, stop here: change no code, write the table and the reason in the session log, and tell Mr. Scott that Claude needs the numbers.

3. Code. In scoreAzureWord, in the initial L-blend and R-blend check, the lead branch is the "else if" that tests leadSc < leadFloor, mismatchedLead and leadSwallowedByLiquid. Add a constant BLEND_LEAD_BLUR_FLOOR with the number from step 2 and a comment naming S-103. Inside that branch, before it sets digraphSwapMiss, add:
   const leadBlurredIntoLiquid = leadSwallowedByLiquid && !heardSingleWord && liqSc >= 80 && (!liqTop || liqTop === expectedLiquid) && (w.accuracy || 0) >= 88 && leadSc >= BLEND_LEAD_BLUR_FLOOR;
   Set digraphSwapMiss, digraphBorderlineMiss, digraphExpected, digraphHeard and digraphScore only when leadBlurredIntoLiquid is false. Change nothing else in the blend check.

4. Run the benchmark from step 1 again with the change. Report in the session log: each correct reading (should now pass in at least 3 of 4 voices) and each dropped-letter reading (must still miss in all 4). If any dropped-letter reading now passes, undo step 3 and report.

5. Must keep working: speech checking for every word in Worlds 1 to 3 (the saved Azure results in tools/studio-tests/mic-fixtures in jimmaoscott-lang/rift-runners must score exactly the same), tap mode, Spanish supports, voice fits and Voice Check, rift locks, saved progress, the Balance Lab and Builder Mode.

6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-103: start blend check no longer fails a clean blend where Azure hears the first letter as the l or r (blank, blink, freng)." In BUILD.md section 4 C add one line: "Start blends: when Azure's top guess for the first letter is the l or r after it, the reading still passes if the l or r is clean (80 or more), the word scores 88 or more, Azure did not hear the dropped-letter word, and the first letter scores at least BLEND_LEAD_BLUR_FLOOR (S-103)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The session log shows the measurement table, the cutoff chosen, and the after results: blank, blink and freng pass in at least 3 of 4 voices, and every dropped-letter reading still misses.
3. Play a World 2 blend level for a minute: words read right still pass.

CLAUDE TESTS AFTER:
- Diff touches only speech.ts (blend check), BUILD.md and the session log.
- tools/studio-tests/mic_replay.mts on all fixtures, three modes: identical to Test 51.
- Made-up results: blank, blink and freng with a blurred lead above the cutoff pass; lack, lank, link, back, bank and rog still miss (tools/studio-tests/s103_trial.mts).
- Read the measurement table and check the cutoff math.

---

## S-102: Mistveil Gorge words and clips (World 3 Level 4, ng nk tch and double letters)

Status: tested (Test 51, Dec 6; built and synced as Studio 280360f). Follow-ups: S-103 to S-105
Goes with: CHECKLIST "W3-L4 Mistveil Gorge"; docs/WORD-PLAN.md "W3-L4"; DESIGN.md "World 3 Level 4"

Why: the word list for World 3 Level 4. Claude chose and checked it (tools/studio-tests/w3l4_list.py: 0 flags in word_check.py, planned-level mode). The level is short versus long: the locks are short vowel endings (ng, nk, tch, and ff ll ss), the other end blends and six silent e words come back as review with no lock, and each silent e word's tap choice is its short partner (hope: hop) so the contrast is heard. This prompt adds the words, the new clips and the level. The level borrows the Skyreach Bridge map, waves and creatures for now so the words can be heard and played. Its own map, the Sentinel Lens, the Mist Stalker (camo) and the Avalanche Ram come in later prompts, before any student reaches it.

PASTE INTO AI STUDIO:

```
Task S-102: add World 3 Level 4, "Mistveil Gorge", with the endings ng, nk, tch and double letters (ff, ll, ss). Do only this task. S-101 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (four rule clips), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L4_REAL_WORDS exactly as listed, one entry each: word, pattern, tiles, targetTileIdx, options, es. Each row below reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish. Where a row ends with vowelSound 'xx', set vowelSound to that value. Mark cognate: true on bank, tank, blank and class.
   long    ng      [l,o,ng]               2 [lang, ling]  largo
   thing   ng      [th,i,ng]              2 [thin, thick]  cosa
   song    ng      [s,o,ng]               2 [sang, sing]  canción
   king    ng      [k,i,ng]               2 [kin, kid]  rey
   ring    ng      [r,i,ng]               2 [rin, rip]  anillo
   wing    ng      [w,i,ng]               2 [win, wig]  ala
   hang    ng      [h,a,ng]               2 [hong, hing]  colgar
   sing    ng      [s,i,ng]               2 [sin, sip]  cantar
   lung    ng      [l,u,ng]               2 [lun, lug]  pulmón
   sting   ng      [st,i,ng]              2 [stin, stick]  picadura o picar
   cling   ng      [cl,i,ng]              2 [clin, clip]  aferrarse
   fang    ng      [f,a,ng]               2 [fong, fung]  colmillo
   length  ng      [l,e,ng,th]            2 [lenth, lent]  largo o longitud
   think   nk      [th,i,nk]              2 [thing, thick]  pensar
   thank   nk      [th,a,nk]              2 [thonk, think]  agradecer
   bank    nk      [b,a,nk]               2 [vank, bunk]  banco
   link    nk      [l,i,nk]               2 [ling, lip]  eslabón o enlace
   tank    nk      [t,a,nk]               2 [tang, tap]  tanque
   sink    nk      [s,i,nk]               2 [sing, sit]  hundirse
   rank    nk      [r,a,nk]               2 [rang, rat]  rango
   blank   nk      [bl,a,nk]              2 [vlank, blink]  en blanco
   blink   nk      [bl,i,nk]              2 [vlink, blank]  parpadear
   ink     nk      [i,nk]                 1 [in, it]  tinta
   chunk   nk      [ch,u,nk]              2 [chuck, chug]  trozo
   sank    nk      [s,a,nk]               2 [sang, sad]  se hundió
   match   tch     [m,a,tch]              2 [mash, mutch]  fósforo o partido
   catch   tch     [c,a,tch]              2 [cash, citch]  atrapar
   pitch   tch     [p,i,tch]              2 [pish, patch]  lanzar
   patch   tch     [p,a,tch]              2 [pash, pitch]  parche
   ditch   tch     [d,i,tch]              2 [detch, datch]  zanja
   hatch   tch     [h,a,tch]              2 [hash, hat]  escotilla
   fetch   tch     [f,e,tch]              2 [fesh, fed]  ir a traer
   notch   tch     [n,o,tch]              2 [nosh, not]  muesca
   latch   tch     [l,a,tch]              2 [lash, lap]  pestillo
   clutch  tch     [cl,u,tch]             2 [clush, club]  agarrar fuerte
   stitch  tch     [st,i,tch]             2 [stetch, statch]  puntada
   batch   tch     [b,a,tch]              2 [bash, bat]  tanda
   still   floss   [st,i,ll]              2 [stell, stall]  quieto o todavía   vowelSound 'll'
   well    floss   [w,e,ll]               2 [will, woll]  bien o pozo   vowelSound 'll'
   off     floss   [o,ff]                 1 [on, at]  apagado o fuera   vowelSound 'ff'
   tell    floss   [t,e,ll]               2 [tall, ten]  decir   vowelSound 'll'
   less    floss   [l,e,ss]               2 [loss, let]  menos   vowelSound 'ss'
   class   floss   [cl,a,ss]              2 [clash, clap]  clase   vowelSound 'ss'
   miss    floss   [m,i,ss]               2 [mess, mill]  extrañar o fallar   vowelSound 'ss'
   hill    floss   [h,i,ll]               2 [hall, hit]  colina   vowelSound 'll'
   shell   floss   [sh,e,ll]              2 [shall, shed]  concha   vowelSound 'll'
   grass   floss   [gr,a,ss]              2 [gross, grab]  pasto   vowelSound 'ss'
   spell   floss   [sp,e,ll]              2 [spill, spend]  hechizo o deletrear   vowelSound 'll'
   cliff   floss   [cl,i,ff]              2 [cuff, clip]  acantilado   vowelSound 'ff'
   moss    floss   [m,o,ss]               2 [mass, mob]  musgo   vowelSound 'ss'
   chill   floss   [ch,i,ll]              2 [chip, chat]  frío o escalofrío   vowelSound 'll'
   help    lp      [h,e,lp]               2 [held, hop]  ayudar
   gift    ft      [g,i,ft]               2 [gill, gap]  regalo
   left    ft      [l,e,ft]               2 [lift, let]  izquierda o se fue
   desk    sk_end  [d,e,sk]               2 [disk, dust]  escritorio
   next    xt      [n,e,xt]               2 [net, nest]  siguiente
   mist    st_end  [m,i,st]               2 [mitt, mix]  neblina
   Then add these six review words with no lock by copying their entries exactly from the earlier levels (same tiles, options and Spanish): cape, kite, ride (from W3_L1_REAL_WORDS), hope, note (from W3_L2_REAL_WORDS), cube (from W3_L3_REAL_WORDS).
   The pattern keys lp, ft, xt, sk_end and st_end are review only: they are not locks.
   Add W3_L4_RUNES (kind rune, azureRef = the rune itself), same row shape without Spanish:
   freng   ng      [fr,e,ng]              2 [fren, frog]
   sping   ng      [sp,i,ng]              2 [spin, spit]
   grong   ng      [gr,o,ng]              2 [gron, grog]
   veng    ng      [v,e,ng]               2 [ven, vet]
   frung   ng      [fr,u,ng]              2 [frun, frug]
   theng   ng      [th,e,ng]              2 [then, thud]
   grank   nk      [gr,a,nk]              2 [gran, grab]
   tenk    nk      [t,e,nk]               2 [teng, tep]
   nonk    nk      [n,o,nk]               2 [nong, nop]
   nank    nk      [n,a,nk]               2 [nang, nap]
   jonk    nk      [j,o,nk]               2 [jong, job]
   venk    nk      [v,e,nk]               2 [ven, vet]
   clitch  tch     [cl,i,tch]             2 [clish, clip]
   sputch  tch     [sp,u,tch]             2 [spush, spud]
   shatch  tch     [sh,a,tch]             2 [shash, shad]
   jotch   tch     [j,o,tch]              2 [josh, job]
   jetch   tch     [j,e,tch]              2 [jesh, jet]
   stetch  tch     [st,e,tch]             2 [stesh, step]
   fraff   floss   [fr,a,ff]              2 [frap, frat]   vowelSound 'ff'
   juff    floss   [j,u,ff]               2 [jug, jut]   vowelSound 'ff'
   zess    floss   [z,e,ss]               2 [zet, zed]   vowelSound 'ss'
   peff    floss   [p,e,ff]               2 [pet, peg]   vowelSound 'ff'
   thuss   floss   [th,u,ss]              2 [thud, thug]   vowelSound 'ss'
   vuss    floss   [v,u,ss]               2 [vud, vug]   vowelSound 'ss'
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   Add a Spanish meaning and an English definition line to src/data/ellSpanish.ts for every new real word that is not already in it, same shape as the other entries. Use the Spanish in the rows above.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all 169 there). Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (49): thing, song, ring, wing, hang, sing, lung, sting, cling, fang, length, think, thank, bank, tank, rank, blank, ink, chunk, sank, match, pitch, patch, ditch, hatch, fetch, notch, latch, clutch, stitch, batch, still, well, off, tell, less, class, miss, hill, shell, grass, spell, cliff, moss, gift, left, desk, next, mist.
   Choices (63): lang, ling, thick, sang, kin, rin, hong, hing, lun, stin, stick, clin, fong, fung, lenth, lent, thonk, vank, bunk, tang, rang, vlank, vlink, chuck, mutch, citch, pish, pash, detch, datch, hash, fesh, nosh, lash, clush, stetch, statch, bash, stell, stall, will, woll, tall, loss, clash, mess, mill, hall, shall, gross, spill, spend, cuff, mass, mob, held, gill, gap, lift, disk, dust, nest, mitt.
   Runes (24): freng, sping, grong, veng, frung, theng, grank, tenk, nonk, nank, jonk, venk, clitch, sputch, shatch, jotch, jetch, stetch, fraff, juff, zess, peff, thuss, vuss.
   Rune choices (28): fren, gron, grog, ven, frun, frug, thud, gran, teng, nong, nop, nang, jong, clish, spush, spud, shash, shad, josh, jesh, stesh, frap, frat, zet, pet, thug, vud, vug.
   Sounds: snd:ng (/ng/ as in sing), snd:nk (/ngk/ as in think), snd:lp, snd:ft, snd:sk, snd:xt (/kst/ as in next). Pure sounds with no schwa, made the same way as snd:nd and snd:mp (BUILD.md section 5).
   Sound aliases, no new audio: register snd:tch as a copy of the snd:ch entry, and snd:ff, snd:ll, snd:ss and snd:zz as copies of the snd:f, snd:l, snd:s and snd:z entries.
   Keep every existing clip exactly as it is (long, king, link, sink, blink, catch, chill, help, hope, note, cape, kite, cube and ride already have clips).
   Watch these:
   - Words that end in ng say one back-of-the-mouth sound and no hard g: sing is /sɪŋ/, never "sing-guh". The n choices (sin, kin, win, rin, lun, stin, clin, thin, fren, gron, frun, ven, then, gran) end in a clear n.
   - length is /lɛŋθ/ (l, e, ng, th). lenth ends in n then th (/lɛnθ/).
   - Every short o word, choice and rune says the short o of top (/ɑ/), including off, moss, notch, nosh, josh and mob. The only exceptions are the o words that end in ng (long, song, hong, fong, jong, nong, grong), which say the o of song (/ɔ/). tall, stall, hall and loss say the aw sound of tall (/ɔ/).
   - tch words and choices end in a crisp ch (/tʃ/). The sh choices (mash, cash, pish, pash, hash, fesh, nosh, lash, clush, bash, clish, spush, shash, josh, jesh, stesh) end in a soft sh (/ʃ/).
   - Every th in thing, thick, think, thank, thonk, theng, thud, thug, thuss, length and lenth is the quiet th (/θ/).
   - nk words say the ng hum and then a k: bank is /bæŋk/.

3. Four rule clips in the ui manifest, same voice and style as rule.endblend.v2:
   rule.ng.v1: "At the end of a word, n and g team up to make one sound, like in sing. The g stays quiet."
   rule.nk.v1: "At the end of a word, n and k make the ng sound and then a k, like in think. Say both."
   rule.tch.v1: "After a short vowel, t, c and h team up to make one ch sound, like in match. The t stays quiet."
   rule.floss.v1: "After a short vowel, a double f, l, s or z at the end makes just one sound, like in hill."

4. Level. Add W3_LEVEL4 by copying W3_LEVEL3, then change only these:
   id 'w3-l4', num 4, name 'Mistveil Gorge'
   headline 'Hold Mistveil Gorge'
   description 'A road winds along the bottom of a misty gorge, past a roaring waterfall. Hold the pass while you master the endings ng, nk, tch and double letters.'
   wordsSummary 'the endings ng, nk, tch and double letters (ff, ll, ss), with other end blends and silent e review, plus runes'
   rewardSummary 'Gorge endings sealed'
   nextLevelId undefined
   vowels ['ng', 'nk', 'tch', 'floss'] (the review words have no lock)
   runeRate 0.32
   realWords W3_L4_REAL_WORDS, runes W3_L4_RUNES
   Keep the W3-L3 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes: add W3_L4_CUTSCENES by reusing W3-L3's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Mistveil Gorge. Master the endings ng, nk, tch and double letters to hold the pass."
     victory: "Mistveil Gorge is sealed. The gorge endings are mastered."
     defeat: "The rift creatures flooded the gorge. Regroup and try again."
   Spanish for those three lines:
     "Desfiladero Velo de Bruma. Domina las terminaciones (ng, nk, tch) y las letras dobles para defender el paso."
     "El Desfiladero Velo de Bruma está sellado. Dominaste las terminaciones del desfiladero."
     "Las criaturas del rift inundaron el desfiladero. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL3.nextLevelId = 'w3-l4'. Add 'w3-l4' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels and Short Endings · Free Placement'. In MAP_URLS set 'w3-l4' to the W3-L3 map image for now.
   W3-L4 opens on the world map only after W3-L3 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 to 3 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the new real words and runes, plus these swaps that must miss: sin for sing, thin for thing, thin for think, thing for think, sing for sink, mash for match, cash for catch, hash for hatch, bash for batch, lenth for length, held for help, net for next, disk for desk. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-102: World 3 Level 4, Mistveil Gorge words (ng, nk, tch, double letters)". Update docs/DESIGN.md with the new level row. Add to Mr. Scott's decisions list in BUILD.md: "World 3 Level 4 (Mistveil Gorge) teaches the endings ng, nk, tch and double letters (ff, ll, ss) as its four locks, with the end blends lp, ft, xt, sk, st and six silent e words as review with no lock. Its word list is Claude's and must not change without Claude. It borrows the Skyreach Bridge map and waves until its own are built. (Dec 6)"

8. Sync now (this prompt adds audio). The word sprite grows by about 1.3 MB, so the sync stays well under 15 MB.
```

Done when (Mr. Scott checks):
1. Teacher Mode, Unlock All Levels. Mistveil Gorge shows on the World 3 map after Skyreach Bridge.
2. In the level, the Forge shows four locks: ng, nk, tch and the double letters.
3. Tap the speaker on sing, think, match, hill and the rune freng. sing ends with one hum and no hard g, think has the hum and then a k, match ends in ch, hill says "hil" with one l.
4. Tap the tiles of sing: the ng tile says the ng hum. Tap the tiles of hill: the ll tile says one l. Try the Slow button on help.
5. Miss "sing" on purpose: the card says the -ng rule with key word sing. Miss "hill": the card says the double l rule.
6. Spanish on: a word shows its Spanish meaning, and a rule card shows the Spanish tip.
7. Synced to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L4 matches tools/studio-tests/w3l4_list.py word for word (tap choices and Spanish included).
- Every W3-L4 word and choice has a clip; snd:ng, snd:nk, snd:lp, snd:ft, snd:sk, snd:xt, the aliases and the four rule clips exist; check:audio passes.
- Play the level headless at both sizes; tiles and rule cards call the right sound keys, including the ff, ll and ss tiles.
- Read the Azure benchmark results in the Studio session log.
- Next prompts: Mistveil Gorge map (Sync now), Sentinel Lens, Mist Stalker and Avalanche Ram, then waves and balance on the robot. The Lab needs a rule for battle orders before W3-L5.

---

## S-101: Teach the game the Mistveil Gorge endings (ng, nk, tch, double letters, end blends)

Status: tested (Test 51, Dec 6; Studio 11be3a6)
Goes with: CHECKLIST "W3-L4 Mistveil Gorge"; docs/WORD-PLAN.md "W3-L4"; S-102 comes right after

Why: Mistveil Gorge teaches the endings ng (sing), nk (think), tch (match) and the doubled endings ff, ll, ss (still), with the end blends lp, ft, xt, sk and st as review. The game has rule cards, sounds and speech checks for none of them. Today a student who says "sin" for "sing" would pass. This prompt changes code only. The words, clips and level come in S-102. Nothing a student sees in an existing level changes.

PASTE INTO AI STUDIO:

```
Task S-101: teach the game the endings ng, nk, tch, double letters (ff, ll, ss) and the end blends lp, ft, xt, sk and st. Code only. Do only this task. S-64 must already be built.

Files to change: src/data/level1.ts (PATTERN_RULES only), src/lib/speech.ts, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/audio.ts, the battle engine, src/balance/, src/data/placement.ts, audio files, save data, every existing pattern rule, Spanish tip and speech rule.

1. PATTERN_RULES: add these entries with exactly this text. (The clips named here arrive in S-102. Until then the game falls back to the computer voice for them. That is expected.)
   ng:  label '-ng ending', shortLabel 'ng', show '/ng/', word 'sing', ruleAudioId 'rule.ng.v1', ruleLine 'At the end of a word, n and g team up to make one sound. The g stays quiet.'
   nk:  label '-nk ending', shortLabel 'nk', show '/ngk/', word 'think', ruleAudioId 'rule.nk.v1', ruleLine 'At the end of a word, n and k make the ng sound and then a k. Say both.'
   tch: label '-tch ending', shortLabel 'tch', sound 'ch', show '/ch/', word 'match', ruleAudioId 'rule.tch.v1', ruleLine 'After a short vowel, t, c and h team up to make one ch sound. The t stays quiet.'
   floss: label 'Double ending (ff, ll, ss, zz)', shortLabel 'll', sound 'l', show '/l/', word 'hill', ruleAudioId 'rule.floss.v1', ruleLine 'After a short vowel, a double f, l, s or z at the end makes just one sound.'
   ff:  label 'Double f (ff)', shortLabel 'ff', sound 'f', show '/f/', word 'cliff', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   ll:  label 'Double l (ll)', shortLabel 'll', sound 'l', show '/l/', word 'hill', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   ss:  label 'Double s (ss)', shortLabel 'ss', sound 's', show '/s/', word 'moss', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   lp:  label '-lp blend', shortLabel 'lp', show '/lp/', word 'help'
   ft:  label '-ft blend', shortLabel 'ft', show '/ft/', word 'gift'
   xt:  label '-xt blend', shortLabel 'xt', show '/kst/', word 'next'
   sk_end: label '-sk blend', shortLabel 'sk', sound 'sk', show '/sk/', word 'desk'
   st_end: label '-st blend', shortLabel 'st', sound 'st', show '/st/', word 'mist'
   For lp, ft, xt, sk_end and st_end use ruleAudioId 'rule.endblend.v2' and the ruleLine of the nd entry ('Two consonants blend smoothly together at the end of a word, and you hear both sounds.'). The keys sk_end and st_end are named that way because sk and st already mean the start blends.
   Words that end in a doubled letter will set vowelSound to ff, ll or ss (S-64 already sends vowelSound to the rule card and to the target tile). Nothing else is needed for that.

2. Speech checking (src/lib/speech.ts). Change nothing that exists today.
   a. inferWordPatterns: add these keys for the target word t. ng when t ends in ng or ngth. tch when t ends in tch. floss when t ends in a vowel followed by ff, ll, ss or zz. nk, ft and the other end blends: change the end blend pattern to /(nd|mp|nt|nk|ft|lt|lp|xt)$/. sk_end when t ends in sk. st_end when t ends in a vowel followed by st.
   b. DEFAULT_PATTERN_FLOOR: add
      ng: { base: 50, min: 28, forbiddenSwaps: ['n', 'm'] },
      nk: { base: 48, min: 26, forbiddenSwaps: ['n'] },
      tch: { base: 70, min: 36, forbiddenSwaps: ['ʃ'] },
      floss: { base: 50, min: 28, forbiddenSwaps: [] },
      lp: { base: 42, min: 24, forbiddenSwaps: [] }, ft, xt, sk_end and st_end the same as lp.
   c. Final nasal check for ng and nk. In scoreAzureWord, in the consonant loop that holds the sh, ch, th, wh and ck branches, add one more branch right after the ck branch, modeled on it (same getDigraphProfile lookup, same grace handling, same observedDigraph and digraphDetail fields).
      It runs when cp.p is 'ŋ' and the target ends in ng, ngth or nk. The expected key is 'ng' for ng and ngth, 'nk' for nk. observedDigraph targetIpa is 'ŋ'.
      swapped = the top heard phoneme is n, m or ɲ and is not in the profile's allowedHeard.
      baseFloor = the profile's targetFloor, or 40 with grace, or 52. swapFloor = 66 with grace, or 70.
      It is a miss (digraphSwapMiss true; digraphBorderlineMiss true when not swapped and the score is 26 or more) when the score is under baseFloor, or when swapped and under swapFloor. Set digraphExpected, digraphHeard and digraphScore as the ck branch does.
      Result: "sin" for "sing", "thin" for "thing" and "thin" for "think" now miss.
      If Azure does not label the nasal as ŋ in these words, say so in the session log and leave the branch in place.
   d. tch needs no new branch: the existing ch branch treats a final ch as tʃ and tch words end in ch. The floss words and the end blends use the ordinary per-sound scoring.

3. Lock colors: in BattleHUD.tsx VOWEL_LOCK_STYLES add ng: LOCK_STYLE_PALETTE[2], nk: LOCK_STYLE_PALETTE[0], tch: LOCK_STYLE_PALETTE[4], floss: LOCK_STYLE_PALETTE[3].

4. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as nd:
   ng:  label '-ng Sound', soundTile 'ng', anchor 'sing', contrast 'sin', contrastPattern 'n', tip 'Let the sound hum in the back of your mouth and your nose. Keep the tip of your tongue down.', swapHint 'Finish with the back-of-the-mouth hum of sing, so it does not turn into the n of sin.'
   nk:  label '-nk Sound', soundTile 'nk', anchor 'think', contrast 'thing', contrastPattern 'g', tip 'Hum the ng in the back of your mouth, then pop a quick k.', swapHint 'Finish with a crisp k after the hum, so think does not turn into thing.'
   tch: label '-tch Sound', soundTile 'tch', anchor 'match', contrast 'mash', contrastPattern 'sh', tip 'Start with a quick t pop and slide into a crisp ch.', swapHint 'Finish with the crisp ch of chip, so match does not turn into mash.'
   floss: label 'Double Ending', soundTile 'll', anchor 'hill', contrast 'hit', contrastPattern 't', tip 'Say the last sound one time and hold it a moment so it rings clear.', swapHint 'Keep the last l, s or f clear before you stop.'
   lp: label '-lp Blend', soundTile 'lp', anchor 'help', contrast 'hell', contrastPattern 'l', tip 'Hold the l, then close your lips for a clean p.', swapHint 'Close your lips on the p at the end.'
   ft: label '-ft Blend', soundTile 'ft', anchor 'left', contrast 'let', contrastPattern 't', tip 'Let the f hiss, then tap a clean t.', swapHint 'Make sure both the f and the t come through.'
   xt: label '-xt Blend', soundTile 'xt', anchor 'next', contrast 'net', contrastPattern 't', tip 'Say k, s and t quickly with no vowel between them.', swapHint 'Make sure the k, the s and the t all come through.'
   sk_end: label '-sk Blend', soundTile 'sk', anchor 'desk', contrast 'deck', contrastPattern 'ck', tip 'Hiss the s, then finish with a dry k.', swapHint 'Hiss the s before the k so desk does not turn into deck.'
   st_end: label '-st Blend', soundTile 'st', anchor 'mist', contrast 'miss', contrastPattern 's', tip 'Hiss the s, then tap a clean t.', swapHint 'Tap the t after the s so mist does not turn into miss.'

5. Spanish (ellSpanish.ts), same shape as nd:
   ng:  labelEs 'Sonido final "-ng"'
        tipEs 'Deja que el sonido vibre en la parte de atrás de la boca y en la nariz. La "g" queda en silencio.'
        bridgeEs 'Es la "n" de "banco" o "tengo", pero al final de la palabra. Compara "sin" con "sing" y "thin" con "thing".'
   nk:  labelEs 'Sonido final "-nk"'
        tipEs 'Di el sonido "ng" en la parte de atrás de la boca y termina enseguida con una "k" clara.'
        bridgeEs 'Es la "n" de "banco" seguida de una "k". En inglés "bank" suena casi igual que "banco". Practica con "think", "sink" y "tank".'
   tch: labelEs 'Sonido final "-tch"'
        tipEs 'Las tres letras hacen un solo sonido "ch". La "t" no se dice por separado.'
        bridgeEs 'Suena como la "ch" de "chico" al final de la palabra, como en "match", "catch" y "pitch".'
   floss: labelEs 'Letras dobles al final ("ff", "ll", "ss")'
        tipEs 'Las letras dobles se dicen una sola vez. Mantén el sonido final claro antes de parar.'
        bridgeEs 'En inglés la "ll" suena como una "l" normal, sin la "y" de "calle". Practica con "hill", "well" y "still".'
   lp:  labelEs 'Combinación final "-lp"', tipEs 'Deja sonar la "l" y cierra con una "p" clara.', bridgeEs 'Pronuncia las dos letras al final, como en "help".'
   ft:  labelEs 'Combinación final "-ft"', tipEs 'Deja sonar la "f" y termina con una "t" clara.', bridgeEs 'Pronuncia las dos letras al final, como en "gift" y "left".'
   xt:  labelEs 'Combinación final "-xt"', tipEs 'Suena "kst". Junta la "k", la "s" y la "t" sin vocales entre ellas.', bridgeEs 'Escucha las tres consonantes al final de "next".'
   sk_end: labelEs 'Combinación final "-sk"', tipEs 'Haz una "s" larga y cierra con una "k" seca.', bridgeEs 'Pronuncia las dos letras al final de la palabra, como en "desk". En inglés no se agrega una "e" al final.'
   st_end: labelEs 'Combinación final "-st"', tipEs 'Haz una "s" y toca la "t" enseguida.', bridgeEs 'Pronuncia las dos letras al final, como en "mist".'

6. Must keep working: speech checking for every sh, ch, th, wh, ck, blend, short vowel and silent e word that exists today (same scores as before on the saved Azure results in tools/studio-tests/mic-fixtures), tap mode, Spanish supports, voice fits, rift locks, saved progress, the Balance Lab and Builder Mode. World 1, World 2 and World 3 Levels 1 to 3 play exactly as before.

7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-101: ng, nk, tch, double letters and end blends added to rule cards, speech checking, voice checks and Spanish tips." In BUILD.md section 4 C add a line for the new endings (ng and nk are checked for the n swap; tch rides on the ch check; double letters and the end blends use ordinary per-sound scoring). Add to Mr. Scott's decisions list: "The endings ng, nk, tch, ff, ll, ss and the end blends lp, ft, xt, sk, st are taught in World 3 Level 4 (Mistveil Gorge). A word with a doubled ending sets vowelSound to ff, ll or ss so its rule card and tile play the single sound. Keys sk_end and st_end mean the end blends; sk and st mean the start blends. (Claude, Dec 6, S-101)"
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play World 2 Level 4 and World 3 Level 3 for a minute: tiles, the Slow button and rule cards sound and look the same as before.
3. Nothing new shows yet. The new endings appear with S-102.

CLAUDE TESTS AFTER:
- Diff touches only the listed files.
- A small script feeds scoreAzureWord made-up Azure results: "sing" with a clear ŋ passes; "sing" heard as "sin" misses; "think" heard as "thin" and as "thing" miss; "match" heard as "mash" misses (ch branch); "hill" and "help" pass when read right; the same saved Azure results as before score exactly the same for sh, ch, th, wh, ck, blends and silent e words (tools/studio-tests/mic-fixtures).
- inferWordPatterns gives ng for sing and length, nk for think, tch for match, floss for hill, lp for help, sk_end for desk, st_end for mist; nothing new for words that exist today.
- getPatternRule returns the new entries; the sk_end entry plays the sound 'sk'.

---

## S-100: Power Plan fix round 2 (Lab only)

Status: built and checked in code (Studio 37949df, Dec 6)
Goes with: docs/balance-sweeps/2026-12-05-fix-round-2.md, CHECKLIST Power Plan step 2 "second fix round"

PASTE INTO AI STUDIO:

```
Task S-100: Balance Lab fix round 2 for Worlds 5 to 8. Lab only. Touch only these files: src/balance/sim.ts (one line), src/balance/bot.ts (one line), src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts, src/balance/powerPlanRunner.ts and src/components/PowerPlanPanel.tsx. Do not change the game's levels, towers, creatures, words, speech checking, Spanish supports or save data. Nothing a student sees may change.

1. Rail damage takes the physical resist, under Power Plan rules only.
   a. src/balance/sim.ts, in damageCreature: change
      } else if (dType === 'physical' && this.powerPlanRules) {
      to
      } else if ((dType === 'physical' || dType === 'rail') && this.powerPlanRules) {
   b. src/balance/bot.ts, in towerDamageMult: change
      : dType === 'physical' && activePowerPlanCtx
      to
      : (dType === 'physical' || dType === 'rail') && activePowerPlanCtx
   Change nothing else in sim.ts or bot.ts.

2. src/balance/planned/plannedDefs.ts: set these dmg values (and the Flamethrower burnDps). Change nothing else.
| Tower | Level 1 / 2 / 3 dmg | Specialty a / b dmg |
|---|---|---|
| flame | 15 to 12 / 21.6 to 17.3 / 30 to 24 | 32.2 to 25.8 (burnDps 21.4 to 17.1) / 47.2 to 37.8 |
| nova | 154.9 to 193.6 / 223 to 278.8 / 309.8 to 387.2 | 339.3 to 424.1 / 516.3 to 645.4 |
| photonspire | 20.2 to 16.2 / 29.1 to 23.3 / 40.4 to 32.3 | 41.6 to 33.3 / 63.5 to 50.8 |
| starfall | 35.7 to 30.6 / 51.4 to 44 / 71.3 to 61.1 | 75.3 to 64.5 / 150.5 to 129 |

3. src/balance/planned/plannedLevels.ts:
   a. In S98_WAVE_COUNT_FACTORS add one line after the w8-l2 line:
      'w8-l3': { riftwraith: 0.5, nullswarm: 0.5 },
      All other waves stay exactly as they are.
   b. In PLANNED_DEFAULT_BALANCE set these Hard / Expert numbers. Leave World 4, Normal and Easy as they are.
      w5-l1 0.206/0.231, w5-l2 0.304/0.35, w5-l3 0.268/0.273, w5-l4 0.299/0.285, w5-l5 0.33/0.376,
      w6-l1 0.297/0.27, w6-l2 0.231/0.272, w6-l3 0.437/0.428, w6-l4 0.354/0.318, w6-l5 0.277/0.3,
      w7-l1 0.386/0.418, w7-l2 0.54/0.531, w7-l3 0.545/0.494, w7-l4 0.107/0.115, w7-l5 0.21/0.183,
      w8-l1 0.448/0.437, w8-l2 0.305/0.35, w8-l3 0.332/0.45, w8-l4 0.378/0.4, w8-l5 0.27/0.25.

4. src/balance/powerPlanRunner.ts: a control run and 8 seeds for the alarm.
   a. Add a new mode 'control' to PowerPlanMode. It removes only 'archer' from the level's towers. Label: "Control: without Archer". Add it to POWER_PLAN_BATCH_MODES after 'no_flame'.
   b. Add export const POWER_PLAN_ALARM_SEEDS = [101, 202, 303, 404, 505, 606, 707, 808]. In runPowerPlan, when config.seeds is not given: mode 'tune' keeps POWER_PLAN_SEEDS (4 seeds); every other mode uses POWER_PLAN_ALARM_SEEDS.
   c. In formatPowerPlanPlainText, the summary line of each cell also shows the control run and, for every alarm run, the 75th-percentile plan, like this:
      no_rail 94W/80A 75th 88 | control 93W/84A 75th 85
      (75th = goodWinRate as a whole percent.) Keep everything else in the text the same.

5. src/components/PowerPlanPanel.tsx:
   a. Add a "Control (no Archer)" button next to "Without Flamethrower", same style, that calls startRun('control').
   b. Change both storage keys from _s98 to _s100, so Run all Worlds 5 to 8 starts fresh.

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. In BUILD.md, under Mr. Scott's decisions, add: "Power Plan Lab (Claude, Dec 5): Rail damage takes the physical resist under Power Plan rules; Hard rule 3 is judged against a control run without Archer, on 8 seeds."

Done when: lint and build pass; the Power Plan tab shows the Control button and opens with the new starting health numbers and no old results; Run all Worlds 5 to 8 lists 5 runs per level and difficulty (tune, without newest, without Rail, without Flamethrower, control); the game itself is unchanged; golden plans unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: diff against docs/balance-sweeps/r2-raw/scratch-r2.diff (same numbers, plus the control mode and seeds); golden plans unchanged; W7-L3 Hard at 0.545 without Flamethrower on 8 seeds reads about 80 (75th) as in the report. Then the full Worlds 5 to 8 run (Claude in a Sonnet chat, or Mr. Scott in the Lab), graded with the control rule.

---

## S-98: Power Plan Lab, Worlds 5 to 8 resize and wave fixes (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-98: Balance Lab numbers for Worlds 5 to 8. Lab only. Touch only src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts and, for step 4, src/components/PowerPlanPanel.tsx. Do not change sim.ts, bot.ts, the game's levels, towers, words or save data.

1. In plannedDefs.ts multiply every dmg value (all 3 levels and both specialties) by this factor, rounded to 1 decimal. Change nothing else: cryo 1.2, rocket 1.3, prism 1.3, plasma 1.5, drone 1.2, arclance 1.35, missile 1.9, starfall 1.4, fortress 1.25, nanite 0.8, nova 0.8, photonspire 0.8. Exact results:
| Tower | Factor | Level 1 / 2 / 3 damage | Specialty a / b damage |
|---|---|---|---|
| cryo | x1.2 | 33.8 to 40.6 / 48.7 to 58.4 / 67.7 to 81.2 | 72.9 to 87.5 / 123.6 to 148.3 |
| rocket | x1.3 | 24 to 31.2 / 34.6 to 45 / 48.1 to 62.5 | 28.3 to 36.8 / 91.9 to 119.5 |
| prism | x1.3 | 10.4 to 13.5 / 15 to 19.5 / 20.8 to 27 | 22.1 to 28.7 / 29.4 to 38.2 |
| plasma | x1.5 | 36.5 to 54.8 / 52.5 to 78.8 / 73 to 109.5 | 76 to 114 / 139.8 to 209.7 |
| drone | x1.2 | 9.1 to 10.9 / 13 to 15.6 / 18.1 to 21.7 | 17.1 to 20.5 / 35.2 to 42.2 |
| arclance | x1.35 | 28.7 to 38.7 / 41.3 to 55.8 / 57.3 to 77.4 | 62.5 to 84.4 / 93.8 to 126.6 |
| missile | x1.9 | 37.9 to 72 / 54.6 to 103.7 / 75.8 to 144 | 75.8 to 144 / 142.7 to 271.1 |
| starfall | x1.4 | 25.5 to 35.7 / 36.7 to 51.4 / 50.9 to 71.3 | 53.8 to 75.3 / 107.5 to 150.5 |
| fortress | x1.25 | 127.2 to 159 / 183.2 to 229 / 254.4 to 318 | 271.4 to 339.2 / 466.4 to 583 |
| nanite | x0.8 | 25.2 to 20.2 / 36.3 to 29 / 50.5 to 40.4 | 55.5 to 44.4 / 88.3 to 70.6 |
| nova | x0.8 | 193.6 to 154.9 / 278.8 to 223 / 387.2 to 309.8 | 424.1 to 339.3 / 645.4 to 516.3 |
| photonspire | x0.8 | 25.3 to 20.2 / 36.4 to 29.1 / 50.5 to 40.4 | 52 to 41.6 / 79.4 to 63.5 |

2. In plannedLevels.ts change wave groups after they are built, for these levels only. Counts are rounded, never below 1.
   w7-l4: sandwraith x0.4, shadowtwin x0.4, glyphwisp x0.5; every crystalspider group becomes gildedbeetle with count = original count divided by 3, rounded up.
   w8-l1: sandwraith x0.4, riftwraith x0.4, shadowtwin x0.5, vaultdrake x0.5.
   w8-l2: riftwraith x0.5, vaultdrake x0.5, nullswarm x0.5.
   Waves of all other levels must stay exactly as they are now.
3. Set these starting health numbers (Hard / Expert). Leave World 4, Normal and Easy as they are.
   w5-l1 0.206/0.231, w5-l2 0.304/0.328, w5-l3 0.268/0.231, w5-l4 0.253/0.266, w5-l5 0.384/0.40,
   w6-l1 0.244/0.252, w6-l2 0.231/0.251, w6-l3 0.370/0.354, w6-l4 0.300/0.300, w6-l5 0.258/0.254,
   w7-l1 0.37/0.354, w7-l2 0.50/0.45, w7-l3 0.60/0.58, w7-l4 0.12/0.115, w7-l5 0.178/0.155,
   w8-l1 0.38/0.37, w8-l2 0.355/0.33, w8-l3 0.44/0.367, w8-l4 0.493/0.493, w8-l5 0.255/0.265.
4. Saved Power Plan results from before this change must not be reused: change both saved-results storage keys in PowerPlanPanel.tsx (add "_s98") so Run all Worlds 5 to 8 starts fresh.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; the Power Plan tab opens with the new starting health numbers and no old results; the game itself is unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: compare plannedDefs and wave counts to this prompt; golden plans unchanged.

---

## S-99: Lab Size Check uses Power Plan rules; Tune gets 6 tries (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-99: two Balance Lab fixes. Lab only.

1. src/balance/sizeCheck.ts: when planned towers are included, use buildPowerPlanDefenders(true) from planned/plannedLevels.ts as extraDefenders (instead of PLANNED_DEFENDERS), and pass powerPlanRules: true to every simulateBattle call in this file. When planned towers are not included, behave as now.
2. src/balance/powerPlanRunner.ts: change POWER_PLAN_TUNE_MAX_TRIES from 4 to 6. Keep the early stop.
3. Do not change sim.ts, bot.ts or any level or tower numbers. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; Size Check with "Include planned towers" on runs; Tune can show up to 6 tries.
```

CLAUDE TESTS AFTER: Size Check on w3-l1 Deep Lurker matches Claude's scratch run.

---

## S-97: Power Plan robot, Worlds 5 to 8 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 "Worlds 5 to 8 on the robot"

Why: same as S-96 for the rest of the game, so the whole 8-world curve can be checked in the Lab.

PASTE INTO AI STUDIO:

```
Task S-97: add Worlds 5 to 8 stand-in levels to the Power Plan Lab tab from S-96. Lab only; nothing new appears in the game.

1. Read tools/power-plan/power_plan_spec.py (LEVELS, NEW_DEF, NEW_CR) in the jimmaoscott-lang/rift-runners repo. For every World 5 to 8 level, build a stand-in level in src/balance/planned/plannedLevels.ts the same way S-96 built World 4: today's built maps as stand-ins (reuse each map no more than twice per world), the towers available by that level, its creatures, start crystals and economy (reading pay x1.15 per world after World 3, kill cap 40 x the same factor).
2. Waves: 7 waves per level. Use the creature mix that power_plan_spec.py lists for the level; wave health climbs 1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6 (the World 1 pattern), new creatures scout alone in their first wave.
3. Starting health number per difficulty: 0.30 Expert, 0.30 Hard, 0.40 Normal, 0.25 Easy. The Tune button from S-96 finds the real numbers.
4. In the tab, add a "Run all Worlds 5 to 8" button (Hard and Expert, 4 seeds, tune then alarm) that saves progress after each level, so closing the tab does not lose finished levels. Copy results works as in S-96.
5. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the four worlds show in the tab; each level runs; Run all can be stopped and resumed; nothing changed for students.
```

CLAUDE TESTS AFTER: Mr. Scott pastes the Copy results text into a short Claude chat (Sonnet). Claude reads ramp, alarms and dead towers per world and says which planned towers to resize.

---

## S-96: Power Plan robot, World 4 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 (moves Claude's scratch robot runs into the Lab, Dec 5)

Why: the robot runs Claude did on its own computer (about an hour of Claude time each) can run in the Lab in Mr. Scott's browser for free.

PASTE INTO AI STUDIO:

```
Task S-96: add World 4 stand-in levels and a Power Plan tab to the Balance Lab. Lab only: students never see these levels, and the real level list, LEVEL_ORDER, title page and save data do not change.

Read these files in the jimmaoscott-lang/rift-runners repo first: tools/power-plan/w4_patch.py, w4_waves.json, second_answers_patch.py, robot_knows_patch.py, fix.ts, rerun.py, w4x.ts, and docs/balance-sweeps/2026-12-05-step2-size-check.md.

1. In src/balance/planned/plannedLevels.ts, build levels w4-l1 to w4-l5 exactly as w4_patch.py does: the map each borrows, defenders available, waves and start crystals from w4_waves.json, lockedSpecs (harpoon a, laser a, mortar a), the World 4 economy (reading pay x1.15, kill cap 46 a wave).
2. Model the second answers from second_answers_patch.py: Overcharge Beam (Tesla specialty b) pierces armor; Grounding Nets pull a flier inside the Net Launcher's reach to the ground for 2.5 seconds, at most once every 5 seconds; while grounded it counts as a ground creature for every tower. Teach the robot to pick them (robot_knows_patch.py). Lab sim only.
3. Fix D (fix.ts): for these Lab runs, built towers with range over 8.6 have damage divided by the reach ratio in fix.ts. Planned towers are not cut again.
4. Add a "Power Plan" tab to BalanceLabScreen (builder access only). For a chosen W4 level and difficulty: Run (4 seeds: 101, 202, 303, 404) showing best plan, 75th-percentile plan win % and Anchor %, the ramp target, and the towers in each best plan. Buttons: "Without newest tower", "Without Rail Turret", "Without Flamethrower" (the leave-one-out alarm), and "Tune to ramp" (the search in rerun.py, up to 4 tries). "Copy results" copies everything as text.
5. Run it in a Web Worker so the screen does not freeze. Save each finished run so a refresh does not lose it.
6. Kill report for the robot: in the Lab sim (src/balance/sim.ts), count kills per weapon and creatures that got past, the same way S-90 counts them in CanvasBattleEngine.ts (reuse the S-90 counting rules and names from src/lib/metrics.ts). Add them to the sim result. For each Run, show the best plan's kills by weapon and what got past (average over its seeds), in the same short format as the student Level Report, and include them in Copy results. Kills alone mislead (a tower near the Anchor gets last hits on creatures others wore down), so also show, per weapon: damage dealt (count the health each hit removes, inside damageCreature) and its share of all damage, damage per crystal spent on that weapon, and where each tower stands along the trail (0 = rift, 1 = Anchor, from the nearest trail point to its spot). Support towers (Frost, Net, Gravity, Golem) show creatures slowed or held, as in S-90. Sort the list by damage share. Lab only; the game's own tracking and the student Level Report do not change.
7. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: W4-L1 Expert at health 0.311 on 4 seeds shows about 100 win / 87 Anchor for all towers and about 60 / 50 without Rail Turrets (Claude's numbers; within 8 points is fine); the best plan's kills, damage share, damage per crystal and trail position by weapon, and what got past, show for each Run and in Copy results; the five W4 levels never show outside the Lab; golden plans for Worlds 1 to 3 unchanged.
```

CLAUDE TESTS AFTER: compare a few cells with docs/balance-sweeps/2026-12-05-step2-size-check.md.

---

## S-95: Planned towers and creatures for the Lab only (Worlds 4 to 8)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2

Why: the Lab needs the planned towers and creatures to test them. They must never show in the game until their level is built.

PASTE INTO AI STUDIO:

```
Task S-95: add the planned towers and creatures as Lab-only data.

1. Read tools/power-plan/power_plan_spec.py (NEW_DEF, NEW_CR), tools/power-plan/scale.json and tools/power-plan/w4_patch.py in the jimmaoscott-lang/rift-runners repo.
2. Create src/balance/planned/plannedDefs.ts with every planned defender. Numbers: power_plan_spec.py values times its scale.json factor (dmg, dps, burnDps), the same way w4_patch.py does. Each reuses a built defender's code through a "behavior" field (flak, flame, mortar use the Ember code; harpoon the Rail code; laser the Tesla code; fog the Spike Pit code; net the Frost code), keeps its own damage type and air rules (Flak hits fliers only; Flamethrower, Mortar, Fog hit ground only; Harpoon x1.6 on fliers). Net Launcher prices: 88, upgrades 62 and 92, specialties 145.
3. Create src/balance/planned/plannedCreatures.ts the same way from NEW_CR.
4. These files are imported only by the Balance Lab and its worker. The game's DEFENDERS, CREATURES, Loadout, Arsenal and Rift Intel must not list them.
5. Add a checkbox "Include planned towers" to the S-94 Size Check. When on, planned towers and creatures appear in its lists.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: Size Check with planned towers shows Flak about 1.9 damage per crystal on Gull Swarm-type fliers and Mortar about 2.4 on ground streams (Claude's numbers, within 20%); no planned tower or creature appears anywhere students can reach.
```

CLAUDE TESTS AFTER: grep the built game bundle for planned tower names outside the Lab chunk.

---

## S-94: Tower Size Check in the Balance Lab (builder only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2; docs/balance-sweeps/2026-12-05-step2-size-check.md

Why: Claude's size check (one tower alone against a stream of creatures) found Flak and Mortar at half strength. It runs in seconds. In the Lab, Mr. Scott can rerun it any time without Claude credits.

PASTE INTO AI STUDIO:

```
Task S-94: add a "Size Check" tab to the Balance Lab (BalanceLabScreen.tsx), visible only with builder access like the other Lab tools.

Read tools/power-plan/size.ts and tools/power-plan/net.ts in the jimmaoscott-lang/rift-runners repo; copy their method exactly.

1. Damage check: pick a level (map), a creature, a count (default 12) and a gap in seconds (default 1.2), and tick the towers to test. For each tower and each form (Level 3, specialty a, specialty b): place one tower alone at each legal spot from samplePlacementSpots(level, 70), fully upgraded before Wave 1 (start crystals 5000), one wave of that creature with health x200 (overrideBalanceScale 200) and Anchor damage 0, so the whole stream walks the trail. Count all damage dealt (wrap damageCreature). Keep the best spot. Show damage, crystals spent, and damage per crystal.
2. Support check (for Frost Totem and slow towers): partner tower at its best spot, then the support tower at each spot; show extra partner damage per support crystal.
3. A "Run all maps" button repeats the check on every built map and shows the average per tower.
4. "Copy results" copies the table as text.
5. Run it in the Lab Web Worker so the screen does not freeze. Change nothing in sim.ts behavior, the robot or any level numbers.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the tab runs a 12-tower check on one map in under a minute; Copy results works; students cannot reach it; Lab golden plans unchanged.
```

CLAUDE TESTS AFTER: run size.ts on the same map and compare a few rows.

---

## S-92: Level report hide and show setting, side panel totals

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"; mockups approved Dec 5 (Design canvas "Rift Runners Wave Report Mockups")

PASTE INTO AI STUDIO:

```
Add a large, easy-to-see "Hide report" button at the top right of the Level Report. Tapping it hides the report and saves the choice with the student's progress, so later levels skip it too. The default is on. When the report is hidden, show a "Show level report" button at the bottom of the end screen; tapping it opens the report and turns the setting back on. Also show each weapon's all-time count as "Total" plus the number in the weapons side panel, and when a student taps a placed tower during a level, show "Kills" plus that tower's count for this level.
```

CLAUDE TESTS AFTER:
- Setting saved with progress, default on; Show level report turns it back on.
- No balance, timing or crystal values changed.

---

## S-91: Level report screen (win and loss, before the cutscene)

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"; mockups approved Dec 5

PASTE INTO AI STUDIO:

```
Using the counts from the last change, show a Level Report after every level ends, win or loss, before the cutscene. It never appears during a wave. Keep the battlefield frozen with all placed towers and put one dark see-through layer over it (about 70% dark). Show the report cards solid on top. Short words for low readers, no sentences. Title "You win!" or "Try again!" plus the world, level and difficulty. Left card "This level": one row per weapon used, icon first, small name, then a big number labeled "Kills", "Slow" or "Stop", sorted most to least. Right card "Got past", only if something got through: creature icon, name, big number; tapping a row opens that creature's existing intel card. No hints or tower suggestions. Keep the existing mastery summary on this screen. Buttons: on a win "Next" (goes to the cutscene); on a loss "Map" (opens the level select: the title page level cards for now, the world map once it is built) and "Play again". No narrator audio.

While the Level Report or end screen is showing, stop the battle animation loop and show the battlefield as a frozen still image. Free any creature and effect objects from the finished level before the cutscene starts.
```

CLAUDE TESTS AFTER:
- Report only at level end; battle loop stopped behind it; no change to wave timing.

---

## S-90: Kill and leak tracking (data only)

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"

PASTE INTO AI STUDIO:

```
Add kill tracking to Rift Runners. Count kills per weapon type for the current level and all time per student. Save the all-time counts with the student's progress so they carry between devices. For support towers that slow or hold creatures (Frost Totem, Golem, and any future slow or block tower), count creatures slowed or held instead, since they rarely land the final hit. Also count which creature types get through to the anchor during the level, and how many of each. Do not change any balance, damage, timing, or crystal values. No visible changes yet except a debug log of the counts at the end of each level.
```

CLAUDE TESTS AFTER:
- git diff: counting only; Balance Lab results unchanged on one known level.

---

## S-89: World 3 Expert harder, two health numbers (robot fix plan step 7, first part)

Status: built and synced (Studio c997ad9; diff checked: only the two numbers, BUILD.md and the log)
Goes with: docs/BOT-FIX-PLAN.md step 7; Mr. Scott's Expert playtests Dec 4; data in docs/balance-sweeps/2026-12-04-step7-w3-expert.md

Why: Mr. Scott won every World 3 Expert level on the first try (Skyreach Bridge with 17 of 20 Anchor). World 1 and 2 Expert feel good and stay as they are. Claude ran the fixed robot (v2.8) on 8 Lab seeds per health number. Skyreach Bridge Expert has room: 0.35 to 0.38 drops the robot's best plan from 91 to 78 Anchor on fresh rolls (ramp target 80) and it still wins 99%. Stonewatch Pass Expert has little room: 0.30 to 0.31 drops it from 81 to 72 Anchor and it still wins 93%; 0.32 falls to 75% wins. Dawnbreak Terrace (W3-L1) Expert has no room on the robot (best plan already wins only 86% at 0.40), so it stays until Mr. Scott plays it again. Game numbers only; no Lab or robot change in this prompt.

PASTE INTO AI STUDIO:

```
Task S-89: make World 3 Expert a little harder. Do only this task.

Files to change: src/data/level1.ts (two numbers), BUILD.md, docs/SESSION-LOG.md. Leave every other file alone.

1. In src/data/level1.ts, level 'w3-l2' (Stonewatch Pass): change balance.expert from 0.30 to 0.31. Leave easy, normal and hard as they are.
2. In src/data/level1.ts, level 'w3-l3' (Skyreach Bridge): change balance.expert from 0.35 to 0.38. Leave easy, normal and hard as they are.
3. Change nothing else: no wave lists, no creature or defender numbers, no other level, no Lab or robot code (src/balance/ stays as it is). Level 'w3-l1' keeps expert 0.40.
4. In BUILD.md, "Mr. Scott's decisions", add: "World 1 and 2 Expert stay where they play now (Mr. Scott's playtest, Dec 4). World 3 Expert gets harder: Stonewatch Pass Expert 0.31, Skyreach Bridge Expert 0.38 (S-89). Dawnbreak Terrace Expert stays 0.40 until Mr. Scott plays it again. The robot fix plan step 8 (Rail question) waits until after this playtest."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: speech checking, tap mode, word audio, Spanish supports, save data and win badges, the Rail limit of 3, the 8% health spread, Teacher Mode playtest buttons, Balance Lab (it will now show Stonewatch Pass Expert below the old Expert ceiling line; that is expected).

Done when:
- w3-l2 balance is { easy: 0.20, normal: 0.44, hard: 0.28, expert: 0.31 }.
- w3-l3 balance is { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.38 }.
- No other file in src/ changed.
- Lint and build pass; BUILD.md decision added; session log entry added.
- Sync to GitHub (this is the whole batch).
```

CLAUDE TESTS AFTER:
- git diff of the sync: only the two numbers in src/data/level1.ts plus BUILD.md and the log.
- `golden_plans.ts check golden_9fe0712.json`: only w3-l2 and w3-l3 Expert lines may move.
- `w3x.ts` on w3-l2 Expert 0.31 and w3-l3 Expert 0.38, 8 seeds, matches the table in the step 7 sweep file (W3-L2 93W/72A, W3-L3 99W/78A).
- Mr. Scott plays Stonewatch Pass and Skyreach Bridge Expert (tries to a first win, Anchor left, towers used) and Dawnbreak Terrace Expert once more (Anchor left).

---

## S-88: Small random spread in creature health, game and Lab together (robot fix plan step 6)

Status: tested (passed, Test 50, Studio 9fe0712)
Goes with: docs/BOT-FIX-PLAN.md step 6 (idea 57, Fable R4); data in docs/balance-sweeps/2026-12-04-step6-health-spread.md

Why: Every creature of one type has exactly the same health. When a tower's hit lands right at that number, a 1% health change flips every one of them from one hit to two at once, and the result jumps (37 Anchor points in one 1% step with 3 Piercing Rails on Skyreach Bridge Expert). A spread of 8% either way softens that to 20 points. Claude tested it on a scratch copy of f257463: Lab random plans win moves 0.8 points on average (largest 2.5), so no level needs retuning because of it. One prompt, then sync.

PASTE INTO AI STUDIO:

```
Task S-88: small random spread in creature health, in the game and the Lab together. Do only this task.

Reference code: tools/studio-tests/step6_patch.py in the jimmaoscott-lang/rift-runners repo (read only). Claude ran it on a scratch copy of this repo. Copy its sim.ts logic exactly, in the same order, without the process.env switch; the order of random draws decides the numbers Claude checks.

Files to change: src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts, labRunner.ts, testPlans.ts, labExtras.ts, every level, wave, tower and creature number, the difficulty dials, words, speech, audio, save data, the Spanish supports.

1. src/data/level1.ts: add and export
   export const CREATURE_HEALTH_SPREAD = 0.08;
   with the comment: "Each creature's health is multiplied by a random number from 1 - spread to 1 + spread when it spawns. Bosses and split children get no roll (Mr. Scott's robot fix plan step 6, S-88)."

2. src/game/CanvasBattleEngine.ts, spawnCreature: add a fifth parameter isSplitChild = false. Inside, before scaledHp:
   const spreadRoll = Math.random();
   const spread = (cfg.isBoss || isSplitChild) ? 1 : 1 + (spreadRoll * 2 - 1) * CREATURE_HEALTH_SPREAD;
   Multiply the existing product inside Math.round(...) by spread, as the last factor. hp and maxHp both use the new scaledHp.
   In the split code (cfg.splitsInto, where childHpMult is worked out) pass true as the fifth argument. Do not change childHpMult. Leave the wave spawn and the Cinder Imp summon calls as they are (they get a roll).

3. src/balance/sim.ts, the same change with its own random stream:
   a. Next to "private readonly rng: () => number;" add "private readonly hpRng: () => number;".
   b. Right after "this.rng = createRng(input.seed ?? 1);" add
      this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);
   c. spawnCreature: fifth parameter isSplitChild = false. Draw "const spreadRoll = this.hpRng();" on every call, bosses and split children included, then the same spread line as step 2 and the same last factor inside Math.round. Never use this.rng for the spread; word rolls and lanes must not shift.
   d. Pass true as the fifth argument in the split code.

4. src/balance/labTypes.ts: raise LAB_ROBOT_VERSION to 'v2.8 (S-88, Dec 4 2026)'. The robot did not change, but the battle did, so Lab numbers before and after must not be compared.

5. Health bars still show the share left of each creature's own maxHp. No screen shows health numbers today; do not add any.

6. Expected: Lab numbers move by about 1 point on average, up to about 3. That is correct. Do not change any level, wave, health, crystal or target number because of it.

7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-88: creature health varies 8% either way (bosses and split children excluded), game and Lab; robot v2.8." In BUILD.md add under Mr. Scott's decisions: "Dec 4: each creature's health varies at random by up to 8% either way when it spawns, in the game and the Lab. Bosses and creatures born from a split get no roll (robot fix plan step 6, S-88)."

Done when:
- Lint and build pass.
- In the game, Normal on Level 1 and one World 3 level: creatures of one type no longer all die to the exact same number of hits; health bars look normal; bosses are unchanged.
- The Lab header says Robot v2.8.
- Only the six files above changed.
- Sync now.
```

CLAUDE TESTS AFTER: diff touches only the six files. `s87_cells.ts` on the real Studio at Lab seeds 101 and 202 matches docs/balance-sweeps/step6-raw/sp08_101.txt and sp08_202.txt exactly (any gap means the draw order differs; trace it). Golden plans check: the 21 MOVED lines in step6-raw/golden_08.txt and no others; then re-save the golden set for the new build. In the browser, W1-L1 and W3-L3 at both sizes: read maxHp of 20 creatures of one type from the engine (spread within 0.92 to 1.08 of the base), bosses exact, Rift Splitter children (Wisps) carry the parent's health, health bars full at spawn, no page errors. Then play one level per world (Mr. Scott, by hand).

---

## S-85: Robot picks counters from the game's damage numbers (robot fix plan step 5, part 1)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (ideas 21, 22); data in docs/balance-sweeps/2026-12-04-step5-habits.md

Why: The robot chooses towers from hand-written lists and bonuses. A hidden "armor needs a Rail or Acid" rule made every random plan on every Rail level buy a Rail. Claude tested a version that works out each tower's damage per crystal from the tower and creature numbers, using the same armor and resist math as the battle sim, on a scratch copy of 1326f08. New towers then need no robot edits. Run order: S-85, S-86, S-87, then sync once.

PASTE INTO AI STUDIO:

```
Task S-85: the Lab robot picks counters from the game's damage numbers. Lab only. Do only this task. No game change.

Reference code: tools/studio-tests/step5_patch.py in the jimmaoscott-lang/rift-runners repo (read only). Claude ran it on a scratch copy of this repo. It holds TypeScript inside Python strings, each piece behind a switch such as __H('ctr'). This task uses only the pieces behind 'ctr', 'arm5' and 'soft', always on. Do not add globalThis switches. Copy the logic exactly, in the same order; the order of random draws decides the numbers Claude checks.

Files to change: src/balance/bot.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labRunner.ts, src/balance/testPlans.ts, src/balance/labExtras.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.5 (S-85, Dec 4 2026)'.

2. bot.ts: add the helper functions from the reference (S5_DMG_TYPE, s5Top, s5Cost, s5HitsAir, s5Mult, s5Power, s5Shreds, s5Effect, s5IsDamage, s5IsPack, s5IsFastAnswer, s5StopsRegen). Give them plain names if you like, for example towerDamageMult and towerPowerPerCrystal. Skip s5Support (not used). In short: s5Mult is the damage share the sim's damageCreature lets through (armor unless the tower pierces or is acid, the matching resist, never under 0.22, and 0 when the tower cannot hit a flier). s5Power is level 3 damage per second divided by the crystals to reach level 3, with splash, chain and trail area counted against packs.

3. getTowerEffectiveness(type, creatures, preferMulti) returns s5Effect(type, creatures, preferMulti) * 10. Remove the old body and its hand bonuses (support 0.45, gravity 0.65, multi 1.35 and 1.1, fast pack 1.35, Rail and Acid armor 1.45 and 1.25, regen 1.45, flier 1.15).

4. pickWeightedCounterType: after scoring, keep the counters that score at least 45% of the top score and pick one at random with chance in proportion to its score (one rng() draw, walk the list in score order). This replaces the old "top 72% plus 62% best" rule.

5. generateRandomGenesMrScott, the wave loop, step 2 (armor). Replace both blocks (heavy armor, then armored) with the reference block behind __H('ctr'), using 0.5 as the line (the 'arm5' value): for the heavy armor list, then the armored list, the wave is answered when an owned tower's level stats crack armor (s5Shreds) or an owned damage tower lets through at least 50% against every creature in that list. If not answered, add the pickWeightedCounterType choice for that list, with preferMulti false, from the damage towers that were not at their field limit when the step began (the list is made once, before the heavy armor check).

6. Same function: the regen pool is towers whose damage is fire or acid, or whose specialty a has burnDps. The swarm pool is damage towers with s5IsPack. The fast pack pool is towers whose level 3 stats have hold, foam, or chain above 1. Everything else in the wave loop stays as it is.

7. generateRandomGenes (the old 'current' robot, not used by the Lab) may keep its own rules.

8. Expected: random plans win moves on most levels, in World 1 too. That is correct. Do not change any level, wave, health, crystal or target number because of it. Claude retunes every level once after step 5 (robot fix plan step 7).

9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-85: robot picks counters from the damage numbers (robot v2.5)." In BUILD.md add under Mr. Scott's decisions: "Dec 4: the Lab robot works out counters from the tower and creature numbers with the sim's own armor and resist math. No hand lists and no Rail or Acid bonus (S-85)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Stonewatch Pass, press Run: the header says Robot v2.5 and the run finishes.
3. Go straight on to S-86. Sync after S-87.

CLAUDE TESTS AFTER: together with S-86 and S-87 (see S-87).

---

## S-86: Robot builds a kill zone first and spends its leftovers (robot fix plan step 5, part 2)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (idea 20, and the leftover crystals found Dec 4); S-85 must be built first

Why: Mr. Scott builds his kill zone first; the robot did that in 7 of 10 plans and often put its first two towers elsewhere. And once every tower in its plan was maxed, the robot stopped spending (Skyreach Bridge Easy left 1,337 then 2,190 crystals in the last two waves). On the scratch copy, kill zone first raised random plans win 3 to 10 points on most cells, and reserve towers cut unspent crystals about in half.

PASTE INTO AI STUDIO:

```
Task S-86: the Lab robot builds its kill zone first and spends its leftover crystals. Lab only. Do only this task. S-85 must be built first. No game change.

Reference code: tools/studio-tests/step5_patch.py in the jimmaoscott-lang/rift-runners repo (read only). This task uses only the pieces behind 'kz' and 'leftover', always on, no globalThis switches. Do not add the pieces behind 'slow' or 'finish' (Claude tested them and dropped them). Copy the logic exactly, in the same order of random draws.

Files to change: src/balance/bot.ts, src/balance/sim.ts (the Lab's battle sim only), src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: the game engine (CanvasBattleEngine and everything students play), src/balance/labRunner.ts, src/balance/testPlans.ts, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.6 (S-86, Dec 4 2026)'.

2. Kill zone first (bot.ts, generateRandomGenesMrScott):
   - useKillbox = rng() < 0.9 (was 0.7).
   - addTower: when useKillbox is true, every tower goes through pickSpot (the kill zone), the first two included. When useKillbox is false, keep today's rule (first two towers 55% pickDiverseRailSpot). In code: useKillbox ? pickSpot(kind) : (genes.length < 2 && kind is tower && rng() < 0.55 ? pickDiverseRailSpot(false) : pickSpot(kind)).

3. Reserve towers (bot.ts, generateRandomGenesMrScott):
   - maxTowers gets 3 more: Math.min(spots, (12, 14 or 16 as today) + 3).
   - In the step 5 spend loop only, the "genes.length < maxTowers" check becomes "genes.length < maxTowers - 3", so ordinary buying is unchanged.
   - After the late upgrade pass and before the return, add up to 3 reserve towers exactly as the reference does: pickWeightedCounterType among damage towers not at their field limit, against every creature in the level, preferMulti when any wave has a swarm; spot from pickSpot; addTowerAtSpot with buyBeforeWave, lv2Wave, lv3Wave and specWave all set to the last planned wave, spec from chooseSmartSpec, interleaveImmediate true. Mark the gene reserve: true. Stop early when no tower can be added.
   - Add reserve?: boolean to InternalTowerGene and to TowerPlanItem in sim.ts. genesToTowerPlan copies it. cloneGenes keeps it.

4. Spend leftovers (sim.ts, spendLeftoverCrystalsBeforeWave): when no upgrade can be bought, and every built defender already has its specialty, find the first pending build action whose plan item has reserve. If that tower type is at its field limit, drop the action and look again. If crystals are short, stop. Otherwise place it (resolvePadForPlan, placeDefender, defendersByPlan) and keep looping, so the same pass upgrades it when crystals allow. Its queued upgrade actions stay where they are. This runs only when spendLeftoverCrystals is on (the Lab robot).

5. Expected: random plans win rises on many cells and unspent crystals fall. Do not change any level number because of it.

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-86: robot builds its kill zone first and spends leftovers on reserve towers (robot v2.6)." In BUILD.md add: "Dec 4: the Lab robot builds its kill zone first in 9 of 10 plans and keeps 3 reserve towers it builds once every tower is maxed, so it spends everything (S-86)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: header says Robot v2.6.
3. Go straight on to S-87. Sync after S-87.

CLAUDE TESTS AFTER: together with S-85 and S-87 (see S-87).

---

## S-87: Robot search tries specialties, targeting and the test plans, and shows its best plan without Rails (robot fix plan step 5, part 3)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (ideas 23, 24, 33, 34); S-85 and S-86 must be built first

Why: The search never tried a different specialty or targeting on its own, so towers like the Shatter Coil were rarely tested. Starting the search from the 16 test plans gives it strong plans without Rails to improve. A "Best without Rail" line shows how far a plan without Rails gets on each level, which Claude needs for the Rail question (step 8).

PASTE INTO AI STUDIO:

```
Task S-87: the Lab robot's search tries specialties, targeting and the test plans, and the Lab shows the best plan without Rails. Lab only. Do only this task. S-85 and S-86 must be built first. No game change.

Reference code: tools/studio-tests/step5_patch.py and tools/studio-tests/step5.ts in the jimmaoscott-lang/rift-runners repo (read only). This task uses only the pieces behind 'spec', 'seedtp' and 'style', always on, no globalThis switches. Do not add 'spots100' (placement spots stay at 50). Copy the logic exactly.

Files to change: src/balance/bot.ts, src/balance/testPlans.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.7 (S-87, Dec 4 2026)'.

2. Specialty and targeting (bot.ts, mutateGenes): at the start of each of the 1 or 2 mutations, with chance 0.18 (one rng() draw) pick one tower at random. Then one more rng() draw: under 0.5, give it a specialty if it has none (a or b at random, level 2 and 3 filled in, specialty one wave after level 3) or swap a and b; otherwise change its targeting to one of the other two of first, strong, last. Normalize the timing and go to the next mutation. Otherwise the mutation runs as today.

3. Test plans as starting plans:
   - testPlans.ts: export testPlanStarts(levelId, difficulty): for each plan from plansFor(levelId, difficulty) that has wants, add buildTestPlan(levelId, wants, 'tall', false, noUp) and then buildTestPlan(levelId, wants, 'wide', false, noUp). Same as __TP_PLANS in step5.ts.
   - bot.ts: add startPlans?: TowerPlanItem[][] to BotSearchInput. In runBalanceBot, in 'mr_scott' mode, after the Rail openings and before candidates.sort, turn each start plan into genes and score it as in the reference ('seedtp' block): find its spot among the robot's spots by pad id or u and v; if it is missing, take it from samplePlacementSpots(levelId, 50), give it id 'tp-' + its id, and add it to the tower or trail spots; copy type, wave, level 2, level 3, specialty, targeting and order. Score with evaluateGenes, origin 'opening', and push into candidates only (never into allEvaluated or randomPlansEvaluated, never counted as random plans). Count these sims in totalPlannedEvals.
   - labRunner.ts and testPlans.ts (check 18b): pass startPlans: testPlanStarts(levelId, difficulty) in every runBalanceBot call with robotMode 'mr_scott'.

4. Best without Rail (bot.ts, runBalanceBot): on levels that have the Rail Turret, after the good plan, take the highest scoring plan with no Rail Turret among everything the search scored (allEvaluated plus candidates). Play it on the word rolls with evalMultiSeed. Add to the report: noRailBest?: { winRate: number; anchorPct: number; towers: number }. Leave it undefined on levels without the Rail Turret or when no such plan exists. Copy it onto the Lab cell result (cached reports too).

5. Text report (labTypes.ts), right after the Rail openings line, only on Rail levels, one line from each difficulty's target cell:
   Best without Rail  Easy 100W 100A | Normal 100W 97A | Hard 80W 51A | Expert 0W 0A
   W and A are whole percents over the word rolls. Show "none" when no plan without a Rail was scored and "..." for a difficulty not run yet. Screen (BalanceLabScreen.tsx): the same line under the Rail openings row, same style. At 1366 x 768 and 1093 x 614 nothing may run off the screen.

6. Expected: random plans win does not change from S-86 (the search does not touch random plans). Best plans may get a little stronger. Do not change any level number.

7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-87: robot search tries specialties, targeting and the test plans; Best without Rail line (robot v2.7)." In BUILD.md add: "Dec 4: the Lab robot's search also starts from the test plans and tries other specialties and targeting. The Lab shows the best plan without Rails on Rail levels (S-87). New robot measures stay report only until Claude's retune pass."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: header says Robot v2.7, and a "Best without Rail" line shows under Rail openings.
3. Thornwood Edge (W1-L1) shows no Best without Rail line (no Rail Turret there).
4. Sync now (once, for S-85, S-86 and S-87 together).

CLAUDE TESTS AFTER: Lab main row at seeds 101 and 202 matches docs/balance-sweeps/2026-12-04-step5-habits.md, "New" columns (for example W3-L3 random plans win 78 / 24 / 10 / 2 on seed 101; W2-L2 Normal 77; W1-L2 Expert 56; Best without Rail on W3-L1 Normal 100W 100A). Small gaps are fine if the Lab's other calls draw random numbers in another order; any gap over 3 points gets traced. Unspent crystals about half of v2.4. Golden plans: 104 the same, 0 moved (no game change). Test plans 1 to 16 unchanged; check 18b may move. Screen at both sizes.

---

## S-84: Rail openings leave the random plans and get their own row (robot fix plan step 4)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 4 (idea 17); docs/FABLE-CHECK.md R2; data in docs/balance-sweeps/2026-12-04-step4-openings.md

Why: 65% of the robot's "random" plans start with one of three scripted Rail openings copied from Mr. Scott's own play. That makes "random plans win" measure his strategy, not a student trying things. Claude tested the change on a scratch copy of 3098c5c. With the openings out, random plans win drops 10 to 30 points on Normal, Hard and Expert of every Rail level (Skyreach Bridge Expert 24% to 2%). Taking them out of the search as well made the robot's best plan collapse on two Expert levels (Gloomfen W3-L1 Expert 100 wins to 40), so the openings stay in the search as extra starting plans. They are reported in their own row and never counted as random plans.

PASTE INTO AI STUDIO:

```
Task S-84: take the three scripted Rail openings out of the robot's random plans and report them as their own row. Lab only. Do only this task. No game change.

Files to change: src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labExtras.ts, src/balance/testPlans.ts, src/balance/bestKnownPlans.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION in labTypes.ts to 'v2.4 (S-84, Dec 4 2026)'.

2. bot.ts, generateRandomGenesMrScott: add a last parameter opening: 'none' | 'a' | 'b' | 'c' = 'none'. Change the start of the "Mr. Scott's Openings" block from
     if (hasRail) {
       const openRoll = rng();
   to
     if (hasRail && opening !== 'none') {
       const openRoll = opening === 'a' ? 0.1 : opening === 'b' ? 0.3 : 0.5;
   Keep the three opening branches (a), (b) and (c) exactly as they are. With 'none' no random number is drawn for the opening.

3. bot.ts, runBalanceBot, Phase 1: the random plan loop keeps calling generateRandomGenesMrScott with opening 'none'. Nothing else in that loop changes.

4. bot.ts, runBalanceBot: right after the Phase 1 loop and before "candidates.sort", add the Rail openings set. Run it only when robotMode is 'mr_scott', the level's defenders include 'rail', and refineRounds is more than 0.
   - Make a separate random stream: openingRng = createRng(((seed ^ 0x9e3779b9) >>> 0) || 3). Never use the main rng here.
   - k = 0. For kind in the order 'a', 'b', 'c', make 20 plans each (60 in all): generateRandomGenesMrScott(openingRng, level, towerSpots, trailSpots, input.readingAccuracy, maxPlanWave, readMode, input.difficulty, input.dials, input.overrideStartCrystals, kind).
   - Score each with evaluateGenes on the shared roll, with a new origin 'opening' (add 'opening' to the origin type). Push it into candidates so the search can start from it. Do not push it into allEvaluated or randomPlansEvaluated.
   - Then k += 1 and play it once on its own roll: rollSeed = ((seed * 2654435761 + k * 3266489917 + 668265263) >>> 0) || k + 11, using runSimWithSeed with that plan's saveHeroPowers. Count wins per kind.
   - Add to the report: railOpenings?: { wins: number; count: number; a: [number, number]; b: [number, number]; c: [number, number] } (each pair is wins, plans). Leave it undefined when the set did not run.
   - Count the 120 extra sims in totalPlannedEvals so the progress bar still ends at 100%.

5. labRunner.ts: copy report.railOpenings onto the cell result (new optional field railOpenings on LabCellResult in labTypes.ts). Cached reports carry it too.

6. Text report (labTypes.ts), right after the Tap line, only on levels that have the Rail Turret, add one line built from each difficulty's target cell:
   Rail openings  Easy 92 +-4 (a85 b90 c100) | Normal 75 +-6 (a90 b35 c100) | Hard ... | Expert ...
   The first number is wins / count as a whole percent, the error bar is computeAnyPlanErrorBarPts(wins / count, count), and a, b, c are each opening's whole percent. Show "..." for a difficulty not run yet.
   Screen (BalanceLabScreen.tsx): the same line under the Tap row, same style. At 1366 x 768 and 1093 x 614 nothing may run off the screen.

7. Expected: random plans win falls a lot on every Rail level, so most Rail level cells will show as too hard. That is correct. Do not change any level, wave, health, crystal or target number because of it. Claude retunes every level once, later (robot fix plan step 7).

8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-84: Rail openings out of the random plans, own row in the Lab (robot v2.4)." In BUILD.md add under Mr. Scott's decisions: "Dec 4: the robot's scripted Rail openings are no longer counted as random plans. They stay in the search as starting plans and print as their own Rail openings row (S-84)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: the header says Robot v2.4, and a "Rail openings" line shows under Tap.
3. Random plans win on Skyreach Bridge Expert is now very low (about 2%) and the cell looks red. That is expected. Do not fix it.
4. Thornwood Edge (W1-L1) shows the same numbers as before. World 1 has no Rail Turret.
5. Sync after this prompt.

CLAUDE TESTS AFTER: Lab at seed 101 matches docs/balance-sweeps/2026-12-04-step4-openings.md (W3-L3 any 86 / 31 / 15 / 2 on the main seed; Rail openings Expert 33 (a30 b0 c70); best plan Expert 100W). Worlds 1 and W2-L1 unchanged from 3098c5c, number for number. Golden plans check: 104 the same, 0 moved (no game change). Test plans check 18b may move (robot best plan changes); note it. Screen at both sizes.

---

## S-82: Robot test plans 1 to 16 in the Balance Lab (robot fix plan step 3, part 1)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 3; docs/TEST-PLANS.md plans 1 to 16

Why: Today a level is judged mostly by the robot's own random plans. Fixed plans show whether a level rewards good strategy and punishes bad strategy. Claude built and ran a working draft on a scratch copy; it takes about 20 to 40 seconds a level.

PASTE INTO AI STUDIO:

```
Task S-82: add "robot test plans" to the Balance Lab. Lab only. Do only this task. No game change.

Reference code: read tools/studio-tests/testPlans_proto.ts in the jimmaoscott-lang/rift-runners repo (read only). Claude wrote and ran it against this repo at cb9f99c. Move its plan building, plan list, sim settings and pass or fail rules for plans 1 to 16 into a new file src/balance/testPlans.ts, with the same numbers, seeds and order. Do not copy its checks() function (that is S-83), its command line part, its environment variables or its globalThis switches; pass those as normal function arguments.

Files to change: new src/balance/testPlans.ts, src/balance/labTypes.ts, src/balance/labWorker.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/bot.ts (import samplePlacementSpots from it, change nothing), src/balance/labRunner.ts, src/balance/labExtras.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

Most important rule: the existing Run button and everything it prints stay exactly the same, apart from the robot version line.

1. Raise LAB_ROBOT_VERSION to 'v2.2 (S-82, Dec 4 2026)'.
2. Add a second button beside Run: "Run test plans". It uses the same Level picker and runs in the worker, with the progress bar and Stop working as they do for Run.
3. Plans: 1 Kill box, 2 Golem trap, 3 Frost ambush, 4 Gravity cluster, 5 Rail sniper, 6 Two lines, 7 Last stand, 8 Air heavy, 9 Ground heavy, 10 Counter plan, 11 Intel cards, 12 One of each, 13 Build only, 14 Random, 15 Strong and weak pairs, 16 Rift max stack. A plan whose towers a level does not have prints "not available". Plan 9 is also "not available" when the level has no flying creature.
4. Each of plans 1 to 13, 15 and 16 is tried in these variants: build order "tall" (open with up to 3 towers, damage towers first, then finish one tower before starting the next) or "wide" (buy all towers, then upgrade), and targeting "set" or "varied". Plan 13 never upgrades and uses wide only. Pick the best variant on the 4 selection rolls (5003, 12922, 20841, 28760), then report it on the 8 report rolls (7001 + i x 7919, i = 0 to 7).
5. Plan 14: 40 truly random plans per difficulty, one roll each, exactly as in the reference.
6. Extra rows: plans 10 and 11 again with a 60% reader on Easy and Normal (want: win), and the strongest test plan of each difficulty run again with hero powers off.
7. Pass or fail, using wins out of 8: "Wins" passes at 6 or more. "Loses" and "Must not win alone" pass at 2 or fewer. "Close" passes when the plan is not an easy win (6 or fewer wins, or average Anchor 50% or less) and not hopeless (at least 1 win, or at least 4 rolls reach the final wave). Plan 6 passes on Hard and Expert only when it scores higher than both plan 3 and plan 7. Plan 14 passes on Easy with at least 1 win of 40, and on Normal, Hard and Expert with 4 or fewer. Cells with no want print "info". The want for every plan and difficulty is in the reference plan list.
8. Screen: under the level, a table with one row per plan and the columns Easy, Normal, Hard, Expert. Each cell reads like "PASS 8/8 91A" or "FAIL (easy) 8/8 74A", green for PASS, red for FAIL, grey for info. Add its own "Copy test plans" button. The copied text starts with "Rift Runners Test Plans", then the robot version line, then one line per level, difficulty and plan in this form:
   W3-L3 normal #4 Gravity cluster: 8/8 wins 91A, 14 towers, unspent 122, tall/set [W] PASS
   At 1366 x 768 and 1093 x 614 nothing may run off the screen.
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-82: robot test plans 1 to 16 in the Balance Lab (separate button)." In BUILD.md add: "Balance Lab test plans (S-82) are report only. They change no level number until Claude's one retune pass."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press "Run test plans": a pass or fail table appears in about a minute or two.
3. Copy test plans gives readable text.
4. The old Run button still works.

CLAUDE TESTS AFTER: W1-L1, W2-L3 and W3-L3 lines match testPlans_proto.ts (docs/balance-sweeps/2026-12-04-test-plans.md); old Run output at seed 101 unchanged; screen at both sizes.

---

## S-83: Tower checks and alarms (robot fix plan step 3, part 2)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 3 (ideas 6 to 9, 66); docs/TEST-PLANS.md checks 17 to 21

Why: These checks show when one tower is too strong, never needed, or required to win. Claude's draft already found two real cases: Archers alone win Thornwood Edge (W1-L1) Expert, and on Skyreach Bridge Normal and Hard the robot's best plan wins no rolls once its Rail Turrets are swapped out.

PASTE INTO AI STUDIO:

```
Task S-83: add tower checks and alarms to "Run test plans". Lab only. Do only this task. S-82 must be built first. No game change.

Reference code: the checks() function in tools/studio-tests/testPlans_proto.ts in the jimmaoscott-lang/rift-runners repo (read only). Use the same numbers, seeds and order.

Files to change: src/balance/testPlans.ts, new file src/balance/bestKnownPlans.ts, src/balance/labTypes.ts, src/balance/labWorker.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: sim.ts, bot.ts (call runBalanceBot, change nothing), labRunner.ts, labExtras.ts, the game engine, every level, tower and creature number, plans 1 to 16 from S-82, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.3 (S-83, Dec 4 2026)'.
2. Check 17, All one tower: for each tower on the level, a plan of only that tower (up to 14, field limits apply), best variant, 8 report rolls.
3. Check 19, Newest only: only the towers this level adds over the level before it. Skip when there are none.
4. Check 20, Old favorites: only towers that appear in an earlier world. Skip in World 1.
5. Check 18, Leave one out, once per tower type, two ways:
   a. Every test plan from 1 to 12, 15 and 16 that won 6 or more of 8 on that difficulty, rebuilt with the banned tower swapped for the other damage towers in turn (dropped when there is none). Stop at the first rebuilt plan that wins 6 or more.
   b. Run the robot once for the difficulty (the Lab's main settings at base seed 101). In its best plan, swap the banned tower for another damage tower that is not the Rail Turret; drop it when it is a trail defender or there is no other. Run it on the 8 report rolls.
6. Check 21, Best known plan: bestKnownPlans.ts exports an empty list of { levelId, difficulty, name, plan: TowerPlanItem[] }. When a saved plan exists for the cell, run it on the 8 report rolls and print it beside the robot's best plan. When none exists print "no saved plan yet". Claude adds plans later.
7. Alarms, printed at the top of each level in plain words:
   - Too strong alone: a check 17 tower wins 6 or more of 8 on Hard or Expert. Example: "ALARM too strong alone: Archer Tower on Expert (8/8)".
   - Required tower: on Easy, Normal or Hard, some plan wins 6 or more of 8, and without that tower neither 5a nor 5b reaches 6. Example: "ALARM required tower: Rail Turret on Hard". Add "(new tower)" when it is new to this level. Expert may require a tower (Mr. Scott, Nov 30), so no alarm there.
   - Unused tower: the tower is in no test plan that wins 6 or more, and not in the robot's best plan, on Normal, Hard and Expert. Example: "ALARM unused tower: Spike Pit".
   - No alarm: "No tower alarms".
8. Add the checks and alarms to the screen (alarms first, the check rows in a box that opens and closes) and to "Copy test plans".
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-83: tower checks 17 to 21 and tower alarms." Remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. "Run test plans" on Skyreach Bridge shows alarms at the top (expect Rail Turret required on Hard). It may take 3 to 4 minutes.
3. Mr. Scott says whether he can read one level's pass or fail list.
4. Sync now (end of batch).

CLAUDE TESTS AFTER: checks 17 to 20 match docs/balance-sweeps/2026-12-04-test-plans.md; alarm lines worked by hand for W1-L1 and W3-L3; golden_plans.ts check.

---


## S-80: Lab robot version stamp and truer numbers for target cells (robot fix plan step 2, part 1)

Status: tested (Test 46, Studio cb9f99c)
Status note (Dec 4): built in AI Studio, not synced. Claude checked Mr. Scott's pasted Skyreach Bridge results: version line present; all four checks blocks match proto_step2.ts at seed 101 exactly; old numbers (random plans win 91 / 56 / 48 / 24) match b046104. Full Lab and character-for-character check after sync.
Goes with: docs/BOT-FIX-PLAN.md step 2 (ideas 4, 5, 10, 11, 13, 14, 16, 45); docs/FABLE-RECOMMENDATIONS.md R5, R7, R9

Why: The Lab picks its best plan on the same five word rolls it then reports, so the best plan reads high. Claude tried it on a scratch copy (seed 101): on 20 fresh rolls the best plan's Anchor drops from 89 to 63 on W2-L5 Normal, 96 to 80 on W1-L3 Hard, and 100 to 96 on Skyreach Bridge Expert. The "good plan" today is mostly a refined copy of the best plan. This prompt adds new report lines only. Every number the Lab prints today, every grade and every suggestion stays exactly the same, so nothing is retuned until step 7. Run time goes up about 2 to 3 seconds per target cell.

PASTE INTO AI STUDIO:

```
Task S-80: give the Balance Lab a robot version stamp and add new measures for each target cell. Lab only. Do only this task. No game change.

Files to change: src/balance/bot.ts (one new field in the returned report, nothing else), src/balance/labTypes.ts, src/balance/labRunner.ts, a new file src/balance/labExtras.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, the game engine, every level, defender and creature number, the robot's plan writing, search, refining and scoring, MAIN_RANDOM_PLANS and the other run sizes, every existing number, grade, marker and suggestion the Lab prints today, the Lab screen layout (S-81 does the screen), words, speech, audio, save data.

Most important rule: every number the Lab prints today must come out exactly the same as before this task, at the same seed. The new measures use their own word-roll seeds and never touch the robot's random number generator.

1. Version stamp. In labTypes.ts add:
   export const LAB_ROBOT_VERSION = 'v2 (S-80, Dec 4 2026)';
   Print it as the second line of the copied results: "Robot version: v2 (S-80, Dec 4 2026)". Older results had no stamp; treat them as v1.
   In BUILD.md add the rule: "Any prompt that changes how the Lab robot plans, buys, places or measures raises LAB_ROBOT_VERSION. Numbers from different robot versions are never compared."

2. bot.ts: add one field to BotSearchReport, randomPlansEvaluated: EvaluatedPlan[], holding the 200 random plans in the order they were made (the same objects already pushed to allEvaluated with origin 'random'). Return it. Change nothing else in bot.ts.

3. New file src/balance/labExtras.ts with export function computeTargetCellExtras(level, difficulty, readingAccuracy, report, cellSeed, dials). It runs only for target cells. Every sim run uses simulateBattle with the same options the robot uses for a "Plays like Mr. Scott" run: dt 0.05, readMode 'speak', playBonusSurge false, maxWaves 25, strictBuildOrder false, validatePlacement true, useHeroPowers true, buyDuringWaves true, spendLeftoverCrystals true, preservePlanOrder true, saveHeroPowersForFinal set from that plan's saveHeroPowers, plus the run's dials.
   a. Fresh rolls: 20 word-roll seeds the search never used. Seed i (i = 0 to 19) is ((cellSeed * 40503 + (i + 1) * 2654435761 + 12345) >>> 0) || (i + 99).
   b. Best plan on fresh rolls: run report.optimal.plan on all 20 fresh rolls. Record win rate, average Anchor percent, average Anchor lost in each wave (by wave number), how many rolls were lost and on which wave (the last wave in that roll's waves list; call it "Final" when isFinalWave is true), average finalCrystals (unspent crystals at the end), average totalWavesRun, and the number of towers in the plan.
   c. Good first try (replaces nothing; new line): sort report.randomPlansEvaluated by score from low to high and take the plan at index Math.floor(0.9 * (count - 1)), the 90th percentile of the robot's first tries. Run it on the same 20 fresh rolls and record the same numbers as b.
   d. Kill share for the best plan: over its 20 fresh rolls, add up crystalsFromKills plus crystalsFromWaveBonus, and crystalsFromReading plus crystalsFromLocks, from every wave record. Kill share = kills part / (kills part + reading part), as a whole percent.
   e. Break-even health for the best plan: the creature health scale where the best plan wins half its rolls. Use the first 8 fresh rolls and overrideBalanceScale. Start with lo = 0.5 x today's balance for this difficulty and hi = 3 x today's balance. If the plan wins fewer than 4 of 8 at lo, report "under 0.50x". If it wins 4 or more of 8 at hi, report "over 3.00x". Otherwise repeat 7 times: mid = (lo + hi) / 2; if it wins 4 or more of 8 at mid, lo = mid, else hi = mid. Report ((lo + hi) / 2) / today's balance with 2 decimals, for example "1.23x". Above 1 means the best plan still has room; 1.00x means it just barely wins.
   f. Waves needed to finish: from report.randomPlansEvaluated (their stored result), for the plans that won: average totalWavesRun (1 decimal) and the longest. Also count random plans whose outcome is 'max_waves' or 'wave_timeout' (they never finished).

4. labTypes.ts: add an optional field extras to LabCellResult holding these numbers. labRunner.ts: call computeTargetCellExtras for each target cell right after buildLabCell, with that cell's seed, and attach the result. Do not call it for the 12 non-target cells or for suggestion probes. Count its sim runs in the progress bar (about 160 per target cell).

5. In formatLabResultsPlainText, after each level's four target detail lines, add one block per target cell, exactly in this form (numbers are examples):
  Normal checks (Robot v2, 20 fresh rolls):
    Best plan 95W / 63A (on Lab rolls 100W / 89A), 6 towers, break-even health 1.21x
    Good first try (90th pct random plan) 95W / 66A, 6 towers
    Best plan Anchor lost per wave: 0 0 0 1.2 0 3.5 4.0 | lost rolls: none
    Kill share 54% | unspent crystals at the end: best 1486, good first try 1167
    Random plans that won: 7.9 waves on average, 12 longest | never finished: 0 of 200
   Round Anchor lost per wave to 1 decimal and print 0 as "0". For lost rolls write each wave and count, for example "Final x20" or "4 x2, Final x1".

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-80: Lab robot v2 stamp; fresh-roll best plan, good first try, break-even health, Anchor per wave, kill share, unspent crystals, waves to finish (report lines only)." In BUILD.md Mr. Scott's decisions add: "Lab robot fix plan step 2 (Dec 4, S-80 and S-81): new Lab measures are report lines only until Claude's one retune pass (step 7)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Builder Mode, Balance Lab, run Skyreach Bridge only, press Copy results: the second line says "Robot version: v2 (S-80, Dec 4 2026)", and each difficulty has a "checks" block of five lines.
3. Sync after S-81 (one sync for the batch).

CLAUDE TESTS AFTER:
- Every old number in the copied results matches the pre-S-80 build (b046104) at seed 101 for W1-L1, W3-L3 and one World 2 level, character for character apart from the new lines.
- The new numbers match Claude's scratch prototype (`tools/studio-tests/proto_step2.ts`) for the same cells.
- Full Lab run time grows by no more than about 15%.

---

## S-81: Lab error bars, extra seeds near a band edge, random plans win in every cell, tap reader rows, and the screen (robot fix plan step 2, part 2)

Status: tested (Test 46, Studio cb9f99c)
Goes with: docs/BOT-FIX-PLAN.md step 2 (ideas 12, 39, 41); docs/FABLE-RECOMMENDATIONS.md R5, R7

Why: One Lab seed is good to about 5 to 7 points on "random plans win" (Fable, 24 seeds), and the Expert green band is only 4 points either way, so one run cannot place an Expert cell. Mr. Scott often tests with every word right on the first try, a 100% reader; the Lab already runs that reader in its "Starts at 100%" column but does not print random plans win there. Tap readers earn less per word than speakers, and the Lab never shows them. The new lines from S-80 also need to be readable on the Lab screen.

PASTE INTO AI STUDIO:

```
Task S-81: add error bars and automatic extra seeds to "random plans win", show random plans win in every cell, add optional tap reader rows, and show the S-80 checks on the Lab screen. Lab only. Do only this task. No game change. S-80 must be built first.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/balance/labExtras.ts, src/balance/labWorker.ts (pass the new option), src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts, src/balance/sim.ts, the game engine, every level, defender and creature number, the robot's planning and search, the suggestion probes, words, speech, audio, save data, and how Lab Anchor (the W / A numbers) and its ramp grade are worked out.

1. Raise LAB_ROBOT_VERSION to 'v2.1 (S-81, Dec 4 2026)'.

2. Error bar on random plans win, target cells only. With p = random plans win as a fraction and n = number of random plans counted (200 per seed), the error bar is 2 x the square root of (p x (1 - p) / n), in points, rounded to a whole number, with a smallest value of 1. Print it as "any 24% +-6".

3. Extra seeds near a band edge, target cells only. After a target cell finishes, find the edges of its green band for random plans win (target minus greenTolerance and target plus greenTolerance, from ANY_PLAN_WIN_TARGETS). If either edge lies inside the error bar (from p - bar to p + bar), run the robot again for this cell with 3 more Lab seeds: the same cell seed rule with the base seed plus 1000, 2000 and 3000. Count random plans win over all 4 runs together (800 plans) and work out a new error bar. If an edge is still inside it, add 4 more seeds (base plus 4000 to 7000), so 8 in all, and stop there. Only random plans win, its error bar and its any-plan grade use the pooled number. Lab Anchor, W, the ramp grade, the S-80 checks and the suggestions still come from the first seed only. Print the seed count after the bar when more than 1 seed was used: "any 22% +-3 (4 seeds)".

4. Random plans win in every cell. Non-target cells print it too, with no grade and no error bar: "100W / 96A any 88%". This shows the fluent reader (the Starts at 100% column) for Normal and Hard, which is how Mr. Scott often tests.

5. Tap reader rows (optional). Add a checkbox to the Lab controls, off by default: "Extra rows: tap reader (slower)". When on, each level runs its four target cells again with readMode 'tap' (tap-only pay for every word) and prints one more row under the grid, in this form:
   Tap     Easy any 85% +-5 | Normal any 51% +-7 | Hard any 38% +-7 | Expert any 12% +-5
   Tap rows use the same cell seeds as the speak rows, no extra seeds, no grades, no suggestions. bot.ts already accepts readMode.

6. Lab screen. Under each level's grid, show the S-80 checks block for each difficulty in a small monospace box that can be opened and closed, closed by default, titled "Checks (Robot v2.1)". Show the robot version in the Lab header next to "Builder Mode only". At 1366 x 768 and 1093 x 614 nothing may run off the screen; long lines wrap.

7. In BUILD.md add: "Lab random plans win carries an error bar; the Lab adds seeds (up to 8) when a band edge is inside it (S-81)."

8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-81: Lab error bars, extra seeds near band edges, random plans win in every cell, optional tap rows, checks on the Lab screen."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, Skyreach Bridge: the header shows the robot version; target cells show "any NN% +-N"; the 100% column shows "any NN%"; opening "Checks (Robot v2.1)" shows five lines per difficulty. Mr. Scott says whether he can read it.
3. Tick "Extra rows: tap reader", run Skyreach Bridge again: a Tap row appears under the grid.
4. Sync now (end of batch).

CLAUDE TESTS AFTER:
- Lab Anchor, W, ramp grades and suggestions match S-80 at seed 101; pooled random plans win matches Claude's own 4 or 8 seed runs (`diag2.ts`).
- Error bar math checked by hand on three cells.
- Tap row numbers match `proto_step2.ts LEVEL DIFF 101 ACC tap` style runs.
- Screen at 1366 x 768 and 1093 x 614.

---

## S-79: Rail Turrets limited to 3 on the field (replaces S-76)

Status: tested (Test 45, Studio b046104)
Goes with: docs/BOT-FIX-PLAN.md step 1; docs/FABLE-CHECK.md R1 (Mr. Scott Dec 4: drop S-76, limit Rails to 3)

Why: Every winning robot plan leans on 3 to 5 Piercing Rails, and six Rails alone win Skyreach Bridge Expert. Fable and Claude both found that a field limit of 3 ends the Rail wall with one number, using a rule students already know from Golems and Spike Pits. S-76 weakened the shot and raised the price, but once health was lowered to fix it the best plans held 4 Rails again. The game and the Lab robot read the same limit list, so they stay in step. Lab (Skyreach Bridge Expert, health 0.35, seeds 101 and 202): random plans win 22% (today 24%), best plan 100% wins, 100% Anchor. Level health does not change here; every level is retuned once after the robot is fixed (BOT-FIX-PLAN step 7).

PASTE INTO AI STUDIO:

```
Task S-79: limit Rail Turrets to 3 on the field at a time, the same way Stone Golems and Spike Pits are limited to 2. Do only this task. S-76 (the Rail trial) is cancelled: do not build any part of it.

Files to change: src/balance/sim.ts (DEFENDER_FIELD_LIMITS only), src/game/CanvasBattleEngine.ts (getDefenderLimitToast only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts (it already reads DEFENDER_FIELD_LIMITS through canAddDefenderType), every number in DEFENDERS.rail (cost, upgrade costs, damage, range, rate, pierceCount, armorPierce, armorShred), the Golem and Spike Pit limits, every other defender and creature, every level's waves and balance numbers, Rail card text in level1.ts and ellSpanish.ts, words, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In src/balance/sim.ts, change DEFENDER_FIELD_LIMITS to:
   golem: 2,
   spike: 2,
   rail: 3,
   Nothing else in sim.ts changes.
2. In CanvasBattleEngine.ts getDefenderLimitToast, add a line for the Rail next to the Golem and Spike Pit lines:
   if (type === 'rail') {
     return 'You can have 3 Rail Turrets at a time. Sell one to move it.';
   }
   The engine already blocks the build and shows this toast when the limit is reached. Do not add any other new rule.
3. Selling a Rail Turret frees its spot, so a new one can be built right after (same as Golems today).
4. In BUILD.md, change the line "At most 2 Golems and 2 Spike Pits; no trail defenders in the first quarter of the trail. (Nov 28)" to:
   "At most 2 Golems, 2 Spike Pits and 3 Rail Turrets; no trail defenders in the first quarter of the trail. (Nov 28; Rail limit Dec 4, S-79)"
   In Mr. Scott's decisions, add: "Rail Turret field limit 3 (Mr. Scott, Dec 4, S-79): replaces the S-76 Rail trial, which is cancelled. Game and Balance Lab share DEFENDER_FIELD_LIMITS. Level health is not changed here; Claude retunes every level once after the Lab robot is fixed."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-79: Rail Turrets limited to 3 on the field (S-76 cancelled)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge Expert: the 4th Rail Turret will not build, and the toast reads "You can have 3 Rail Turrets at a time. Sell one to move it."
3. Sell a Rail, and a new one builds.
4. Golems and Spike Pits still stop at 2.
5. Mr. Scott and his son play Skyreach Bridge Expert and say how it feels.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only the four files; rail_stack.ts PLANS=wall6 refuses the 4th Rail and logs "Field limit reached for rail (max 3)"; diag2.ts W3-L3 Expert 0.35, seeds 101 and 202, random plans near 22% (FABLE-CHECK.md); allcells.ts W2-L2 to W3-L3 before and after, saved for the step 7 retune (about 7 cells may move 10 points or more, expected).

---

## S-78: Fire Foam Tower becomes the Rift Crystal Launcher (same numbers, new look)

Status: tested (Test 45; replaces S-74 and S-75)
Goes with: Mr. Scott Dec 3: the foam coat looked like a hat; he chose the Rift Crystal Launcher

Why: The foam idea is not reading well on screen. Mr. Scott chose a new tower theme with the same job: shards grow rift crystals on a creature's legs and back, weighing it down after it walks away (the foam slow), Ember Crystals glow red-hot and burn (Wildfire), and Crystal Bloom bursts over a crowd (Mega Splatter). Every number and rule stays, and the code name 'foam' stays, so the Balance Lab does not change. One small rule from S-75 comes along: the burn starts 2 seconds after the crystals grow; Claude's Lab check showed no change on Skyreach Bridge.

PASTE INTO AI STUDIO:

```
Task S-78: turn the Fire Foam Tower into the Rift Crystal Launcher. Same numbers and rules, new name, art and effects. Do only this task. If S-74, S-75 or S-74b were built, their foam coat, cap, blobs, drips, puddles, falling drops, foam splats and foam flames are all replaced by this task.

Files to change: src/data/level1.ts (DEFENDERS.foam text only), src/data/ellSpanish.ts (foam entry), src/data/intel.ts (three foam lines), src/game/CanvasBattleEngine.ts (foam projectile look, hit effects, the creature effect in drawCreatureSprite, ground decals, the foamAge burn start), src/balance/sim.ts (the foamAge burn start only), src/game/sprites.ts (new sprite path), one new sprite in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: the code name 'foam' and every field name (foamTimer, foamSlow, foamBurnDps, foamAge), every number in DEFENDERS.foam (cost, upgrade costs, damage, range, rate, splash, maxHits, foam length, slow, burnDps), ground creatures only, src/balance/bot.ts, every other defender and creature, waves and balance, words lists, speech, the tutorial, the victory finish, save data.

1. Names and text (level1.ts):
   - name "Rift Crystal Launcher", shortName "Crystal".
   - desc: "Fires rift shards that grow crystals on creatures and weigh them down, even after they walk away. Ground creatures only."
   - Specialty a name "Ember Crystals", desc: "The crystals glow red-hot 2 seconds after they grow. Burning creatures take damage, and fire stops healing."
   - Specialty b name "Crystal Bloom", desc: "One huge shard bursts into crystals across a whole crowd."
2. Spanish (ellSpanish.ts, foam entry): nameEs "Lanzador de Cristales de la Grieta", descEs "Dispara fragmentos de la grieta que hacen crecer cristales sobre las criaturas y las frenan aunque se alejen. Solo criaturas de tierra." Specialty a "Cristales Ardientes", "Los cristales se ponen al rojo vivo 2 segundos después de crecer. Las criaturas en llamas reciben daño, y el fuego detiene la curación." Specialty b "Floración de Cristal", "Un fragmento enorme estalla en cristales sobre todo un grupo."
3. Intel cards (intel.ts), change only these lines:
   - rimehound beats: "Rift crystals still slow them down. A Golem can block the pack, and a Tesla Spire can zap the whole group." esBeats: "Los cristales de la grieta sí los frenan. Un Golem puede bloquear al grupo, y una Tesla Spire puede electrocutar a todos."
   - wyvern does: "The Spire Wyvern flies over the bridges, so crystals, spikes and Golems cannot touch it. Its scales block some damage." esDoes: "El Spire Wyvern vuela sobre los puentes, así que los cristales, los pinchos y los Golems no lo tocan. Sus escamas bloquean algo de daño."
   - wyvern beats: "Archers, Tesla Spires and Rail Turrets can hit it in the air, so mix them in with your crystals." esBeats: "Los Archers, las Tesla Spires y las Rail Turrets pueden darle en el aire, así que combínalos con tus cristales."
   Every word on these cards must play in Leda's voice when tapped. Record any missing word (for example "crystals", "rift") in Leda's voice and run npm run check:audio (0 problem clips).
4. Burn start (engine AND sim.ts, exactly the same): add foamAge to each creature if it is not there yet. It counts up while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0; a new hit refreshes foamTimer but does not reset foamAge. The Ember Crystals burn (burnDps per second, damage type 'fire') applies only while foamTimer is above 0 and foamAge is 2.0 or more. The shard's own hit stays damage type 'fire' for Ember Crystals, so a Crag Troll stops healing as soon as it is hit.
5. The shot: a spinning violet shard (core '#a78bfa', bright edge '#e0e7ff', cyan glow '#67e8f9') with a short sparkle trail, in place of the foam glob. Crystal Bloom's shard is twice as big.
6. Crystals on a creature (drawCreatureSprite, while foamTimer is above 0). Delete every foam drawing first. Then:
   a. Pick spots on the creature: when a creature type's sprite is first drawn, find solid pixels on the sprite and cache 6 spots in the lower 60% of the body (legs, belly, back). Spots must sit on the body.
   b. At each spot draw a cluster of 2 to 3 crystal spikes: long six-sided points 0.12 to 0.22 x drawH tall, leaning outward and up, fill '#8b5cf6' to '#c4b5fd' (lighter tip), thin '#e0e7ff' edge line and one white facet line. Draw them inside the same transform as the sprite so they flip, bob and tilt with the creature.
   c. They grow in: size goes from 0 to full over the first 0.3 seconds of foamAge.
   d. A soft violet glow on the ground under the creature, alpha 0.35.
   e. When foamTimer reaches 0 the crystals shatter: 8 small violet shard particles fall and fade.
   f. Ember Crystals: before foamAge 2.0 the crystals show a faint orange glow at the base. At 2.0 they flare: spawnExplosion at the creature's middle, size 36, 'fire', shake 0, plus a quick orange ring. From then on the crystals are red-hot (fill '#f97316' to '#fde047' tip), with small flames licking off the tips and embers rising.
   g. Reduced Motion and Focus Mode: show the crystals at full size and the red-hot color; no grow-in, shatter, flames flicker or embers.
7. Ground: where a shard lands, a small ring of crystal spikes pokes out of the ground and fades over 2 seconds (at most 18 at a time, drawn under creatures, skipped in Focus Mode). Crystal Bloom: on landing, a burst of crystals across the full splash radius, screen shake 3, sound.sfx('cannon', 80), and a small shard flies from the landing point to each creature it coats over 0.25 seconds (look only; the rules still apply at landing). Skip the flying shards in Reduced Motion.
8. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a stone and brass launcher on a short tower, with a large glowing violet rift crystal in a cradle on top and a few loose shards. Under 120 KB. Point sprites.ts foam at it and remove the old Fire Foam sprite file.
9. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam Tower is now the Rift Crystal Launcher (Mr. Scott, Dec 3, S-78): same code name 'foam' and the same numbers; crystals grow on ground creatures and weigh them down; Ember Crystals burn 2 seconds after the crystals grow; Crystal Bloom covers a crowd. S-74 and S-75 are replaced."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-78: Rift Crystal Launcher replaces the Fire Foam Tower look (numbers unchanged)."
11. This task adds art and audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass; npm run check:audio shows 0 problem clips.
2. Skyreach Bridge Loadout shows "Rift Crystal Launcher" with the new crystal tower picture; English and Spanish names and descriptions match.
3. Creatures hit grow violet crystals on their legs and back (no hat), stay slow for a couple of seconds, then the crystals shatter.
4. Ember Crystals: crystals glow, then about 2 seconds later flare red-hot and burn. A Crag Troll stops healing right away.
5. Crystal Bloom: one big shard bursts into crystals across a crowd.
6. Rime Hound and Spire Wyvern intel cards say crystals, and tapped words play in Leda's voice.
7. Synced to GitHub right away.

CLAUDE TESTS AFTER: diff keeps every DEFENDERS.foam number; engine and sim foamAge burn start match; Lab W3-L3 rows match Test 43 and docs/balance-sweeps/2026-12-03-rail-foam.md; s69_71.py foam checks still pass (fliers, maxHits, timer, lingering slow, troll regen, 12 of 15); screenshots of crystals on a Brute, Wisp, Rime Hound and Crag Troll at both sizes, normal and Reduced Motion; s71_intel.py taps every card word; sprite size and keying.

---

## S-77: Playtest buttons: 1st try, 2nd try, 2 misses (one word per press)

Status: tested (Test 45)
Goes with: Mr. Scott request Dec 3

Why: The Teacher Mode playtest row has four whole-round buttons (Wave 3s, Fluent, Steady, Guided) that use their own made-up pay math. Mr. Scott wants three buttons that each play one word the way a real student would: right the first time, right on the second try, or missed twice. Running them through the real word code means crystals, the Mega Forge streak, Rift Locks and the wave count all behave exactly as in a real read. The Balance Lab robot has its own reading model and does not use these buttons.

PASTE INTO AI STUDIO:

```
Task S-77: replace the four Teacher Mode playtest buttons in the Rune Forge (Wave 3s, Fluent, Steady, Guided) with three buttons that each play one word. Do only this task.

Files to change: src/components/RuneForgePanel.tsx (the "Playtest Economy Simulator" block and the code behind it), src/App.tsx only to remove what becomes unused, BUILD.md, docs/SESSION-LOG.md.
Leave alone: FORGE_CONFIG numbers, completeForge's pay rules, speech checking, voice fits and saved mic tries, the rule card, Voice Check, Rift Lock rules, the wave count rule (words read during a wave count toward the next wave), the Balance Lab (src/balance), save data, the tutorial, Spanish supports. Student screens must not change: the row stays Teacher Mode only.

1. In the Teacher Mode playtest block, show three buttons in one row (grid-cols-3) instead of four:
   - "1st try" (green): the word on screen is read right on the first try.
   - "2nd try" (blue): the word is missed once, then read right on the second try.
   - "2 misses" (amber): the word is missed twice and shown to the student.
   Header text: "Playtest · one word per press". Keep "Won't launch wave".
2. Each press plays exactly one word, the word on screen, through the same code a real read uses (completeForge), set up as if it really happened:
   - 1st try: tries 0, no help, not revealed.
   - 2nd try: tries 1, no help, not revealed.
   - 2 misses: tries 2, revealed.
   Use mode 'speak' when the student is in speak mode (Say It), otherwise 'tap'. So pay, the Mega Forge streak (only first tries build it; anything else resets it), Expert's half pay on a second try, the shown word going back into the practice queue, Rift Lock progress, the words-until-wave count, the results screen stats and the recent list all match a real read. Then move to the next word the same way a real read does.
3. A simulated miss applies the same Rift Lock effect as a real miss (a miss may lower a lock count). It must NOT open the rule card, Voice Check or Listen and Pick, must not start the mic, overheat the forge, play word audio, or change voice fits or saved mic tries.
4. Under each button show the crystals that press would pay for the word on screen right now, from the same payout logic (for example 1st try 18 for a spoken real word, 25 for a rune; 2nd try 6 on Expert, otherwise 4 for a real word; 2 misses 3). Tooltip on each: "Play this word as [1st try / 2nd try / 2 misses]: +N crystals".
5. Remove the old round simulator if nothing else uses it: computeSimRound, SimProfileId, SimRoundResult, simPreviews, estimateAverageWaveSeconds, onSimulateRound and handleSimulateRound in App.tsx. If Basic Training placement code still needs any of it, leave that part and say so in the log.
6. In BUILD.md, Mr. Scott's decisions, add: "Teacher Mode playtest row (S-77, Mr. Scott, Dec 3): three one-word buttons, 1st try, 2nd try and 2 misses, run through the real word code. They replace Wave 3s, Fluent, Steady and Guided."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-77: playtest row is now 1st try, 2nd try, 2 misses (one word per press)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Teacher Mode, the playtest row shows three buttons with crystal numbers under them. With Teacher Mode off, students see no playtest row.
3. 1st try pays full and fills a Mega Forge pip; 8 in a row fires a Mega Forge.
4. 2nd try pays less (half on Expert) and resets the Mega Forge pips.
5. 2 misses pays 3, no rule card or Voice Check pops up, and the word comes back later.
6. Each press moves to the next word and counts toward the next wave.

CLAUDE TESTS AFTER: diff touches only the listed files; headless in Teacher Mode on W1-L1 and W3-L3 (Normal and Expert): each button's pay against FORGE_CONFIG, streak and Mega Forge, lock counts, words until wave, practice queue, no modal, no mic; Teacher Mode off shows no row; lint and build.

---

## S-74: Fire Foam coats creatures (look only)

Status: cancelled (replaced by S-78; the coat read as a hat, Mr. Scott Dec 3)
Goes with: Mr. Scott playtest Dec 3 (foam looks like "a flashlight"); STUDIO-TESTS problem 1 of Test 44

Why: Today a foamed creature shows four small dots at a fixed spot, the same size on a wisp and a brute, so it reads as a light, not foam. Mr. Scott wants foam that visibly coats the creature, like the glue in Bloons. This prompt changes only how foam looks. No numbers change, so the Balance Lab stays the same.

PASTE INTO AI STUDIO:

```
Task S-74: make Fire Foam visibly coat the creatures it hits, and leave foam splats on the ground. Look only. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts (drawCreatureSprite foam drawing, the foam projectile hit, a new foamSplats list drawn like craters), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, how foam slows and burns, src/balance/sim.ts, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio, the tutorial, the victory finish, save data.

1. In drawCreatureSprite, delete the block that starts "Sticky white foam blobs while foamed" (the four small blobs and small flames). Replace it with a foam coat drawn while cr.foamTimer is above 0. Everything below is sized from the creature's drawW and drawH, so a Brute gets a big coat and a Wisp a small one. Let coat = Math.min(1, cr.foamTimer / 1.0), so the coat fades out over its last second.
   a. Foam skin: for each creature sprite, build once and cache (a Map keyed by creature type) a cream copy of the sprite: an offscreen canvas the size of sprite.canvas, draw the sprite, then globalCompositeOperation 'source-in' and fill '#fff3dc'. Draw this copy inside the same transform as the sprite (right after the sprite's drawImage, before its ctx.restore), same rectangle, at globalAlpha 0.62 x coat. It must flip, bob and tilt with the creature.
   b. Goo cap: over the top 45% of the body, a lumpy cream cap made of 6 overlapping circles spread across 0.85 x drawW, each radius 0.16 to 0.22 x drawW. Fill '#fff7ed', outline '#fdba74' 2 px, alpha coat.
   c. Drips: 3 rounded drips hang from the lower edge of the cap, each 0.06 x drawW wide. Add a visual-only number to CreatureRuntime, foamAge: it counts up every frame while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. Each drip's length grows from 0.08 x drawH to 0.22 x drawH over the first 1.5 seconds of foamAge.
   d. Two small white shine arcs on the cap.
   e. Foam puddle: a cream ellipse under the creature's feet (drawn with the shadow, before the sprite), width 1.8 x the shadow radius, alpha 0.45 x coat.
   f. Falling drops: every 0.35 seconds while foamed, one cream drop falls from the cap to the creature's feet (reuse pushParticle).
   g. Reduced Motion and Focus Mode: draw the skin, cap, drips (at full length, still) and puddle. Skip the falling drops.
   h. Wildfire Foam keeps its current small flames for now, drawn on top of the cap (S-75 replaces them).
2. Foam splats on the ground: add a foamSplats list that works like craters (at most 18, oldest removed first, drawn on the ground layer where craters are drawn, under creatures, skipped in Focus Mode like craters). When a foam glob lands, add one splat at the landing point: an irregular blob of 7 lobes, radius 0.55 x the glob's splash radius, fill '#fff7ed' at alpha 0.75 with an orange rim '#fb923c' 2 px, life 2.5 seconds, fading over the last 1 second.
3. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam look (S-74): foam coats the creature (cream skin over the sprite, goo cap, drips, puddle) and leaves splats on the ground. Look only; numbers unchanged."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-74: Fire Foam visibly coats creatures and splats the ground (look only)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Skyreach Bridge, a creature hit by foam looks covered in cream goo with drips, not a few dots. A big creature gets a big coat.
3. The coat fades away about a second before the slow ends.
4. Each glob leaves a splat on the road that fades in a couple of seconds.
5. With Reduced Motion on, the coat still shows, without falling drops.

CLAUDE TESTS AFTER: diff touches only CanvasBattleEngine.ts, BUILD.md and the log; no change to sim.ts, bot.ts or DEFENDERS; screenshots of a foamed Brute, Wisp, Rime Hound and Crag Troll at both sizes, normal and Reduced Motion; frame rate with 20 foamed creatures; Lab W3-L3 rows identical.

---

## S-75: Mega Splatter splats, Wildfire bursts into flame after 2 seconds

Status: cancelled (folded into S-78)
Goes with: Mr. Scott playtest Dec 3 (no visible splatter; Wildfire "pretty bleh")

Why: Mega Splatter should look like one huge glob bursting over a crowd. Wildfire Foam should look like foam that catches fire: coat first, then flames burst out. That is a small rule change for Wildfire: the burn starts 2 seconds after a creature is first coated, instead of right away. Claude ran this in the Lab on Skyreach Bridge Normal and Hard: every number matched today's (the robot rarely picks Wildfire), so no balance change is needed.

PASTE INTO AI STUDIO:

```
Task S-75: give Mega Splatter a big splat and make Wildfire Foam burst into flame 2 seconds after it coats a creature. Do only this task. S-74 must be done first.

Files to change: src/game/CanvasBattleEngine.ts (foam projectile drawing and hit, the foam timer, drawCreatureSprite foam drawing), src/balance/sim.ts (the Wildfire burn start only), src/data/level1.ts (Wildfire desc only), src/data/ellSpanish.ts (Wildfire Spanish desc only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, the slow, maxHits, foam length, Mega Splatter's rules, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio clips, the tutorial, the victory finish, save data.

1. Mega Splatter (foam specialty b), look only:
   a. Its flying glob is twice the size of the normal glob (core 16 px, glow 40 px) and wobbles as it flies.
   b. On landing: one big splat on the ground (the S-74 foamSplats list) with radius equal to the full splash radius and 12 lobes, plus 8 thin streaks flung outward from the center. Screen shake 3. Play sound.sfx('cannon', 80).
   c. For each creature it coats, a foam droplet flies in a short arc from the landing point to that creature over 0.25 seconds. The foam rules still apply at the moment of landing, as now; the droplets are only the look. Skip the droplets in Reduced Motion.
2. Wildfire Foam (foam specialty a), rule change in BOTH the engine and sim.ts, exactly the same:
   a. Use foamAge (S-74) in sim.ts too: it counts up while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. A new foam hit refreshes foamTimer but does not reset foamAge.
   b. The burn (burnDps damage each second) applies only while foamTimer is above 0 AND foamAge is 2.0 seconds or more. burnDps stays 10.
   c. The glob's own hit stays damage type 'fire', so a Crag Troll still stops healing as soon as it is hit. Do not change that.
3. Wildfire look in drawCreatureSprite:
   a. Before it lights (foamAge under 2.0): the normal cream coat from S-74 with a faint orange glow and 2 thin smoke wisps rising, so the student sees it is about to catch.
   b. The moment it lights (foamAge crosses 2.0): a flame burst on the creature, spawnExplosion at the middle of its body, size 40, 'fire', shake 0, plus a quick orange ring.
   c. While burning: the coat turns dark orange (draw the S-74 skin again tinted '#c2410c' at alpha 0.5), 4 to 5 flames rise from the cap, each 0.35 to 0.6 x drawH tall, flickering, with embers rising. This replaces the small flames from S-70.
   d. Reduced Motion: still show the tint and still flames, no flicker, embers or smoke.
4. New Wildfire text. level1.ts desc: "The foam bursts into flame 2 seconds after it lands. Burning creatures take damage, and fire stops healing." ellSpanish.ts: "La espuma estalla en llamas 2 segundos después de caer. Las criaturas en llamas reciben daño, y el fuego detiene la curación."
5. In BUILD.md, Mr. Scott's decisions, add: "Wildfire Foam (S-75): foam bursts into flame 2 seconds after it first coats a creature; the burn waits for that, the glob's own hit still stops Regen at once. Mega Splatter shows one big splat with droplets flying to each coated creature. Claude's Lab check: no balance change."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-75: Mega Splatter splat; Wildfire Foam bursts into flame after 2 seconds."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Mega Splatter: one huge glob, a big splat on the road, foam droplets flying onto the crowd.
3. Wildfire Foam: creatures look coated and smoking, then about 2 seconds later burst into flames and keep burning while coated.
4. A Crag Troll hit by Wildfire stops showing green healing sparks right away.
5. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: engine and sim foamAge and burn start match line for line; s69_71.py Wildfire timeline (no burn damage before 2.0 s, burn after; troll regen stops at hit); Mega Splatter still coats 12 of 15; Lab W3-L3 rows match docs/balance-sweeps/2026-12-03-rail-foam.md; screenshots before and after ignition.

---

## S-76: Rail Turret trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs more)

Status: cancelled (replaced by S-79, Rail field limit 3; Mr. Scott Dec 4)
Goes with: Mr. Scott playtest Dec 3 (Rail stack "massacres everything" on Expert); docs/balance-sweeps/2026-12-03-rail-foam.md

Why: Claude tested a Rail wall on the Lab robot before changing anything. With today's numbers, six Piercing Rails and nothing else win Skyreach Bridge Expert every time. The piercing is the whole trick: with no pierce, the same wall loses by Wave 4. A higher price alone does not stop it (even 80 more per Rail, the wall still wins every time). Both ideas together do. This is a trial on Skyreach Bridge Expert only, because the whole game leans on the Piercing Rail: making the change everywhere dropped every Expert level with Rails far below target, and World 3 Level 1 Expert became unwinnable. If it feels right, Claude retunes it for every Expert level later.

Lab results (8 rolls, Expert): today, Rail wall wins 100% keeping 63% of the Anchor; best plan 100% wins, 100% Anchor; random plans 26%. With this prompt (health 0.34): Rail wall wins 88% but keeps only 25% of the Anchor; best plan (3 to 4 Rails mixed with other towers) wins 100% keeping 72% (the Expert reference is 100% and 78%); random plans 1%.

PASTE INTO AI STUDIO:

```
Task S-76: on World 3 Level 3 (Skyreach Bridge) Expert only, make Piercing Rail hits weaken as they pass through creatures and make each extra Rail Turret cost more. Do only this task.

Files to change: src/data/level1.ts (LevelConfig, W3_LEVEL3, a new helper), src/game/CanvasBattleEngine.ts (Rail firing, building, the snapshot), src/App.tsx (bottom bar and Loadout prices), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), BUILD.md, docs/SESSION-LOG.md.
Leave alone: DEFENDERS.rail numbers, every other level and difficulty (they must play exactly as now), every other defender and creature, W3_LEVEL3 waves and its easy, normal and hard balance, words, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In LevelConfig add an optional setting:
   railRules?: Partial<Record<DifficultyId, { pierceFalloff: number; extraCostPerRail: number }>>;
   In W3_LEVEL3 add: railRules: { expert: { pierceFalloff: 0.6, extraCostPerRail: 50 } },
   and change W3_LEVEL3 balance expert from 0.35 to 0.34. Easy, normal and hard stay 0.34, 0.49, 0.31.
2. Add a helper in level1.ts, used by the engine, sim.ts and bot.ts:
   getDefenderBuildCost(level, difficulty, type, railsOnField) returns DEFENDERS[type].cost, except for 'rail' when level.railRules?.[difficulty] exists: DEFENDERS.rail.cost + extraCostPerRail x railsOnField (railsOnField = Rail Turrets already on the field). So on Skyreach Bridge Expert the first Rail costs 135, the second 185, the third 235. Selling a Rail lowers the next price again.
3. Building (engine): every place that checks or charges cfg.cost for a build uses the helper. The extra cost goes into def.spent, so selling refunds 70% of what was paid. The build toast reads: "Rail Turret (185 crystals). On Expert here, each extra Rail costs 50 more." Upgrade and specialty prices do not change.
4. Prices on screen: add the current build price for each defender to the battle snapshot, and have the bottom bar and the Loadout in App.tsx show that price (and use it for the can-afford check) instead of def.cost.
5. Pierce (engine and sim.ts, the same): in Rail firing, today the first creature takes full damage and every creature after it takes 85%. When level.railRules?.[difficulty] exists, creature number k after the first (k = 1, 2, 3) takes Math.round(baseDmg x pierceFalloff^k): Piercing Rail 62, then 37, 22, 13. Without railRules, keep 85% exactly as now. Look: the hit flash on each later creature is smaller by the same factor, so the student can see the shot weakening.
6. Balance Lab: sim.ts charges builds with the helper. bot.ts uses the helper wherever it estimates what a plan can afford, counting Rails already planned.
7. In BUILD.md, Mr. Scott's decisions, add: "Rail trial (S-76, Claude, Dec 3): on Skyreach Bridge Expert only, Piercing Rail hits weaken 40% per creature (62, 37, 22, 13) and each extra Rail Turret costs 50 more crystals. Expert balance 0.34. Lab (8 rolls): Rail wall wins 88% keeping 25% Anchor; best plan 100% wins, 72% Anchor; random plans 1%. Mr. Scott and his son judge it by playing. Do not spread it to other levels without Claude."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-76: Rail trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs 50 more)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge Expert: the Rail button shows 135, then 185 after one Rail is placed, 235 after two. Selling one brings the price back down.
3. Skyreach Bridge Normal, and Stonewatch Pass Expert: Rail always shows 135.
4. A Piercing Rail shot shows smaller hit flashes on the creatures behind the first.
5. Balance Lab, seed 101: only the Skyreach Bridge Expert row changes; every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only the listed files; allcells.ts on every level (all rows except W3-L3 Expert identical to Test 43); diag2.ts W3-L3 Expert 0.34 over 8 rolls matches docs/balance-sweeps/2026-12-03-rail-foam.md; rail_stack.ts wall plans in the real build; headless price check on the bottom bar and Loadout at both sizes, Spanish on and off; Mr. Scott and his son play Expert.

---

## S-73: Skyreach Bridge gets its own waves and balance (Rime Hounds and Spire Wyverns join the fight)

Status: tested (Test 43, passed)
Goes with: CHECKLIST W3-L3; Test 42; docs/balance-sweeps/2026-12-03-w3l3-s73.md

Why: Skyreach Bridge still borrows the Stonewatch Pass waves, so the new creatures never appear. This list follows the wave design rules: a lone Rime Hound scouts Wave 1, a lone Spire Wyvern scouts Wave 2, small hound packs from Wave 2 on, weight in Waves 5 and 6, and a Rime Hound rush closes Wave 7. Cinder Imps and Splitters are out (the hounds are this level's fast creature). Claude tested it on the Lab robot over 8 rolls with S-72 in place; all four difficulties land on target.

PASTE INTO AI STUDIO:

```
Task S-73: give World 3 Level 3 (Skyreach Bridge) its own waves and balance numbers. Do only this task. S-72 must be done first.

Files to change: src/data/level1.ts (W3_LEVEL3 only: waves and balance), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL2 and every other level, W3_LEVEL3 words, runes, map, defenders, startCrystals (stays 520), countScale (stays normal 0.77), every creature and defender, the Balance Lab code, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In W3_LEVEL3, set its own balance (instead of the one copied from W3_LEVEL2):
   balance: { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.35 },
2. In W3_LEVEL3, set its own waves (instead of the ones copied from W3_LEVEL2). No wavesByDifficulty. Exactly:
   waves: [
     { hp: 1.12, groups: [ { type: 'shieldbearer', count: 4, gap: 2.7 }, { type: 'galewraith', count: 4, gap: 2.1, delay: 3.5 }, { type: 'rimehound', count: 1, gap: 1, delay: 9 } ] },
     { hp: 1.3, groups: [ { type: 'galewraith', count: 6, gap: 1.75 }, { type: 'shrieker', count: 3, gap: 1.85, delay: 3 }, { type: 'shieldbearer', count: 4, gap: 2.4, delay: 6.5 }, { type: 'wyvern', count: 1, gap: 1, delay: 10 }, { type: 'rimehound', count: 4, gap: 0.8, delay: 13 } ] },
     { hp: 1.5, groups: [ { type: 'galewraith', count: 7, gap: 1.5 }, { type: 'weaver', count: 4, gap: 3, delay: 2.5 }, { type: 'wyvern', count: 3, gap: 2.2, delay: 5.5 }, { type: 'cragtroll', count: 2, gap: 3, delay: 8 }, { type: 'rimehound', count: 5, gap: 0.7, delay: 11 } ] },
     { hp: 1.74, groups: [ { type: 'shieldbearer', count: 6, gap: 1.95 }, { type: 'shellback', count: 2, gap: 2.6, delay: 2.5 }, { type: 'galewraith', count: 8, gap: 1.35, delay: 4.5 }, { type: 'wyvern', count: 4, gap: 1.9, delay: 7 }, { type: 'shrieker', count: 4, gap: 1.4, delay: 9 }, { type: 'rimehound', count: 6, gap: 0.6, delay: 12 } ] },
     { hp: 2.0, groups: [ { type: 'galewraith', count: 9, gap: 1.2 }, { type: 'shellback', count: 3, gap: 2.4, delay: 2.2 }, { type: 'cragtroll', count: 3, gap: 2.6, delay: 5 }, { type: 'weaver', count: 4, gap: 2.5, delay: 7.5 }, { type: 'wyvern', count: 5, gap: 1.7, delay: 9.5 }, { type: 'rimehound', count: 8, gap: 0.55, delay: 12 }, { type: 'brute', count: 3, gap: 2.8, delay: 14 } ] },
     { hp: 2.28, groups: [ { type: 'galewraith', count: 10, gap: 1.1 }, { type: 'shieldbearer', count: 7, gap: 1.7, delay: 2 }, { type: 'shellback', count: 4, gap: 2.2, delay: 4.5 }, { type: 'wyvern', count: 6, gap: 1.5, delay: 7 }, { type: 'shrieker', count: 5, gap: 1.2, delay: 9 }, { type: 'cragtroll', count: 3, gap: 2.2, delay: 11.5 }, { type: 'rimehound', count: 10, gap: 0.5, delay: 14.5 } ] },
     { hp: 2.55, groups: [ { type: 'galewraith', count: 10, gap: 1 }, { type: 'shellback', count: 5, gap: 2, delay: 2 }, { type: 'shieldbearer', count: 7, gap: 1.6, delay: 4 }, { type: 'weaver', count: 5, gap: 2.1, delay: 6.5 }, { type: 'wyvern', count: 7, gap: 1.4, delay: 8.5 }, { type: 'brute', count: 4, gap: 2.35, delay: 11 }, { type: 'rimehound', count: 8, gap: 0.7, delay: 20 } ] },
   ],
   W3_LEVEL2 must keep its own waves and balance exactly as they are now.
3. The Intel button in Skyreach Bridge should now list the Rime Hound and the Spire Wyvern (it lists the creatures in the level's waves). Their card text is already in src/data/intel.ts from S-71; do not change it. Every word on both cards must play in Leda's voice when tapped. If a word has no clip, record it in Leda's voice and run npm run check:audio (0 problem clips).
4. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) has its own waves (S-73): Rime Hound scout in Wave 1, Spire Wyvern scout in Wave 2, hound packs from Wave 2, a Rime Hound rush closes Wave 7; no Cinder Imps or Splitters. Balance easy 0.34, normal 0.49, hard 0.31, expert 0.35 (Claude, Lab robot, 8 rolls). Do not change without Claude."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-73: Skyreach Bridge has its own waves and balance; Rime Hounds and Spire Wyverns in the fight."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge on Normal: one fast icy hound runs alone near the end of Wave 1; one Spire Wyvern flies alone in Wave 2; Stonewatch Pass still plays its own waves (a lone Crag Troll in its Wave 1).
3. A Frost Totem shows "Frostproof!" once when a hound walks through it, and the hound does not slow; Fire Foam slows it.
4. Intel in Skyreach Bridge shows Rime Hound and Spire Wyvern cards, and tapped words play in Leda's voice.
5. Balance Lab, seed 101, Skyreach Bridge row: random plans win about Easy 92, Normal 61, Hard 54, Expert 22 (Hard is a lucky roll, Normal a slightly unlucky one; the 8-roll averages are 91, 65, 46, 26). Every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only W3_LEVEL3 waves and balance; W3_LEVEL2 unchanged; allcells.ts on every level (all other rows identical to Test 42); diag2.ts on W3-L3 over 8 rolls matches docs/balance-sweeps/2026-12-03-w3l3-s73.md; headless Wave 1 and 2 scout timing; s71_intel.py taps every word on both new cards; Mr. Scott plays it once on Normal.

---

## S-72: Lab robot: the "fast pack" rule is for frostproof creatures only

Status: tested (Test 43, passed)
Goes with: Test 42 problem 1

Why: S-71 taught the Lab robot to answer fast packs (speed 2.0 or more) with Fire Foam, a Golem or a Tesla Spire. Claude's prompt set that line at speed 2.0, which also catches Wisps, Bats and Cinder Imps. So the robot now builds differently in every World 1 to World 3 level, and its numbers drifted far from the tuned ones (for example World 1 Level 2 Normal: random plans 66% to 52%, best plan 100% to 70%). The game itself did not change; only the robot's measuring did. Claude tried this fix on a copy: all 48 older rows match the old robot exactly again.

PASTE INTO AI STUDIO:

```
Task S-72: in the Balance Lab robot, the fast-pack rule from S-71 applies only to frostproof creatures (the Rime Hound). Do only this task.

Files to change: src/balance/bot.ts only (two lines), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other line of bot.ts, sim.ts, the game engine, every level, creature and defender, words, speech, audio, save data, EXPERT_CEILING.

1. In analyzeWaveThreats in src/balance/bot.ts, change
     if (cfg.speed >= 2.0) {
   to
     if (cfg.speed >= 2.0 && cfg.frostproof) {
2. In getTowerEffectiveness in src/balance/bot.ts, change
     if (cfg.speed >= 2.0 && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   to
     if (cfg.speed >= 2.0 && cfg.frostproof && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   Change nothing else.
3. In BUILD.md, Mr. Scott's decisions, add: "The Lab robot's fast-pack answer (Fire Foam, Golem, Tesla) applies only to fast frostproof creatures, so World 1 to World 3 Level 2 Lab numbers match their tuning (S-72)."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-72: Lab fast-pack rule limited to frostproof creatures; older Lab rows back to their tuned values."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game plays exactly as before (the Lab robot is the only thing changed).
3. Balance Lab, seed 101: World 1 Level 2 Normal shows random plans 66% and 100W/99A again.

CLAUDE TESTS AFTER: diff is the two lines; allcells.ts on every level matches the pre-S-71 robot exactly (Test 42 table).

---

## S-71: Rime Hound and Spire Wyvern (new creatures for Skyreach Bridge)

Status: tested (passed, Test 42; robot fast-pack rule fixed in S-72)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge)

Why: Skyreach Bridge gets two new creatures that need a mix of defenders. Rime Hounds run in fast packs and shrug off ice, so the Frost Totem stops working on them and the new Fire Foam Tower earns its place. The Spire Wyvern flies over the bridges, so foam and trail defenders cannot touch it. This prompt adds them to the game and the Lab with Intel cards. They do not go into any wave yet; S-72 does that after Claude tests the waves on the Lab robot.

PASTE INTO AI STUDIO:

```
Task S-71: add two new creatures, the Rime Hound and the Spire Wyvern. Do only this task. Do not put them in any wave yet.

Files to change: src/data/level1.ts (CreatureType, CreatureDef, CREATURES), src/game/CanvasBattleEngine.ts (the frostproof rule, drawing), src/balance/sim.ts and src/balance/bot.ts (same rules), src/game/sprites.ts (two new sprites), two new sprite images in src/assets/images, src/data/intel.ts (two cards), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every existing creature and defender, every level's waves and balance numbers, words, speech, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add to CreatureDef an optional field frostproof?: boolean.
2. Frostproof rule (engine and sim.ts, same code). A frostproof creature is never slowed or frozen by:
   - the Frost Totem ring (all levels, Glacier Totem and Blizzard Totem). Blizzard Totem's damage still hurts it.
   - the Glacier Totem's freeze (freezeEvery).
   - the Time Freeze hero power (it keeps running while others are frozen).
   Every other slow still works on it: Fire Foam, Spike Pit slow, Gravity Snare, Gravity Well.
   Look: no frost tint on a frostproof creature inside a Frost ring. The first time one walks into a Frost ring in a battle, show floating text "Frostproof!" over it once.
3. Rime Hound: id 'rimehound', name "Rime Hound", hp 80, speed 2.4, anchor 1, shards 3, hit 8, size 0.9, frostproof true.
   Sprite: a lean wolf-like hound with pale blue frost-crusted fur, icicle spikes along its back and glowing cyan eyes, hand-inked, 1:1 on pure white, facing the same way as the other walking creatures. Under 120 KB.
4. Spire Wyvern: id 'wyvern', name "Spire Wyvern", hp 150, speed 1.35, anchor 2, shards 6, hit 14, size 1.15, flying true, armor 0.3, gravityResist 0.6.
   Sprite: a lean gray-silver wyvern with leathery wings, stone-colored scales and purple rift light in its wing veins, hand-inked, 1:1 on pure white, same facing as the other fliers. Under 120 KB.
5. Intel cards in src/data/intel.ts (exact text):
   rimehound:
     does: "Rime Hounds run in fast packs. Ice cannot slow them, so a Frost Totem and Time Freeze do nothing to them."
     beats: "Sticky foam still slows them down. A Golem can block the pack, and a Tesla Spire can zap the whole group."
     esDoes: "Los Rime Hounds corren en grupos rápidos. El hielo no los frena, así que un Frost Totem y Time Freeze no les hacen nada."
     esBeats: "La espuma pegajosa sí los frena. Un Golem puede bloquear al grupo, y una Tesla Spire puede electrocutar a todos."
   wyvern:
     does: "The Spire Wyvern flies over the bridges, so foam, spikes and Golems cannot touch it. Its scales block some damage."
     beats: "Archers, Tesla Spires and Rail Turrets can hit it in the air, so mix them in with your foam."
     esDoes: "El Spire Wyvern vuela sobre los puentes, así que la espuma, los pinchos y los Golems no lo tocan. Sus escamas bloquean algo de daño."
     esBeats: "Los Archers, las Tesla Spires y las Rail Turrets pueden darle en el aire, así que combínalos con tu espuma."
   World 3 cards use tap-a-word audio. Every word on these cards must play in Leda's voice when tapped. If a word has no clip yet, record it in Leda's voice and run npm run check:audio (0 problem clips).
6. Balance Lab: sim.ts applies the frostproof rule exactly like the game. In bot.ts the counter-aware buyer does not count the Frost Totem as a slow for a level whose creatures are mostly frostproof, and treats Fire Foam, Golem and Tesla as counters for fast packs (speed 2.0 or more). Fliers already need Archer, Tesla or Rail; keep that rule.
7. In BUILD.md, Mr. Scott's decisions, add: "Rime Hound (fast packs, frostproof: Frost Totem, Glacier freeze and Time Freeze do not slow it; foam, spikes and gravity still do) and Spire Wyvern (flier, armor 0.3) are Skyreach Bridge's new creatures (S-71). Starting numbers; Claude tunes them and places them in waves (S-72)."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-71: Rime Hound and Spire Wyvern added (not in waves yet)."
9. This prompt adds art and audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass, and npm run check:audio shows 0 problem clips.
2. No level's waves changed: every level plays exactly as before.
3. In Teacher Mode, the Intel card text is correct for both creatures, and every word on the cards plays in Leda's voice when tapped.
4. Both sprites show on a clean background (no white box).
5. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: force-spawn Rime Hounds into a Frost ring, a Glacier freeze and Time Freeze (no slow, "Frostproof!" once), then into foam and a Spike Pit (slowed); Spire Wyvern never targeted by Foam, Spike, Golem or Acid; game and Lab sim match on one fixed setup; card word clips; then design the S-72 waves on the Lab robot over 8 rolls.

---

## S-70: Fire Foam Tower (new defender for Skyreach Bridge)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott's tower idea (Nov 29)

Why: Mr. Scott's own tower idea. It sprays sticky foam that keeps slowing creatures after they walk away, which the Frost Totem cannot do. The Rime Hounds in S-71 shrug off ice, so the foam becomes the student's main slow in this level. Upgrades make the foam last longer; one specialty sets it on fire, the other splatters a whole crowd.

PASTE INTO AI STUDIO:

```
Task S-70: add a new defender, the Fire Foam Tower, unlocked in World 3 Level 3 (Skyreach Bridge). Do only this task.

Files to change: src/data/level1.ts (DefenderType, DEFENDERS, ALL_DEFENDER_ORDER, W3_LEVEL3.defenders), src/game/CanvasBattleEngine.ts (firing, the foam timer, drawing), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), src/game/sprites.ts (new sprite), one new sprite image in src/assets/images, src/data/ellSpanish.ts (Spanish name and descriptions), BattleHUD.tsx only if a defender list there needs the new type, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other defender and creature, every level's waves and balance numbers, World 3 Levels 1 and 2 and every earlier level, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add DefenderType 'foam', named "Fire Foam Tower", shortName "Foam", kind 'tower'. Add it to the end of ALL_DEFENDER_ORDER.
   desc: "Sprays sticky foam that keeps slowing creatures even after they walk away. Ground creatures only."
2. Numbers (starting numbers; Claude retunes them after testing):
   - cost 105, up [70, 110]
   - Level 1: dmg 4, range 5.4, rate 0.9, splash 1.5, maxHits 3, foam 2.5, slow 0.45
   - Level 2: dmg 5, range 5.8, rate 0.95, splash 1.6, maxHits 3, foam 3.0, slow 0.48
   - Level 3: dmg 6, range 6.2, rate 1.0, splash 1.7, maxHits 4, foam 3.5, slow 0.5
   - Specialty a, "Wildfire Foam", cost 170: dmg 6, range 6.4, rate 1.0, splash 1.8, maxHits 4, foam 3.5, slow 0.5, burnDps 10. desc: "The foam catches fire. Foamed creatures burn, and burning stops healing."
   - Specialty b, "Mega Splatter", cost 170: dmg 5, range 6.6, rate 0.55, splash 3.2, maxHits 12, foam 3.5, slow 0.5. desc: "One huge glob coats a whole crowd in foam."
3. How it fires: like the Acid Sprayer's lobbed glob (copy that code path), with these differences:
   - It never targets flying creatures.
   - Damage type 'physical'. Wildfire Foam's damage type is 'fire' (so it sets burnTimer and stops Regen, like the Ember Cannon).
   - It hits at most maxHits creatures in the splash, the ones nearest the landing point.
   - Add a new creature timer, foamTimer (in CreatureRuntime in the engine and in sim.ts). Every creature hit gets foamTimer = foam seconds, times (1 - slowResist x 0.5).
   - While foamTimer is above 0 the creature is slowed: slowMult is at most 1 - slow x (1 - slowResist), the same formula the Frost Totem uses. Count foamTimer down every frame. A stronger slow from another defender still wins, the same as today.
   - Wildfire Foam only: while foamTimer is above 0 the creature takes burnDps fire damage per second (damage type 'fire', so burnTimer stays set).
   - Look: a white-orange foam glob and a foam splash. A foamed creature shows white foam blobs on it while foamTimer is above 0, with small flames for Wildfire Foam. No extra effect in Focus Mode or Reduced Motion beyond the blobs.
4. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a stout brass and stone tower with a wide nozzle on top, a glass tank of glowing orange foam, and small vents. Under 120 KB. Same sprite for all levels of the tower, the way the other towers do.
5. Unlock: add 'foam' to the end of W3_LEVEL3.defenders. No other level gets it yet.
6. Spanish (ellSpanish.ts): nameEs "Torre de Espuma de Fuego", descEs "Rocía espuma pegajosa que sigue frenando a las criaturas aunque se alejen. Solo criaturas de tierra." Specialty a: "Espuma Incendiaria", "La espuma se prende fuego. Las criaturas con espuma se queman, y el fuego detiene la curación." Specialty b: "Mega Salpicadura", "Una bola enorme cubre de espuma a todo un grupo."
7. Balance Lab: sim.ts plays the Fire Foam Tower exactly like the game (same targeting, maxHits, foamTimer, slow, Wildfire burn, no fliers). In bot.ts, random plans may pick it whenever the level offers it. The counter-aware buyer treats it as a slow (like Frost) and Wildfire Foam as a counter for regen creatures (like Ember and Acid).
8. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam Tower (S-70): Mr. Scott's tower idea, World 3 Level 3's new defender. Sticky foam slows ground creatures and lasts 2.5 to 3.5 seconds after a hit; Wildfire Foam burns and stops Regen; Mega Splatter coats up to 12. Starting numbers; Claude tunes them."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-70: Fire Foam Tower added to Skyreach Bridge."
10. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the Fire Foam Tower in the Loadout; Stonewatch Pass and earlier levels do not.
3. It shoots foam at ground creatures only. Creatures it hits show foam and stay slow for a couple of seconds after they leave its range.
4. Wildfire Foam makes foamed creatures burn; a Crag Troll stops showing green healing sparks while foamed.
5. Mega Splatter coats a big group with one shot.
6. Spanish captions show the Spanish name and description.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: place a Foam Tower, force-spawn ground creatures and a flier, check no shots at fliers, maxHits, foamTimer length with and without slowResist, slow lasting after leaving range, Wildfire burn and burnTimer against a Crag Troll, Mega Splatter count; game and Lab sim match on one fixed wave; sprite size and keying; Spanish text.

---

## S-69: Skyreach Bridge gets its own map (three spires, two rope bridges)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott (Dec 2: no reused maps)

Why: World 3 Level 3 borrows the Stonewatch Pass map. This prompt gives it its own map only. Waves, creatures and balance stay borrowed for now; the new defender (S-70), creatures (S-71) and waves (S-72) come next.

PASTE INTO AI STUDIO:

```
Task S-69: give World 3 Level 3 (Skyreach Bridge) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL3 map fields only), src/game/sprites.ts (the 'w3-l3' map entry only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1, W3_LEVEL2 and their maps, every other level, W3_LEVEL3 words, runes, waves, balance, defender list, cutscenes and locks, every creature and defender, speech, audio, the tutorial, the victory finish, save data, the Balance Lab code and EXPERT_CEILING.

1. Make a new battlefield image: src/assets/images/map_w3_l3_skyreach_bridge_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Style: the same World 3 look as the Dawnbreak Terrace and Stonewatch Pass maps (2.5D top-down hand-inked illustration, sunlit, pale cobblestone road the same width). This level is high above the clouds: three flat-topped stone spires with grass on top, rising out of a sea of white clouds. Open buildable grass on the spire tops, no painted tower pads.
   Layout (positions are fractions of width and height, measured from the top left):
   - Left spire (top roughly x 0.06 to 0.32, y 0.08 to 0.42). The purple rift swirls inside a broken stone arch near its top left (about 0.12, 0.16). The road leaves the arch, curves across the spire top and reaches its right edge (about 0.31, 0.34).
   - First rope-and-plank bridge: from (0.31, 0.34) down and right across the clouds to the center spire (about 0.43, 0.42).
   - Center spire, the biggest (top roughly x 0.42 to 0.70, y 0.28 to 0.66). The road makes a wide loop around it: it arrives at the upper left (about 0.44, 0.40), runs right across the top (about y 0.34), down the right side (about x 0.66), and back left along the bottom (about y 0.60) to the lower left of the spire (about 0.47, 0.62). The open grass inside the loop is wide enough for several towers.
   - Second rope-and-plank bridge: from (0.47, 0.62) down and slightly left across the clouds to the lower spire (about 0.42, 0.72).
   - Lower spire (top roughly x 0.32 to 0.56, y 0.70 to 0.95). The road ends at the Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) at about (0.45, 0.85).
   - Both bridges are narrow planks on ropes with clouds below. Nothing but clouds under and beside them.
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) clouds only, so the Rift Locks bar stays clear. Keep the right 12 percent of the image clouds or a distant spire, with nothing the student needs there.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l3' at the new image. 'w3-l2' stays on the Stonewatch Pass image.
3. In W3_LEVEL3 (src/data/level1.ts) give the level its own map fields instead of copying W3_LEVEL2:
   - pathUv: trace the center line of the painted road from the rift arch to the Anchor platform, 22 to 30 points, so creatures walk on the road and across both bridges.
   - riftUv at the arch, campUv on the Anchor platform, wardenUv on open ground just right of the Anchor.
   - riverUv: [].
   - noBuildPolys: all the clouds around and between the spires, the spire cliff edges, the rift arch, and the clouds under both bridges. Label each one. Towers may go on all open grass on the three spire tops, including inside the center loop. Towers can never sit on a bridge.
   - backdropImage: the new image.
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road, including onto both bridges. The existing rule stays: no trail defenders in the first quarter of the trail.
5. If src/balance/bot.ts has map-specific tower spots for 'w3-l3' (it should not), remove only that. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) map: three spires above the clouds joined by two rope bridges; the road loops around the center spire; bridges are trail only (S-69)."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-69: Skyreach Bridge has its own three-spire map; waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the new spire map; Stonewatch Pass still shows its switchbacks.
3. Creatures walk on the painted road the whole way, including across both bridges.
4. Towers cannot go on the clouds or the bridges; they can go on all three spire tops and inside the center loop.
5. A Spike Pit snaps onto a bridge.
6. Nothing important sits under the Rift Locks bar in the bottom-left corner.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; overlay pathUv and noBuildPolys on the image (tools/studio-tests/overlay.py) at both sizes and check the road match; force-spawn creatures and watch them cross both bridges; try towers on every no-build area, both bridges and inside the loop; Spike Pit on each bridge; Lab run on W3-L3 (all four difficulties) to see where the borrowed waves land before S-72.

---

## S-68: Speak mode checks the long u in cube, cute and use

Status: tested (passed, Test 42)
Goes with: Test 41 problem 1; S-65 Azure benchmark (Studio SESSION-LOG, Dec 3)

Why: Azure sends the long u in cube, cute, mule, mute, fuse, fume, use and the runes pume, vune and hube as one combined sound, "ju". The game's vowel list has no "ju", so speak mode skips the vowel check for those words and passes anything Azure scores 40 or more. The S-65 benchmark proved it: "cub" passed for "cube" 4 out of 4 times. A student who drops the silent e still earns the word. Claude tried this one change on a copy of the Studio code: cub, cab and cut now miss, a correct cube still passes, and the 150 saved mic tries from World 1 and 2 score exactly the same.

PASTE INTO AI STUDIO:

```
Task S-68: score Azure's combined "ju" sound as the vowel u, so speak mode checks the long u in cube, cute, mule, mute, fuse, fume, use, pume, vune and hube. Do only this task.

Files to change: src/lib/speech.ts (scoreAzureWord only), BUILD.md (section 4 C only), docs/SESSION-LOG.md.
Leave alone: every word list, the tap-only (noSpeak) list, PATTERN_RULES, audio, the engine, the Balance Lab, every other function in speech.ts.

1. In scoreAzureWord, find this line:
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = w.phonemes || [];
   Replace it with:
     // Azure sends long u after a y sound (cube, use) as one combined 'ju' sound. Score it as the vowel u.
     const juToU = (q: string) => (q === 'ju' ? 'u' : q);
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = (w.phonemes || []).map(
       (q: any) => ({ ...q, p: juToU(q.p), best: Array.isArray(q.best) ? q.best.map((b: any) => ({ ...b, p: juToU(b.p) })) : q.best })
     );
   Change nothing else in speech.ts.

2. Rerun the multi-voice Azure speech benchmark (BUILD.md section 4 B) on cube, cute, mule, mute, fuse, fume, use, pume, vune, hube, tube and rule read correctly, plus these swaps that must miss: cub for cube, cut for cute, mutt for mute, fuzz for fuse, up for use, hub for hube. List every result in the session log. If a correct reading now fails, or a swap still passes, stop and report it to Mr. Scott; do not change anything else to fix it.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-68: Azure's combined ju sound is scored as long u; cub for cube now misses." In BUILD.md section 4 C, add to the Silent-E line: "Azure's combined 'ju' sound (cube, use) is scored as the vowel u."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and the session log lists the benchmark results with every swap missing.
2. Speak mode in Skyreach Bridge: say "cube" clearly and it passes; say "cub" for cube and it misses.
3. A World 1 short u word (like "cub" or "sun") still passes when read right.

CLAUDE TESTS AFTER:
- Diff touches only the listed files and only that line in speech.ts.
- tools/studio-tests/s65_ju.mts: cube passes; cub, cab, cut and hub miss.
- mic_replay.mts on all three fixtures in plain, grace and Spanish modes: same results as before S-68.
- s64_speech.mts: all 24 cases as expected.

---

## S-55: Victory finish (watch the last creature fall, earn stars, fade into the cutscene)

Status: tested (passed, Test 36)
Goes with: CHECKLIST victory finish (Mr. Scott, Nov 30)

Why: when the last creature dies, the game jumps away in the same instant. The student never sees the battle end. Wanted: the last creature falls, a short celebration with stars, then a smooth fade into the victory cutscene.

PASTE INTO AI STUDIO:

```
Task S-55: add a victory finish. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts, src/components/BattleHUD.tsx, src/App.tsx (wiring and the new phase only), src/components/CutscenePlayer.tsx (victory fade-in only), src/index.css, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance (the Balance Lab), level data, balance, waves, star thresholds, crystals, words, speech, audio files, cutscene art and narration, the tutorial, ResultsScreen, save data, and everything about losing.

1. In CanvasBattleEngine.ts add a new phase 'victory'. Use it in two places in the wave completion check: (a) the Final Wave is cleared, (b) the last Bonus Surge wave is cleared. Bank the win, stars, anchor and wave bonus exactly as now, but do not show the milestone panel or call finishBattle yet.
2. While the phase is 'victory': keep drawing and keep running effects (stepEffects) so the last death, explosions and sparks finish. Do not run stepSimulation. Clear projectiles still in the air. Clear the selected tower and build selection. Ignore battlefield clicks, hero powers, Send Wave, upgrade, sell and Start Bonus Surge. Set music to calm and play sfx('win') once (remove the second 'win' sound when the milestone panel opens). Add gold and cyan spawnBurst effects at the Anchor, except in Focus Mode or Reduced Motion.
3. Run a victory hold timer of 1.5 real seconds (not affected by game speed; it waits while paused or while Settings is open).
   - After the hold, if this was the Final Wave and the level has Bonus Surge waves: switch to phase 'milestone' (the existing panel).
   - Otherwise (no Bonus Surge on this level, or the last Bonus wave was just cleared): stay in 'victory' and set a snapshot flag victoryReady = true.
4. In BattleHUD.tsx, when phase is 'victory' and victoryReady is true, show a centered panel in the same style as the milestone panel:
   - Three large stars. Earned stars pop in one at a time, 0.45 seconds apart, each with sfx('tap'). Stars not earned stay gray.
   - Title: "Rift Sealed!" and, when Spanish captions are on, "¡Grieta sellada!" under it.
   - One large button: "Continue" (Spanish captions on: "Continue · Continuar"). The panel waits for the button. No countdown.
   - The stars shown are the same number the results screen will show.
5. In the existing milestone panel, pop its earned stars in the same way.
6. Fade out: pressing Continue, or "Seal the Rift & Finish Level" on the milestone panel, fades the battle screen to black over 0.6 seconds, then finishes the level the same way as now (finishBattle with a win). Block double presses. The victory cutscene then fades in from black over 0.6 seconds. The defeat cutscene is unchanged.
7. If the Anchor falls (including during Bonus Surge), behave exactly as now: no victory finish.
8. Reduced Motion or Focus Mode: no pop animation, no bursts, no fades. Stars appear at once. The 1.5 second hold stays.
9. In BUILD.md, Mr. Scott's decisions, add: "Victory finish (Mr. Scott, Nov 30; Claude, S-55): after the last creature falls the battle holds 1.5 seconds, then shows stars, then fades into the victory cutscene when the student continues. No countdown."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-55: victory finish with a short hold, star celebration and fade into the victory cutscene."
11. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass.
- Win a level with Bonus Surge (World 1 Level 1): you see the last creature die, about 1.5 seconds pass, then the milestone panel appears with stars popping in. "Seal the Rift & Finish Level" fades into the victory cutscene, then results with the same stars.
- Choose Bonus Surge and clear all 3 waves: hold, star panel with Continue, fade, cutscene, results.
- Win World 1 Level 5 (no Bonus Surge): hold, star panel with Continue, fade, cutscene, results.
- Losing looks the same as before.
- With Reduced Motion on, the stars and screens appear without animation.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless at 1366 x 768 and 1093 x 614, force a win with and without Bonus Surge and a finished Bonus Surge; screenshot the hold and both panels; check the win and stars save once; check a loss, Reduced Motion and the console. Mr. Scott checks by hand: sound and feel.

---

## S-54: Tutorial ends with "keep reading" instead of forcing Wave 1

Status: tested (passed, Test 35)
Goes with: Mr. Scott's tutorial report (Dec 2), Test 33

Why: World 1 Level 1 starts with 105 crystals. The tutorial has the student read 1 word (+12), build an Archer (60) and a Spike Pit (40), which leaves about 17. Step 10 then says the Archer can be made stronger, but an upgrade costs 145. Step 15 is the only way out and it forces Wave 1, so the student starts the first battle broke, with 7 words still left before the wave would normally come. Fix: step 10 says upgrades come later, and step 15 points at the Rune Forge, tells the student to keep reading, and ends the tutorial with a button. Wave 1 then comes the normal way (after the level's words, or when the student taps the wave button).

```
Task S-54: fix the end of the World 1 Level 1 tutorial. Do only this task.

Files to change: src/data/tutorial.ts, src/components/SpotlightTutorial.tsx (button label only), public/assets/audio/tts-cache/Leda_tut_10.mp3, public/assets/audio/tts-cache/Leda_tut_15.mp3, docs/SESSION-LOG.md.
Leave alone: steps 1 to 9 and 11 to 14, src/App.tsx tutorial advance logic, the engine (CanvasBattleEngine.ts), costs, startCrystals, balance, waves, words, speech, the Skip tutorial button, save data.

1. In src/data/tutorial.ts, step tut-10: keep primaryTarget, secondaryTarget and advance ('popupThenNext'). Change the text to exactly:
   en: "Tap your Archer Tower. Later, when you have more crystals, you can make it stronger here. You can also sell it to build somewhere else."
   es: "Toca tu Torre de Arqueros. Más tarde, cuando tengas más cristales, puedes hacerla más fuerte aquí. También puedes venderla para construir en otro lugar."
2. In src/data/tutorial.ts, step tut-15: change primaryTarget to { kind: 'dom', target: 'forge' } and advance to 'next'. Change the text to exactly:
   en: "Keep reading to earn more crystals. The first wave comes after a few more words. You can also tap the wave button when you are ready."
   es: "Sigue leyendo para ganar más cristales. La primera ola llega después de unas palabras más. También puedes tocar el botón de ola cuando estés listo."
3. In src/components/SpotlightTutorial.tsx, on the last step only, the Next button reads "Got it" (Spanish caption mode: "Entendido"). Pressing it ends the tutorial the same way Next on the last step already does (completeTutorial). Do not change the button on other steps.
4. Re-record Leda_tut_10.mp3 and Leda_tut_15.mp3 in Leda's voice with the new English text, the same way as the other tts-cache clips (64 kbps mono mp3), replacing the old files. No live TTS for these steps.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-54: tutorial step 10 says upgrades come later; step 15 points at the Rune Forge and ends with Got it instead of forcing Wave 1."
6. This prompt adds audio: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Play World 1 Level 1 from the start (fresh save or Teacher Mode reset). Step 10 shows and speaks the new text. Step 15 spotlights the Rune Forge, shows the new text, and the voice matches it.
- Tapping Got it closes the tutorial. No wave starts. The wave counter shows 7 words to go (8 minus the 1 tutorial word).
- Reading 7 more words starts Wave 1 the normal way; tapping the wave button before that starts it early.
- Skip tutorial still works at any step.
- Synced to GitHub (Sync now).
```

CLAUDE TESTS AFTER: diff touches only the listed files; play the tutorial headless at 1366 x 768 and 1093 x 614 through Got it; check no wave starts and the counter reads 7; read words until Wave 1 starts; check both clips exist and are new.

---

## S-53: Retune 8 balance numbers (random plans win on target)

Status: tested (passed, Test 34)
Goes with: CHECKLIST "Retune the 8 cells", Test 32, Test 31 problem 1

Why: after S-52 the Lab shows the true random-plans numbers, and 8 cells were 10 or more points off their target. Health alone fixes all 8. Claude checked every new number on the Lab robot over 8 word rolls: random plans win lands within 3 points of target in every cell, and the best plan still wins 98 to 100%. No waves, countScale or other difficulties change.

| Cell | Now | New | Random plans win, 8 rolls (target) | Lab W / A, 8 rolls |
|---|---|---|---|---|
| W1-L2 Normal | 0.95 | 0.87 | 65% (65) | 98W / 94A |
| W1-L3 Normal | 0.75 | 0.81 | 64% (64) | 100W / 92A |
| W1-L3 Hard | 0.65 | 0.59 | 48% (49) | 93W / 81A |
| W1-L5 Normal | 0.70 | 0.74 | 65% (63) | 99W / 91A |
| W2-L1 Hard | 0.50 | 0.45 | 48% (48) | 96W / 91A |
| W2-L2 Hard | 0.35 | 0.39 | 49% (48) | 100W / 85A |
| W2-L3 Normal | 0.50 | 0.57 | 61% (62) | 99W / 89A |
| W2-L5 Hard | 0.30 | 0.33 | 49% (47) | 98W / 75A |

```
Task S-53: change eight balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other number in each balance line, waves, wavesByDifficulty, countScale, creatures, defenders, costs, startCrystals, the Balance Lab code, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change only these numbers in each level's balance line:
   - level w1-l2: balance.normal 0.95 to 0.87. Keep easy 0.60, hard 0.63, expert 0.90.
   - level w1-l3: balance.normal 0.75 to 0.81 and balance.hard 0.65 to 0.59. Keep easy 0.50, expert 0.72.
   - level w1-l5: balance.normal 0.70 to 0.74. Keep easy 0.60, hard 0.48, expert 0.56.
   - level w2-l1: balance.hard 0.50 to 0.45. Keep easy 0.50, normal 0.60, expert 0.57.
   - level w2-l2: balance.hard 0.35 to 0.39. Keep easy 0.20, normal 0.45, expert 0.53.
   - level w2-l3: balance.normal 0.50 to 0.57. Keep easy 0.45, hard 0.45, expert 0.56.
   - level w2-l5: balance.hard 0.30 to 0.33. Keep easy 0.40, normal 0.56, expert 0.39, countScale normal 0.77.
2. In BUILD.md, Mr. Scott's decisions, add this line at the end of the list:
   "- Dec 2 retune (Claude, S-53, from the Lab after S-52): W1-L2 Normal 0.87; W1-L3 Normal 0.81 and Hard 0.59; W1-L5 Normal 0.74; W2-L1 Hard 0.45; W2-L2 Hard 0.39; W2-L3 Normal 0.57; W2-L5 Hard 0.33. These replace the older numbers for those cells. Do not change them without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-53: retuned 8 balance numbers from the Balance Lab (W1-L2 Normal, W1-L3 Normal and Hard, W1-L5 Normal, W2-L1 Hard, W2-L2 Hard, W2-L3 Normal, W2-L5 Hard)."
4. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass. Only the eight numbers above changed in src/data/level1.ts.
- Balance Lab, seed 101, all levels, Plays like Mr. Scott, target reader. Random plans win should read about:
  W1-L2 Normal 66%, W1-L3 Normal 66%, W1-L3 Hard 49%, W1-L5 Normal 64%, W2-L1 Hard 52%, W2-L2 Hard 53%, W2-L3 Normal 60%, W2-L5 Hard 53%.
  Lab W / A about: W1-L2 Normal 100/99, W1-L3 Normal 100/76, W1-L3 Hard 100/96, W1-L5 Normal 100/97, W2-L1 Hard 100/96, W2-L2 Hard 100/84, W2-L3 Normal 100/96, W2-L5 Hard 100/77.
  Every other row the same as before (Test 31 seed 101 column).
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff of level1.ts shows only the 8 numbers; BUILD.md line and log entry; full Lab run on seeds 101 and 202 (allcells.ts). Seed 101 is an unlucky roll for W1-L3 Normal Anchor (76A; 8-roll average 92A), so do not retune that from seed 101 alone.

---

## S-52: Balance Lab: each random plan gets its own word roll

Status: tested (passed Dec 2, 2c2f9bc: code identical to Claude's tested copy; seed 101 matches all 48 cells)
Goes with: CHECKLIST "Lab fix" (Mr. Scott approved Dec 2), Test 30

Why: the Lab plays all 200 random plans on one shared word roll. A lucky roll (an early Mega Forge) lets most plans win, an unlucky one sinks most of them, so "random plans win" swung from 27% to 79% on W1-L4 Hard depending on the seed, and the Lab's balance suggestions swung with it. Fix: each random plan also plays once on its own word roll, and only that result counts toward "random plans win". Ranking, refining, the best plan, the good plan and Anchor stay on the shared roll, so those numbers do not move at all. Claude tested the exact code: best plan and Anchor match in all 48 cells; random plans win now stays within a few points across Lab seeds (W1-L4 Hard 38 to 49, was 27 to 79). The Lab takes about a third longer.

```
Task S-52: in the Balance Lab, count each random plan's win on its own word roll. Do only this task.

Files to change: src/balance/bot.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labRunner.ts, the Lab screen, every level, wave list, balance number, creature, defender and cost, words, speech, audio, the tutorial, save data.

1. In src/balance/bot.ts, inside runBalanceBot, in "Phase 1: Evaluate counter-aware random plans", find these lines:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    if (entry.evalPlan.result.win) randomWins += 1;
    candidates.push(entry);

   Replace them with exactly:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    // S-52: count this plan's win on its own word roll, so "random plans win"
    // averages over 200 different rolls instead of one shared roll.
    // Ranking and refining still use the shared roll above.
    const ownRollSeed = ((seed * 2654435761 + (i + 1) * 2246822519 + 374761393) >>> 0) || i + 7;
    const ownRollResult = runSimWithSeed(entry.evalPlan.plan, ownRollSeed, saveHeroPowers);
    completedEvals += 1;
    if (ownRollResult.win) randomWins += 1;
    candidates.push(entry);

   Do not change evaluateGenes, the shared roll (primarySimSeed), the order plans are made, or anything in Phase 2 or Phase 3.
2. In the same function, in totalPlannedEvals, change "randomPlans +" to "randomPlans * 2 +" so the progress bar stays right.
3. In src/balance/labTypes.ts, the results header has this text twice: "word-roll seeds per cell)". Change both to "word-roll seeds per cell; each random plan on its own word roll)".
4. In BUILD.md, Mr. Scott's decisions, add: "The Balance Lab plays each random plan once on its own word roll and counts only that result for random plans win, so one lucky or unlucky roll cannot swing it. Ranking, the best plan, the good plan and Anchor stay on the shared roll. (Claude, Dec 2, S-52)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-52: Balance Lab counts each random plan on its own word roll."
6. This is the only prompt in this batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass. The game plays the same (this touches only the Lab).
- Balance Lab, seed 101, Plays like Mr. Scott: every W (wins) and A (Anchor) number is the same as before. Only "random plans win" changes. These rows should read about:
  - W1-L4 Hard: random 38% (was 68%), 80%W / 75%A
  - W1-L3 Hard: random 32% (was 49%), 100%W / 83%A
  - W2-L3 Hard: random 38% (was 28%), 100%W / 64%A
  - W2-L4 Normal: random 53% (was 73%), 100%W / 73%A
- The results header says "each random plan on its own word roll".
```

CLAUDE TESTS AFTER: diff touches only the Phase 1 lines and totalPlannedEvals in bot.ts, the two header strings, BUILD.md and the log; tools/studio-tests/allcells.ts on the synced code matches the seed 101 grid in BALANCE-RESULTS.md (Test 30); then rerun 4 Lab seeds on two levels to confirm the spread stays small.

---

## S-51: World 2 Expert: a fair Wave 1 (Levels 2 to 5)

Status: tested (passed Dec 2, d4e3c23: synced code seed 101 matches every prediction)
Goes with: CHECKLIST "Wave redesign", Expert W2-L2, W2-L3, W2-L4, W2-L5

Why: on Expert in World 2, most Anchor loss came in Wave 1, when Cinder Imps (fastest ground creature) arrived before any plan could have towers ready. Every plan paid it, so health could not separate good plans from careless ones. On W2-L5 a heavy Wave 1 also wiped out the best plan on 1 reading roll in 5. Fix: each level's Expert list is its main waves with only Wave 1 changed, then health goes up. Claude's 8-roll checks: W2-L2 0.53 random 27% / Lab 98W/74A; W2-L3 0.56 29% / 99W/79A; W2-L4 0.39 25% / 100W/83A; W2-L5 0.39 28% / 99W/85A (targets about 26% random, Anchor 78 to 83%).

```
Task S-51: give four World 2 levels an Expert wave list that changes only Wave 1, and raise their Expert health. Do only this task. S-46 (wavesByDifficulty) is already built.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's main waves list, Easy, Normal and Hard numbers, every other level, countScale, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change these Expert balance numbers (keep easy, normal and hard as they are):
   - W2_LEVEL2 (w2-l2): balance.expert 0.50 to 0.53
   - W2_LEVEL3 (w2-l3): balance.expert 0.55 to 0.56
   - W2_LEVEL4 (w2-l4): balance.expert 0.40 to 0.39
   - W2_LEVEL5 (w2-l5): balance.expert 0.35 to 0.39
2. In src/data/level1.ts, right above "export const LEVELS", add these lines exactly. Each Expert list is that level's main waves with a new Wave 1:

// Expert Wave 1 for World 2 (Claude, S-51): main waves with only Wave 1 changed, so early Cinder Imps no longer leak before any plan can build.
W2_LEVEL2.wavesByDifficulty = { ...W2_LEVEL2.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shieldbearer', count: 5, gap: 3.1 },
    { type: 'bat', count: 6, gap: 0.95, delay: 5 },
  ] },
  ...W2_LEVEL2.waves.slice(1),
] };
W2_LEVEL3.wavesByDifficulty = { ...W2_LEVEL3.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shrieker', count: 6, gap: 2.3 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL3.waves.slice(1),
] };
W2_LEVEL4.wavesByDifficulty = { ...W2_LEVEL4.wavesByDifficulty, expert: [
  { hp: 1.05, groups: [
    { type: 'shieldbearer', count: 5, gap: 2.6 },
    { type: 'weaver', count: 2, gap: 4.2, delay: 3.0 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL4.waves.slice(1),
] };
W2_LEVEL5.wavesByDifficulty = { ...W2_LEVEL5.wavesByDifficulty, expert: [
  { hp: 1.08, groups: [
    { type: 'shieldbearer', count: 4, gap: 2.5 },
    { type: 'weaver', count: 1, gap: 3.8, delay: 3.0 },
    { type: 'shrieker', count: 5, gap: 1.95, delay: 5.5 },
    { type: 'cinderimp', count: 4, gap: 0.65, delay: 10 },
  ] },
  ...W2_LEVEL5.waves.slice(1),
] };

3. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line add " W2-L2 Expert 0.53, W2-L3 Expert 0.56, W2-L4 Expert 0.39, W2-L5 Expert 0.39, each with an Expert list that changes only Wave 1 (S-51);". Then add: "World 2 Expert lists (W2-L2 to W2-L5) are the main waves with a lighter Wave 1, so Cinder Imps do not leak before any plan can build. If a main wave changes, Expert follows it except Wave 1. Do not change without Claude. (Claude, Dec 2, S-51)"
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-51: World 2 Expert Wave 1 lists and Expert balance for W2-L2 to W2-L5."
5. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101: Easy, Normal and Hard rows of W2-L2 to W2-L5 are the same as before. Expert, Starts at 100%, shows about:
  - W2-L2: random 32%, 100%W / 85%A
  - W2-L3: random 27%, 100%W / 81%A
  - W2-L4: random 31%, 100%W / 89%A
  - W2-L5: random 31%, 100%W / 81%A
```

CLAUDE TESTS AFTER: diff touches only the four balance.expert numbers, the four assignments above LEVELS, BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-50: Expert health for W1-L5 and W2-L1

Status: tested (passed Dec 2, d4e3c23: Mr. Scott's Lab W1-L5 Expert 90%W / 72%A, random 37%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L5 and W2-L1

Why: both are a little easy on Expert, and an Expert reader reads every word right, so health alone fixes them. Claude's 8-roll checks: W1-L5 0.56 random 25% (target 26), Lab 98W/81A (target 80); W2-L1 0.57 random 25%, Lab 100W/92A.

```
Task S-50: change two Expert balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts:
   - level w1-l5: balance.expert 0.55 to 0.56. Keep easy 0.60, normal 0.70, hard 0.48.
   - level w2-l1: balance.expert 0.55 to 0.57. Keep easy 0.50, normal 0.60, hard 0.50.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L3 Expert 0.72 (S-49);" add " W1-L5 Expert 0.56 and W2-L1 Expert 0.57 (S-50);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-50: W1-L5 Expert 0.56, W2-L1 Expert 0.57."
4. S-51 comes next in this batch: no sync yet.

Done when:
- Lint and build pass.
- (Checked after S-51, in one Lab run) Balance Lab, seed 101, Expert, Starts at 100%: W1-L5 random about 37%, 90%W / 72%A; W2-L1 random about 28%, 100%W / 81%A. Other rows the same as before.
```

CLAUDE TESTS AFTER: two numbers changed plus BUILD.md and the log; seed 101 matches.

---

## S-49: World 1 Level 3 Expert a little harder

Status: tested (passed Dec 2: Lab seed 101 Expert 100%W / 85%A, random 30%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L3

Why: Expert was a little easy (8 rolls at 0.70: random plans win 32% against 27%, Anchor 90% against 83%). An Expert reader reads every word right, so there is no reading-luck swing, and health alone fixes it. No new waves. 8 rolls at 0.72: random plans win 25% (rolls 21 to 31), best plan 100% wins, Lab Anchor 86%.

```
Task S-49: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l3, change balance.expert from 0.70 to 0.72. Keep easy 0.50, normal 0.75, hard 0.65.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L2 Hard 0.63 with its own Hard waves (S-48);" add " W1-L3 Expert 0.72 (S-49);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-49: W1-L3 Expert balance 0.72."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 3: Easy, Normal and Hard rows are the same as before; Expert, Starts at 100%: random plans win about 30%, best plan 100% wins / 85% Anchor.
```

CLAUDE TESTS AFTER: diff is one number plus BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-48: World 1 Level 2 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 Hard 100%W / 100%A, random 51%, as predicted; other rows unchanged; BUILD.md sync rule fixed, 72b5c31)
Goes with: CHECKLIST "Wave redesign", W1-L2 Hard (Bramble Stalker)

Why: same cause as W1-L4. Random plans lost in Waves 2 and 3 on unlucky reading rolls, so "random plans win" swung from 28% to 94% between rolls (seed 101 is an unlucky one, 28%). The new list is lighter in Waves 1 to 3, heavier in Waves 4 to 6, and closes Waves 5 and 6 with a Bramble Stalker rush. Random plans now lose in Wave 5, where the plan decides. 8 rolls at 0.63: random plans win 51% (target 50), best plan 100% wins, Lab Anchor 97%.

Also fixes a step S-46 missed: the sync rule in BUILD.md.

```
Task S-48: give World 1 Level 2 (Bramble Crossing) its own Hard wave list, and update the sync rule in BUILD.md. Do only this task.

Files to change: src/data/level1.ts (level w1-l2 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l2 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l2:
   a. Change balance.hard from 0.60 to 0.63. Keep easy 0.60, normal 0.95, expert 0.90.
   b. Add this field after the waves list, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'wisp', count: 10, gap: 1.25 },
        { type: 'thornback', count: 4, gap: 3.1, delay: 6 },
      ] },
      { hp: 1.12, groups: [
        { type: 'bramble', count: 3, gap: 3.1 },
        { type: 'wisp', count: 12, gap: 0.85, delay: 5 },
        { type: 'thornback', count: 4, gap: 2.9, delay: 11 },
      ] },
      { hp: 1.32, groups: [
        { type: 'wisp', count: 16, gap: 0.72 },
        { type: 'bramble', count: 5, gap: 2.5, delay: 4.5 },
        { type: 'thornback', count: 6, gap: 2.5, delay: 10.5 },
      ] },
      { hp: 1.7, groups: [
        { type: 'bramble', count: 10, gap: 2.15 },
        { type: 'thornback', count: 10, gap: 2.2, delay: 4 },
        { type: 'wisp', count: 18, gap: 0.7, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'bramble', count: 12, gap: 1.85 },
        { type: 'wisp', count: 22, gap: 0.62, delay: 4 },
        { type: 'thornback', count: 11, gap: 1.95, delay: 9.5 },
        { type: 'bramble', count: 5, gap: 1.0, delay: 20 },
      ] },
      { hp: 2.3, groups: [
        { type: 'bramble', count: 14, gap: 1.7 },
        { type: 'thornback', count: 13, gap: 1.8, delay: 4 },
        { type: 'wisp', count: 24, gap: 0.55, delay: 9 },
        { type: 'bramble', count: 6, gap: 1.0, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions:
   a. In the Dec 2 balance line, after "W1-L4 Hard 0.66 with its own Hard waves (S-47);" add " W1-L2 Hard 0.63 with its own Hard waves (S-48);".
   b. Add: "W1-L2 Hard has its own wave list: lighter Waves 1 to 3, heavier Waves 4 to 6, and a Bramble Stalker rush closing Waves 5 and 6. Do not change it without Claude. (Claude, Dec 2, S-48)"
   c. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   d. In section 1, change step 5 to: "After every build: if the prompt says Sync now, or it is the last prompt of the batch, remind Mr. Scott to sync."
   e. In section 6, change the Push Reminder Rule to the same wording as step 5.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-48: W1-L2 Hard wave list, balance 0.63; sync rule updated."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- BUILD.md has the new sync rule in all three places.
- Balance Lab, seed 101, World 1 Level 2:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 100%A any 97%, Normal 100%W / 100%A any 62%, Expert 100%W / 100%A any 27%).
  - Hard, Starts at 80%: random plans win about 51%, best plan 100% wins / 100% Anchor.
```

CLAUDE TESTS AFTER: diff touches only w1-l2 (balance.hard, wavesByDifficulty.hard matches), BUILD.md (three sync spots plus two balance lines) and the log; diag2 on the synced repo reproduces seed 101 and the 8-roll average.

---

## S-47: World 1 Level 4 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 68% / 80%W / 75%A as predicted; synced code 8 rolls 49% / 91%W / 78%A)
Goes with: CHECKLIST "Wave redesign", first cell (W1-L4 Hard, Rift Splitter)

Why: on Hard, reading luck before Wave 1 decided the level. About 1 roll in 6 gets a Mega Forge (8 clean reads in a row, +115) before Wave 1; without one, most plans fell in Wave 2 no matter how they were built. The new list opens light, ramps smoothly, and ends the Final Wave with a tight Rift Splitter rush that a planned defense handles and a careless one does not. Claude tested it on the Lab robot over 8 rolls (BALANCE-RESULTS.md, Dec 2 wave redesign).

```
Task S-47: give World 1 Level 4 (Sunless Ruins) its own Hard wave list. Do only this task. S-46 must already be built.

Files to change: src/data/level1.ts (level w1-l4 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l4 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l4:
   a. Change balance.hard from 0.60 to 0.66. Keep easy 0.55, normal 0.75, expert 0.65.
   b. Delete the line countScale: { hard: 0.77 }. (Hard counts are now written into the list below.)
   c. Add this field, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'splitter', count: 2, gap: 3.4 },
        { type: 'bat', count: 5, gap: 1.1, delay: 5.5 },
      ] },
      { hp: 1.05, groups: [
        { type: 'splitter', count: 3, gap: 2.9 },
        { type: 'bramble', count: 2, gap: 2.7, delay: 5 },
        { type: 'bat', count: 5, gap: 0.95, delay: 9.5 },
      ] },
      { hp: 1.3, groups: [
        { type: 'splitter', count: 5, gap: 2.5 },
        { type: 'bat', count: 10, gap: 0.8, delay: 4.5 },
        { type: 'bramble', count: 5, gap: 2.3, delay: 10 },
      ] },
      { hp: 1.5, groups: [
        { type: 'splitter', count: 6, gap: 2.2 },
        { type: 'bramble', count: 6, gap: 2.05, delay: 4.5 },
        { type: 'bat', count: 11, gap: 0.72, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'splitter', count: 10, gap: 1.6 },
        { type: 'bat', count: 16, gap: 0.65, delay: 4 },
        { type: 'bramble', count: 9, gap: 1.85, delay: 9.5 },
      ] },
      { hp: 2.3, groups: [
        { type: 'splitter', count: 10, gap: 1.8 },
        { type: 'bramble', count: 11, gap: 1.75, delay: 3.5 },
        { type: 'bat', count: 19, gap: 0.6, delay: 9 },
        { type: 'splitter', count: 6, gap: 1.2, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line, change "W1-L4 Hard 0.60 with countScale 0.77" to "W1-L4 Hard 0.66 with its own Hard waves (S-47)". Then add: "W1-L4 Hard has its own wave list: a light opening so a student without an early Mega Forge can hold, and a Rift Splitter rush at the end of the Final Wave that a planned defense handles. Do not change it without Claude. (Claude, Dec 2, S-47)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-47: W1-L4 Hard wave list, balance 0.66, countScale removed."
4. This is the last prompt of the batch: remind Mr. Scott to sync to GitHub now (one sync covers S-46 and S-47).

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 4:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 91%A any 98%, Normal 100%W / 87%A any 61%, Expert 100%W / 89%A any 32%).
  - Hard, Starts at 80%: random plans win about 68%, best plan about 80% wins / 75% Anchor. Seed 101 is a lucky reading roll for this level, so these look easier than the true average; Claude judges the level from 8 rolls (random plans win 50%, Anchor about 78 to 82%).
```

CLAUDE TESTS AFTER: diff touches only w1-l4 (balance.hard, countScale gone, wavesByDifficulty.hard matches the list), BUILD.md and the log. wavevar/diag2 on the synced Studio repo reproduces seed 101 (68 / 80 / 75) and the 8-roll average.

---

## S-46: A level can have its own wave list for one difficulty

Status: tested (passed Dec 2, e9a3378; the BUILD.md sync rule step was missed, carried into S-48)
Goes with: CHECKLIST "Wave redesign" (needed by every cell in it)

Why: waves are shared by all four difficulties. Changing W1-L4's waves for Hard would also make its Expert far too easy (Lab robot: random plans win 49% against a 27% target). Same idea as countScale (S-40): a level can carry one extra setting for one difficulty.

```
Task S-46: let a level have its own wave list for one difficulty. Do only this task. No level gets a new list yet, so the game must play exactly as before.

Files to change: src/data/level1.ts (the LevelConfig type and one new helper only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/bot.ts, src/components/RuneForgePanel.tsx, src/App.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers and waves, src/data/intel.ts, creatures, defenders, costs, countScale, words, speech, audio, the tutorial, save data.

1. In the LevelConfig type in src/data/level1.ts, add an optional field next to countScale:
   // Optional wave list for one difficulty. Uses only creature types already in waves. Missing = use waves.
   wavesByDifficulty?: Partial<Record<DifficultyId, WaveDef[]>>;
2. In src/data/level1.ts, add and export:
   export function getLevelWaves(level: LevelConfig, difficulty: DifficultyId): WaveDef[] {
     return level.wavesByDifficulty?.[difficulty] ?? level.waves;
   }
3. Everywhere a battle, the Lab sim or the Lab bot reads level.waves, use getLevelWaves(level, difficulty) instead:
   - CanvasBattleEngine.ts: the wave start code (regular waves, Final Wave and Bonus Surge) and totalWaves in the battle snapshot.
   - sim.ts: startNextWave (regular and Bonus Surge) and chooseDefaultSmartSpec.
   - bot.ts: analyzeWaveThreats (add a difficulty parameter and pass it from every caller), computeWaveShardsEstimate, each planHorizon line, the random buyWave line, and maxPlanWave in runBalanceBot.
   - RuneForgePanel.tsx: estimateAverageWaveSeconds.
   - App.tsx: totalWaves in the starting battle snapshot.
4. Keep src/data/intel.ts reading level.waves. A difficulty's list may use only creature types that are already in level.waves, so the Intel cards stay correct.
5. countScale still applies on top of a difficulty's list (leave that code as it is).
6. In BUILD.md, Mr. Scott's decisions:
   a. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   b. In section 1, change step 5 to: "After every build: if the prompt says Sync now, remind Mr. Scott to sync. Otherwise remind him to sync after the last prompt of the batch."
   c. In section 6, change the Push Reminder Rule the same way.
   d. Add: "A level may give one difficulty its own wave list (wavesByDifficulty). It uses only creatures already in the level's main waves, so Intel cards stay right. Claude designs these lists from the Balance Lab. (Claude, Dec 2, S-46)"
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-46: wavesByDifficulty and getLevelWaves; no level uses it yet."

Done when:
- Lint and build pass.
- No level has wavesByDifficulty yet, and battles look and play as before (wave count on the top bar is the same).
- BUILD.md has the new sync rule.
- No sync needed yet. Go straight on to S-47.
```

CLAUDE TESTS AFTER: BUILD.md sync rule changed in all three places; every battle, sim and bot read of level.waves goes through getLevelWaves (grep); intel.ts unchanged; Lab numbers unchanged on a W1-L4 run.

---

## S-43: World 2 Level 4 Normal a little harder

Status: tested (passed, Dec 2)
Goes with: Test 29 problem 1

```
Task S-43: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, countScale, waves, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w2-l4, change balance.normal from 0.49 to 0.51. Keep easy 0.35, hard 0.30, expert 0.40 and countScale normal 0.77.
2. In BUILD.md, in Mr. Scott's decisions section, where the Dec 2 balance numbers list W2-L4 Normal 0.49, change it to 0.51. If that line is not there, add: "W2-L4 Normal balance is 0.51 with countScale 0.77. (Claude, Dec 2)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-43: W2-L4 Normal balance 0.51."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, W2-L4 Normal shows about: random plans win 73%, best plan 100% wins / 73% Anchor.
```

CLAUDE TESTS AFTER: diff touches only those files; one balance number changed; that Lab cell matches.

---

## S-40: Fewer, tougher creatures setting (countScale), code only

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard needs a wave change; six cells still off), Test 27

Why: health alone cannot fix W1-L4 Hard, W2-L4 Normal, W2-L5 Normal or W3-L2 Normal. Raising health makes good plans lose before random plans stop winning. Claude's Lab tests (Dec 2) found that fewer creatures with more health each (about the same total health) works: a careless build lets them through, a planned build still wins. This prompt adds the setting only. Nothing changes in the game until S-41 uses it.

```
Task S-40: add a per-level, per-difficulty creature count setting. Code only; no level uses it yet. Do only this task.

Files to change: src/data/level1.ts (LevelConfig type only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers, waves, balance values, DIFFICULTIES, Builder Mode dials, the Lab screen, words, speech, audio, the tutorial, save data.

1. In the LevelConfig interface in src/data/level1.ts, right under the balance field, add:
   // Per-level creature count scale for one difficulty. 1.0 = no change. Bosses are never scaled.
   countScale?: Partial<Record<DifficultyId, number>>;
2. In CanvasBattleEngine.ts, where each wave group's spawn count is worked out (the line with baseCount * diffCfg.countMult * dial.countPct), multiply by the level's count scale for the current difficulty:
   const levelCount = this.level.countScale?.[this.difficulty] ?? 1;
   count = Math.max(1, Math.round((baseCount * diffCfg.countMult * levelCount * dial.countPct) / 100));
   Bosses keep baseCount, as now. Splitter children (Rift Wisps from a Splitter) are not scaled.
3. Make the same change in src/balance/sim.ts at the matching line (baseCount * diffCfg.countMult * this.dial.countPct), so the Balance Lab plays exactly like the game. Keep the "Keep in sync with CanvasBattleEngine.ts" rule.
4. Add to "Mr. Scott's decisions" in BUILD.md: "When health alone cannot balance a level on one difficulty, Claude may set countScale (fewer, tougher creatures) for that difficulty. The game and the Balance Lab both read it. (Dec 2, S-40)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-40: countScale setting added (no level uses it yet)."

Done when:
- No level has countScale, so every level plays exactly as before. Spot check: W1-L4 Hard Wave 1 still sends 4 Rift Splitters and 10 Rift Bats.
- Lint and build pass.
```

CLAUDE TESTS AFTER: diff touches only the files above; both count lines match; Lab rerun at seed 101 matches the Dec 2 baseline on W1-L4 Hard (any 96%, best plan 100%W / 86%A).

---

## S-41: Balance numbers for the six cells still off (W1-L4 Hard included)

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard wave change; "Opus picks numbers for the six cells still off"), Test 27

Why: Claude reran the Lab robot on eight rolls per cell (Dec 2). These six cells were more than 10 points from their "any plan wins" target. W1-L4 Hard was the biggest miss (71% of random plans won, target 49%).

```
Task S-41: change balance numbers on six level and difficulty cells. Data only. Do only this task. S-40 must already be built.

Files to change: src/data/level1.ts (only the balance and countScale lines of the levels below), BUILD.md, docs/SESSION-LOG.md.
Leave alone: all waves, all other levels and difficulties, startCrystals, DIFFICULTIES, prices, code, words, speech, audio, the tutorial.

Set exactly these values (other difficulties in each balance line stay as they are):
1. w1-l4 (Sunless Ruins): balance hard 0.50 -> 0.63. Add countScale: { hard: 0.77 }
2. w1-l5 (Thornking's Heart): balance hard 0.50 -> 0.48
3. w2-l4 (Crucible Bastion): balance normal 0.37 -> 0.49. Add countScale: { normal: 0.77 }
4. w2-l5 (The Furnace Core): balance normal 0.45 -> 0.56. Add countScale: { normal: 0.77 }
5. w3-l1 (Dawnbreak Terrace): balance normal 0.48 -> 0.44
6. w3-l2 (Stonewatch Pass): balance normal 0.35 -> 0.45. Add countScale: { normal: 0.77 }

Add to "Mr. Scott's decisions" in BUILD.md: "Dec 2 balance (Claude, S-41): W1-L4 Hard 0.63 with countScale 0.77; W1-L5 Hard 0.48; W2-L4 Normal 0.49, W2-L5 Normal 0.56 and W3-L2 Normal 0.45, each with countScale 0.77; W3-L1 Normal 0.44. Do not change these without Claude."

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-41: six balance cells set (Claude's Dec 2 Lab check)."

Done when:
- W1-L4 Hard Wave 1 sends 3 Rift Splitters and 8 Rift Bats (was 4 and 10). W1-L4 Normal Wave 1 still sends 4 and 10.
- W2-L4 Normal Wave 1 sends 4 Shieldbearers, 2 Forge Weavers and 8 Cinder Imps. W2-L4 Hard is unchanged.
- The Iron Warden still comes once in W2-L5 Waves 5 and 7 on Normal.
- In Builder Mode, the Balance Lab on these six cells (seed 101) shows about: W1-L4 Hard any 45%, best plan 90%W / 74%A; W1-L5 Hard any 49%, 100%W / 89%A; W2-L4 Normal any 78%, 100%W / 95%A; W2-L5 Normal any 47%, 100%W / 97%A; W3-L1 Normal any 59%, 100%W / 99%A; W3-L2 Normal any 65%, 100%W / 100%A.
```

CLAUDE TESTS AFTER: diff is only these six lines plus docs; spawn counts in the real engine headless; Lab cells match the numbers above. Then Mr. Scott plays W1-L4 Hard the way he did Nov 30.

---

## S-38: Tutorial cannot trap a student who cancels the Archer

Status: tested (Test 27, passed)
Goes with: Test 26 problem 1

```
Task S-38: fix a trap in the Level 1 tutorial. Do only this task.

Problem: at step 8, a right-click or two-finger tap on the battlefield cancels the Archer Tower selection. The Archer button is dimmed, so only Skip tutorial gets out.

Files to change: src/App.tsx (tutorial advancement), docs/SESSION-LOG.md.
Leave alone: right-click cancel outside the tutorial, all other tutorial steps and text, voice clips, balance, words, speech.

1. While the tutorial is on step 8 (advance "defenderPlaced"), if no defender has been placed and the build selection is no longer "archer", go back to step 7 so the Archer Tower button is spotlighted again.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-38: tutorial returns to step 7 if the Archer selection is cancelled."

Done when:
- At step 8, two-finger tap the battlefield: step 7 comes back, tapping Archer Tower returns to step 8, and placing it moves to step 9.
- Placing the tower normally still goes straight to step 9.
```

---

## S-39: Recorded voice for every word on the intel cards

Status: tested (Test 27, passed; Claude added the 145 new words to docs/word-ipa.json so check:audio shows 0)
Goes with: Test 26 problem 2

```
Task S-39: give every word on the intel cards a recorded Leda clip. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text, existing clips and their timing, the UI sprite.

1. List every different English word in the does and beats text in src/data/intel.ts and in the creature names. Lowercase, punctuation removed, apostrophes kept (can't).
2. For each word with no entry under "en" in the words manifest, record it in Leda, one clear word, and add it under that exact lowercase key. About 130 words are missing. Do not replace any existing entry.
3. Batch the TTS requests. Keep 64 kbps mono. Keep this sync under 15 MB.
4. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-39: intel card words recorded in Leda."

Done when:
- Open Intel in Level 1 and tap "small", "comes" and "tower": Leda says each one, no robot voice.
- Forge words sound the same as before.
```

---

## S-37: Intel cards read aloud in Leda's recorded voice

Status: tested, passed (Test 26)
Goes with: CHECKLIST Step 7 (Mr. Scott found the robot voice on Read all, Dec 2)

Why: Read all on an intel card calls speakUI("intel-<creature id>"). No clip with that id exists in the UI manifest, so the game falls back to the browser's robot voice. Claude confirmed this in src/components/RiftIntelModal.tsx (handleReadAll) and src/lib/audio.ts (speakUI) at feddb6c. Adding the clips under those exact ids fixes it with no code change.

```
Task S-37: record the 13 intel card lines in the Leda voice. Do only this task.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text in src/data/intel.ts, the Intel button, the S-35 setting, word clips, cutscenes.

1. Generate these clips with Leda, the same calm, clear voice as the walkthrough and hero power lines. Say exactly the text after the colon, nothing added. The id is the text before the colon.
   intel-wisp: Rift Wisp. It is small and fast. It comes in big packs. Any tower can stop it.
   intel-thornback: Thornback. It is slow but tough. Thorns stop some arrows. Spike Pits and Golems hit it hard.
   intel-bramble: Bramble Stalker. It runs fast and hits hard. Frost does not slow it much. Use Ember Cannons and Archer Towers.
   intel-bat: Rift Bat. It flies over the trail. Spike Pits and Golems can't reach it. Archer Towers shoot it down.
   intel-splitter: Rift Splitter. When it falls, it makes two Wisps. Shock does not hurt it much. Ember Cannons burn it and the Wisps.
   intel-brute: Ironbark Brute. It is big and slow. Bark armor blocks some harm. Hit it hard and often. A Meteor cuts through the bark.
   intel-thornking: The Thornking. The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit. Build a long line of towers. Save a Meteor for the king.
   intel-cinderimp: Cinder Imp. Cinder Imps dash down the trail in fast swarms. Frost only slows them a little. Archer Towers and Tesla Spires catch them quickly.
   intel-shieldbearer: Shieldbearer. Its huge shield blocks half of most tower damage. Arrows barely hurt it. The Rail Turret punches straight through the shield.
   intel-shrieker: Rift Shrieker. Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them. Rail Turrets pierce their armor, and Archers help.
   intel-weaver: Forge Weaver. The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it. Take out the Weaver first with Rail Turrets.
   intel-ironwarden: The Iron Warden. The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it. Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
   intel-galewraith: Gale Wraith. The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it. Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
2. Before recording, check each line against src/data/intel.ts and the creature names in src/data/level1.ts. If any card text or name differs, record what the game shows and note the difference in the session log.
3. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
4. Run npm run check:audio (must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-37: intel card Read all lines recorded in Leda."
```

Done when (Mr. Scott checks, then syncs):
1. Turn on Teacher Mode, then "Read intel cards aloud". Open Intel in a World 3 level and press Read all on two creatures: Leda reads them, no robot voice.
2. In a World 1 level, Read all on the Rift Wisp and the Thornking: Leda reads them.
3. Tap a single word on a card: it still speaks. Tell Claude if a tapped word sounds robotic.
4. Hero power and walkthrough voices sound the same as before.

CLAUDE TESTS AFTER:
- Only the UI sprite, UI manifest and session log changed; 13 new ids present; check:audio 0 problems; existing clip offsets unchanged.

---

## S-36: Level 1 becomes a spotlight tutorial with voice; Basic Training goes away

Status: tested (Test 26); one trap, fixed by S-38
Goes with: Mr. Scott's request, Dec 1, after his first student playtest ("do away with the basic training and just turn level one into great tutorials ... the screen is greyed out and the area you need to look at is spotlighted ... voice to walk them through paired with the text"); replaces the Nov 27 rule that the walkthrough runs inside Basic Training

Why: the first student playtest went well, and Basic Training is an extra step before the fun starts. Level 1 (Thornwood Edge) now teaches everything, one spotlight at a time, like Mr. Scott's Hold the Keep tutorial: the whole screen dims, one spot stays bright, and a voice reads the same words shown on the card. Students who are ahead get moved up by the teacher instead of by a placement test.

Placement (Claude's call, confirmed by Mr. Scott Dec 1): every student starts at World 1 Level 1, since the easier levels build confidence and teach how the game works. A new Teacher Mode setting opens levels up to a chosen level for a student who is ahead. The placement code stays in the files, unused, so it can come back.

```
Task S-36: turn World 1 Level 1 into a spotlight tutorial with voice, and take Runner Basic Training out of the student path. Do only this task.

Files to add or change:
- NEW src/components/SpotlightTutorial.tsx (the dim layer, the bright cutout, the card)
- NEW src/data/tutorial.ts (the 15 steps below, English and Spanish)
- src/App.tsx (start, advance, skip, replay; remove the old WALKTHROUGH_STEPS card)
- src/components/BattleHUD.tsx (a data-tut="..." attribute on each target listed below; remove the old walkthrough card and its pulse rings)
- src/game/CanvasBattleEngine.ts (a small exported helper that returns screen boxes for battlefield targets, and a tutorial freeze)
- src/components/TitleScreen.tsx, src/lib/metrics.ts, src/components/SettingsModal.tsx (Basic Training removal, teacher starting level, Replay tutorial)
- src/data/level1.ts (w1-l1 hasWalkthrough true) and src/data/placement.ts (hasWalkthrough false; otherwise leave the file alone)
- public/assets/audio/tts-cache/ (15 new Leda clips)
- docs/SESSION-LOG.md and BUILD.md (decisions below)

Leave alone: word lists, runes, speech checking, voice fits, balance, waves, prices, creature stats, the Loadout and Intel panels, the Balance Lab, the intro video file, the miss instruction card.

1. TAKE BASIC TRAINING OUT
- Title screen: remove the Runner Basic Training strip and the Start Basic Training and Retake Basic Training buttons. The main start button starts the selected level. Change the locked-level line "Pass earlier skills in Runner Basic Training or seal the prior level to open ..." to "Win the level before this one to open ...".
- Level select and the world map never show the placement level.
- getUnlockedLevelIds: start from w1-l1 only (drop 'placement'). Keep reading progress.placement.unlockedLevelIds so no student loses levels they already opened.
- The intro video (rift-intro.mp4) now plays the first time a student starts World 1 Level 1 on this device, then the battle opens with the tutorial. Keep any existing Watch Intro or replay button working.
- Do not delete src/data/placement.ts, the placement report code or the placement types. They stay unused.
- Teacher note: leave out the placement report lines when there is no placement data.

2. TEACHER STARTING LEVEL
- In Teacher Mode settings, add "Starting level" with a dropdown of every campaign level in order. Default: World 1, Level 1.
- Choosing a level opens every level up to and including it on this device. It never locks a level that is already open.
- Students never see this setting.

3. THE SPOTLIGHT (SpotlightTutorial)
- A layer over the whole game. Everything is dimmed (black at about 72%) except one rounded cutout around the current target, padded about 12 px, with a soft amber glow ring that pulses slowly.
- Only the cutout and the tutorial card take clicks and taps. Taps anywhere else do nothing.
- The cutout follows its target when the window resizes or the target moves. Read the box every animation frame while a step is open.
- HUD targets: find them by data-tut attribute (getBoundingClientRect). Battlefield targets (spawn, anchor, a stretch of trail, open ground beside the trail, a placed defender): get a screen box from a new exported helper in CanvasBattleEngine, for example getTutorialTargetRect(name).
- If a target is missing (for example no Intel button), skip that step.
- The card sits beside the cutout on the side with the most room and never covers the cutout. It shows "Step X of 15", the step text in large high-contrast Lexend (or OpenDyslexic when chosen), the Spanish text under it in smaller cyan when Spanish captions are on, a speaker button to replay the voice, and a Next button only on steps that use Next.
- A small "Skip tutorial" button sits in the top right corner during every step. It opens an in-game Yes/No box (never a browser confirm). Yes removes the tutorial and the battle runs normally.
- Must fit at 1366 x 768 and at 1093 x 614 (Chromebook at 125% zoom) with nothing cut off.

4. THE VOICE
- Each step's text is spoken in Leda when the step opens, through audioManager.speakNarration with ids tut.01 to tut.15. The words spoken are exactly the words on the card.
- Pre-record the 15 clips into public/assets/audio/tts-cache/ (64 kbps mono mp3, the same way as other cached clips) so the tutorial never spends live TTS quota.
- A new step stops the old step's voice. The voice never plays over a word reading or a sound button: word audio wins, and the step voice waits until it ends.
- The speaker button replays the step voice. The volume slider controls it like other narration.
- When Spanish captions are on, a small tap-to-hear button plays the Spanish line (live TTS is fine for Spanish, as the old walkthrough did).

5. THE BATTLE DURING THE TUTORIAL
- No creatures move and the wave timer does not run until step 15 sends Wave 1. The Forge, building, upgrading and selling all work.
- Crystals earned in the tutorial count. Words read in the tutorial count toward the Rift Locks (decided Nov 27). A missed word shows the normal miss instruction card; the tutorial waits under it.
- The tutorial runs by itself the first time a student plays World 1 Level 1 on this device. Save tutorialDone when it finishes or is skipped. Restarting the level does not replay it.
- Settings gets a "Replay tutorial" button (students can see it). It restarts World 1 Level 1 with the tutorial.

6. THE 15 STEPS (src/data/tutorial.ts). Use this text exactly.

| # | Spotlight (data-tut or battlefield target) | English text (card and voice) | Spanish caption | Moves on when |
|---|---|---|---|---|
| 1 | spawn (battlefield) | Welcome, Runner. Creatures come out of the rift right here. | Bienvenido, Runner. Las criaturas salen de la grieta justo aquí. | Next |
| 2 | anchor (battlefield) | They follow the trail to your Rift Anchor. Do not let them reach it. | Siguen el camino hasta tu Ancla de la Grieta. No dejes que lleguen. | Next |
| 3 | anchor-health (top bar) | This shows your Anchor's health. If it hits zero, you lose the level. | Esto muestra la salud de tu Ancla. Si llega a cero, pierdes el nivel. | Next |
| 4 | crystals (top bar) | These are your crystals. You spend them to build defenders. | Estos son tus cristales. Los usas para construir defensores. | Next |
| 5 | forge (Rune Forge panel) | This is the Rune Forge. Read words here to earn crystals. | Esta es la Forja de Runas. Lee palabras aquí para ganar cristales. | Next |
| 6 | forge-controls (Say It and sound buttons) | Press Say It and read the word out loud. Or tap each sound, then press Forge. | Presiona Say It y lee la palabra en voz alta. O toca cada sonido y luego presiona Forge. | One word forged right |
| 7 | def-archer (bottom bar) | Nice reading! Now tap the Archer Tower. | ¡Buena lectura! Ahora toca la Torre de Arqueros. | Archer selected |
| 8 | open-ground (battlefield, beside the first bend) | Tap open ground beside the trail. Green means you can build there. | Toca el terreno libre junto al camino. Verde significa que puedes construir ahí. | One defender placed |
| 9 | def-spike (bottom bar, then the trail) | Spike Pits go on the trail. Tap Spike Pit, then tap the trail. | Las trampas de púas van en el camino. Toca Spike Pit y luego toca el camino. | Spike Pit placed, or Next if crystals are short |
| 10 | placed-archer (battlefield) | Tap your Archer Tower. You can make it stronger, or sell it to build somewhere else. | Toca tu Torre de Arqueros. Puedes hacerla más fuerte o venderla para construir en otro lugar. | Its popup opens, then Next |
| 11 | defender-bar (bottom bar) | More defenders are here. Each one is good against different creatures. | Aquí hay más defensores. Cada uno es bueno contra criaturas diferentes. | Next |
| 12 | intel-button (bottom bar; skip if missing) | Tap Intel to see the creatures in this level and what beats them. | Toca Intel para ver las criaturas de este nivel y qué las vence. | Next |
| 13 | locks (left side) | Read words right to fill the Rift Locks. Full locks open the final wave. | Lee bien las palabras para llenar los Candados de la Grieta. Los candados llenos abren la ola final. | Next |
| 14 | hero-powers (top bar, with the volume slider in the same cutout if they sit together; otherwise powers only) | When these glow, tap them for a big boost. Turn the sound up or down here. | Cuando brillen, tócalos para un gran impulso. Sube o baja el sonido aquí. | Next |
| 15 | wave-button (top bar) | Ready? Tap here to send the first wave. Keep reading during the battle to earn more crystals. | ¿Listo? Toca aquí para enviar la primera ola. Sigue leyendo durante la batalla para ganar más cristales. | Wave 1 sent; the tutorial ends |

If the volume slider is not near the hero powers, drop "Turn the sound up or down here." from step 14 (card and voice) and its Spanish sentence.

7. REMOVE THE OLD WALKTHROUGH
- Remove WALKTHROUGH_STEPS, the small purple walkthrough card in BattleHUD, its Show/Hide Walkthrough button and the tutorial pulse rings. Leave SPANISH_WALKTHROUGH_STEPS in ellSpanish.ts if anything else uses it; otherwise remove it too.

8. HOUSEKEEPING
- Run npm run lint and npm run build and fix anything they report.
- docs/SESSION-LOG.md entry: "S-36: Level 1 spotlight tutorial with Leda voice; Basic Training removed from the student path; Teacher Mode starting level."
- In BUILD.md "Mr. Scott's decisions", replace the Nov 27 line "the guided walkthrough tutorial now runs inside Runner Basic Training ..." with: "World 1 Level 1 is the tutorial: dimmed screen, one spotlighted spot, Leda voice reading the same words as the card. Runner Basic Training is out of the student path; its code stays unused. Every student starts at World 1 Level 1; the teacher can open levels up to a chosen level in Teacher Mode. (Dec 1)" Also update the Nov 27 intro video note: the intro now plays the first time World 1 Level 1 starts.

Done when:
- A fresh device (cleared site data) shows no Basic Training anywhere. Start goes to the intro video, then World 1 Level 1 with step 1 spotlighted and spoken.
- All 15 steps run in order, each with the right spot bright and everything else dim, and taps outside the bright spot do nothing.
- Each step's voice matches its card word for word, never talks over a word reading, and stops when the next step opens.
- No creature moves before step 15. Wave 1 starts when the wave button is tapped in step 15.
- Skip tutorial asks Yes/No, then the battle plays normally. Restarting the level does not replay it. Replay tutorial in Settings does.
- Teacher Mode Starting level opens levels up to the one picked and never locks an open level.
- Everything fits at 1093 x 614. Spanish captions show under each step when turned on.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Fresh profile in headless Chrome at 1366 x 768 and 1093 x 614: screenshot every step; check the cutout sits on the right target and the card never covers it.
- Click outside the cutout on each step and confirm nothing happens; confirm creature positions do not change before step 15.
- Check the 15 tts-cache clips exist, are Leda, and match the step text (listen to a sample).
- Saved progress with an old placement: those levels stay open. Teacher starting level opens the right set.
- Console clean. Balance Lab still runs.

---

## S-35: Teacher setting "Read intel cards aloud"

Status: built (feddb6c). Setting works, but Read all used the robot voice; fixed by S-37
Goes with: ARSENAL.md section 2 item 4 (approved Nov 22); hard rule "Every word can be heard" (intel cards are the approved exception, and this setting keeps the read-aloud accommodation)

Why: students whose IEP lists read-aloud, or whose EB plan calls for it, must still get full audio on intel cards in every world.

```
Task S-35: add the teacher setting "Read intel cards aloud". Do only this task.

Files to change: the settings type and default settings (where spokenRunes or other teacher-only settings live), src/components/SettingsModal.tsx (teacher mode section only), src/components/RiftIntelModal.tsx (audio rule only), docs/SESSION-LOG.md, BUILD.md decisions.
Leave alone: card text, the Intel button, pause behavior, speech checking, words, balance, save data format other than adding this one setting.

1. Add a boolean setting readIntelAloud, default false, saved with the other settings. Old saves without it load as false.
2. In Settings, teacher mode only (behind the teacher lock), add a toggle:
   Label: "Read intel cards aloud"
   Help line: "For students with read-aloud on their IEP or EB plan. Intel cards keep Read all and tap-a-word in every world."
   Spanish help line (when Spanish captions are on): "Para estudiantes con lectura en voz alta en su IEP o plan EB. Las tarjetas de Intel mantienen Leer todo y tocar una palabra en todos los mundos."
3. In RiftIntelModal: when readIntelAloud is true, every world gets Read all plus tap-a-word. When false, keep the S-34 rule (Worlds 1 and 2 both, Worlds 3 and 4 tap only, World 5 and up none).
4. Students cannot see or change this toggle outside teacher mode.
5. Add to "Mr. Scott's decisions" in BUILD.md: "Teacher setting Read intel cards aloud, off by default, gives full card audio in every world (accommodation)."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- The toggle shows only in teacher mode and is off on a fresh save and an old save.
- With it on, a W3 card shows Read all. With it off, a W3 card shows no Read all but words still tap to speak.
- Everything from S-34 still works. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Toggle hidden for students, present in teacher mode, default off, saved across reload; W3 card Read all appears only when on.

---

## S-34: Rift Intel button beside Loadout, with a card for each creature

Status: tested by Mr. Scott (Dec 2: good)
Goes with: Mr. Scott's request, Dec 1 ("a thing like the loadout screen right beside it ... a card for each type"); CHECKLIST "Creature intel cards that fade audio by world"; ARSENAL.md section 2 (reading levels and audio fade, approved Nov 22)

Why: students win by matching towers to creatures, but nothing in the game tells them what each creature does. The card text is the reading: short in World 1, longer by World 3, per the ARSENAL.md grade ramp. Claude checked every fact on the cards against the Studio code at 2a13cec (CREATURES in src/data/level1.ts and the creature abilities in CanvasBattleEngine.ts).

```
Task S-34: add a Rift Intel button and creature cards. Do only this task.

Files to add or change:
- NEW src/data/intel.ts (card text below)
- NEW src/components/RiftIntelModal.tsx
- src/App.tsx (the button beside Loadout, open and close state, pause while open)
- A small exported helper so the card picture uses the same drawing code as the battlefield (for example drawCreaturePortrait(ctx, type, size) beside drawCreatureSprite in src/game/CanvasBattleEngine.ts). No new image files.
- docs/SESSION-LOG.md, and add this rule to "Mr. Scott's decisions" in BUILD.md: "Rift Intel button beside Loadout shows a card for every creature in the level (Dec 1). Card audio follows ARSENAL.md: Read all plus tap a word in Worlds 1 and 2, tap a word only in Worlds 3 and 4, no audio from World 5 on."

Leave alone: CREATURES stats, waves, balance, prices, the Loadout modal itself, speech checking, word lists, the Forge, voice fits, save data, the Balance Lab.

1. THE BUTTON
- In the bottom defender bar, put a button right beside the Loadout button, same size and shape. Label "Intel", icon ScanEye (lucide), rose colors (border-rose-400/75, bg-rose-950/55, text-rose-200).
- It shows in every battle, including levels where the Loadout button is hidden (then it sits where Loadout would be).
- Tooltip: "See the creatures in this level".

2. THE PANEL (RiftIntelModal)
- Same look and size as the Loadout modal, with a rose border. Escape, the X button and tapping outside close it.
- Opening it pauses the battle. Closing it un-pauses only if the battle was running when it opened.
- Header: small label "RIFT INTEL", title "Creatures in This Level", line "Tap a creature to read its card."
- When Spanish captions are on, add under the line: "Toca una criatura para leer su tarjeta."
- Below: a grid of tiles, one per creature type that appears in this level's waves (include bonus and Final Waves, on the current difficulty), in the order they first appear. Each tile: the creature picture (about 72 px) and its name. Bosses get a small gold "BOSS" tag.
- Tapping a tile opens that creature's card inside the same panel, with a "Back" button to the grid.

3. THE CARD
- Big picture (about 140 px), the name in large Lexend (or OpenDyslexic when chosen), then two parts with headings "What it does" and "What beats it", using the text from intel.ts exactly.
- Text is large and high contrast, Lexend or OpenDyslexic, same as Forge words.
- When Spanish captions are on, show the Spanish text from intel.ts under each English part, smaller, in cyan, like other Spanish captions.
- No defender pictures on the card. Defender names appear in the text only.

4. AUDIO (by the world of the current level: w1 = World 1, and so on)
- Worlds 1 and 2: a "Read all" button reads the English card text with sound.speakUI('intel-' + creature id, full text). Every English word is also a button: tap it to hear that word with sound.speakWord(word).
- Worlds 3 and 4: tap a word only. No Read all button.
- World 5 and up: no card audio (the teacher setting in S-35 will turn it back on).
- Tapping a word or Read all stops any card audio already playing. No narrator speaks when the panel opens.

5. THE CARD TEXT (put in src/data/intel.ts keyed by creature id; copy exactly)

wisp (Rift Wisp)
 Does: It is small and fast. It comes in big packs.
 Beats: Any tower can stop it.
 ES does: Es pequeño y rápido. Llega en grupos grandes.
 ES beats: Cualquier torre lo puede detener.

thornback (Thornback)
 Does: It is slow but tough. Thorns stop some arrows.
 Beats: Spike Pits and Golems hit it hard.
 ES does: Es lento pero fuerte. Sus espinas detienen algunas flechas.
 ES beats: Los Spike Pits y los Golems le hacen mucho daño.

bramble (Bramble Stalker)
 Does: It runs fast and hits hard. Frost does not slow it much.
 Beats: Use Ember Cannons and Archer Towers.
 ES does: Corre rápido y golpea fuerte. El hielo casi no lo frena.
 ES beats: Usa Ember Cannons y Archer Towers.

bat (Rift Bat)
 Does: It flies over the trail. Spike Pits and Golems can't reach it.
 Beats: Archer Towers shoot it down.
 ES does: Vuela sobre el camino. Los Spike Pits y los Golems no lo alcanzan.
 ES beats: Las Archer Towers lo derriban.

splitter (Rift Splitter)
 Does: When it falls, it makes two Wisps. Shock does not hurt it much.
 Beats: Ember Cannons burn it and the Wisps.
 ES does: Cuando cae, se convierte en dos Wisps. Los rayos casi no le hacen daño.
 ES beats: Los Ember Cannons lo queman a él y a los Wisps.

brute (Ironbark Brute)
 Does: It is big and slow. Bark armor blocks some harm.
 Beats: Hit it hard and often. A Meteor cuts through the bark.
 ES does: Es grande y lento. Su armadura de corteza bloquea parte del daño.
 ES beats: Golpéalo fuerte y seguido. Un Meteor atraviesa la corteza.

thornking (The Thornking)
 Does: The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit.
 Beats: Build a long line of towers. Save a Meteor for the king.
 ES does: The Thornking gobierna el bosque. Una armadura de corteza lo protege. El hielo lo frena solo un poco.
 ES beats: Construye una larga fila de torres. Guarda un Meteor para el rey.

cinderimp (Cinder Imp)
 Does: Cinder Imps dash down the trail in fast swarms. Frost only slows them a little.
 Beats: Archer Towers and Tesla Spires catch them quickly.
 ES does: Los Cinder Imps corren por el camino en grupos rápidos. El hielo solo los frena un poco.
 ES beats: Las Archer Towers y las Tesla Spires los atrapan rápido.

shieldbearer (Shieldbearer)
 Does: Its huge shield blocks half of most tower damage. Arrows barely hurt it.
 Beats: The Rail Turret punches straight through the shield.
 ES does: Su gran escudo bloquea la mitad del daño de casi todas las torres. Las flechas casi no le hacen daño.
 ES beats: La Rail Turret atraviesa el escudo.

shrieker (Rift Shrieker)
 Does: Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them.
 Beats: Rail Turrets pierce their armor, and Archers help.
 ES does: Los Shriekers vuelan sobre el camino con caparazones blindados. Los Spike Pits y los Golems no los alcanzan.
 ES beats: Las Rail Turrets atraviesan su armadura, y los Archers ayudan.

weaver (Forge Weaver)
 Does: The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it.
 Beats: Take out the Weaver first with Rail Turrets.
 ES does: El Weaver cura a las criaturas a su alrededor. También les da un escudo corto. El fuego casi no lo quema.
 ES beats: Elimina primero al Weaver con Rail Turrets.

ironwarden (The Iron Warden)
 Does: The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it.
 Beats: Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
 ES does: The Iron Warden gobierna la Fundición. Protege a las criaturas cercanas y llama a Cinder Imps. El fuego y el hielo casi no le hacen daño.
 ES beats: Las Rail Turrets atraviesan su armadura. Ten torres rápidas listas para los Imps.

galewraith (Gale Wraith)
 Does: The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it.
 Beats: Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
 ES does: The Gale Wraith viaja con el viento. Cada pocos segundos se lanza hacia adelante con mucha velocidad, pero el frío detiene el impulso. Los rayos y la gravedad casi no le hacen daño.
 ES beats: Enfríalo con un Frost Totem, porque un Wraith frío no puede lanzarse. Luego quémalo con Ember Cannons.

If any creature in CREATURES has no entry here, show its name and picture with the line "Intel coming soon." and log a console warning. Do not write new card text yourself.

6. HOUSEKEEPING
- Run npm run lint and npm run build. Fix anything they flag.
- Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- An "Intel" button sits beside Loadout in every battle, W1-L1 through W3-L2, and shows on levels with no Loadout button.
- W1-L1 shows exactly two tiles: Rift Wisp and Thornback. W2-L5 shows seven, with BOSS on The Iron Warden.
- Each card shows the picture, name and the exact text above. Spanish lines show only when Spanish captions are on.
- Opening the panel during a wave freezes the battle; closing it resumes. Opening it while already paused leaves it paused after closing.
- W1 and W2 cards have Read all and tappable words. W3 cards have tappable words and no Read all.
- Escape, X and tapping outside all close the panel.
- Battle, Forge, speech checking, Loadout and save data work as before. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Headless at 1366 x 768 and 1093 x 614: button present on all 12 levels, tile lists match each level's waves, panel pauses and resumes, no console errors.
- Card text in the build matches this prompt word for word (script compare against intel.ts).
- Reading check of the English card text against the ARSENAL.md grade targets.
- Mr. Scott checks by hand: Read all and tapped words play audio; pictures look like the battlefield creatures.

---

## S-33: The wave button says which wave, in plain words

Status: cancelled (Nov 30). Mr. Scott ran it in AI Studio, did not sync, and undid it: he likes the old button font and look. What he wanted was the level shown on screen so Claude can tell which level a screenshot is from. Do not run.
Goes with: Mr. Scott's request, Nov 30 ("add the wave somewhere on the screen")

Why: between waves the top bar button reads "W2 · 8w Send now". Students will not know that W2 means Wave 2 or that 8w means 8 more words before it starts, and there is no total, so nobody knows how far into the level they are. During a wave it reads "Wave 3" with no total. Claude read this in src/components/BattleHUD.tsx at 8656304.

```
Task S-33: show the wave number and total in plain words on the top bar. Do only this task.

File to change: src/components/BattleHUD.tsx (the wave button and the in-wave wave label only), plus docs/SESSION-LOG.md.
Leave alone: wave timing, wordsUntilWave, Send now behavior, the Finish button, bonus waves logic, speech, words, balance, save data.

1. Use the HUD snapshot's totalWaves for the total. If totalWaves does not count the Final Wave, add 1 so the Final Wave is the last number (a level with 5 waves plus the Final Wave shows "of 6").
2. Between waves (build or between phase), the button text becomes:
   Normal wave: "Wave 2 of 6 · 8 words" then "Send now" as today.
   Last word before the wave: "Build first! Wave 2 of 6 · 1 word".
   Final Wave next: "Final Wave · 8 words".
   Bonus: "Bonus 1 of 3 · 8 words".
   Use "word" when the number is 1, "words" otherwise.
3. During a wave the label becomes "Wave 3 of 6" (Final Wave and Bonus labels stay as they are, with "of" in place of "/").
4. The top bar must still fit on one line at 1093 x 614 (Chromebook at 125% zoom) and 1366 x 768. If it does not fit at 1093 wide, use "Wave 2/6 · 8 words" at that width only.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-33: wave button shows Wave X of Y and words in plain words."
```

Done when (Mr. Scott checks, after syncing):
1. Before Wave 1 the button reads "Wave 1 of ..." with the right total for that level.
2. During a wave the top bar shows "Wave 2 of ..." (or whichever wave is running).
3. On a Chromebook the top bar still fits on one line.

CLAUDE TESTS AFTER:
- Diff touches only BattleHUD.tsx wave text and the log.
- Screenshot the top bar at 1093 x 614 and 1366 x 768.

---

## S-32: Rift Locks start empty every time a level starts

Status: tested (code read, Dec 2; built 2a13cec)
Goes with: CHECKLIST Step 5f (Mr. Scott's request, Nov 30)

Why: Rift Locks are saved per level on the device, and starting a level does not reset them. The lock bonus pays only when a lock goes from open to filled, so a replay earns no bonus. Claude confirmed this by reading the Studio code at 8656304 (not by playing it). Mr. Scott first asked for a reset after a loss, then chose a reset on every start. Only this version should be built.

```
S-32: Rift Locks start empty every time a level starts

PASTE INTO AI STUDIO:
Why: Rift Locks stay saved on the device, so on a replay the student cannot earn the lock bonus again.

This replaces any earlier S-32 rule that reset locks only after a loss. If that rule was already built, remove its win or loss check and any matching line in BUILD.md.

Change only src/App.tsx, plus BUILD.md and docs/SESSION-LOG.md.

1. In src/App.tsx, in the effect that creates the new BattleEngine for a battle, before the engine's starting lock state is worked out: for every campaign level (not placement), call clearPatternLocks(progressRef.current, undefined, lv.id). Do this every time, whether the last attempt was a win, a loss, unfinished, or there was no earlier attempt. Put the result in progressRef.current and pass it to setProgress.
2. Use this up-to-date progress (progressRef.current) in the getPatternLocks call that sets engine.setLocksReady, so the engine and the lock bar both start with open locks.

Rules:
- Reset only the locks for the level being started. Do not change other levels' locks, progress.patterns (overall reading history), totalForged, battles, stars or wins.
- Do not clear anything when a battle ends. The results screen and Teacher Note must still show the locks from that attempt.
- Locks must not reset during a battle that is still running, including between waves, when paused, or during bonus waves.
- Do not change the lock bonus amount, lock requirements, balance numbers or Teacher Mode tools.

Run npm run lint and npm run build and fix anything they report. Add to "Mr. Scott's decisions" in BUILD.md: "Rift Locks start empty every time a level is started or restarted, so the lock bonus can be earned again. (Nov 30)" Add a docs/SESSION-LOG.md entry: "S-32: Rift Locks reset every time a level starts."
```

Done when (Mr. Scott checks, then syncs):
1. Fill a lock and lose. The results screen still shows the lock progress. Press Play Again: the locks are empty.
2. Fill a lock again: the +100 crystal bonus pays.
3. Fill a lock, leave before the battle ends, start that level again: the locks are empty.
4. Replay a level already won: the locks are empty.
5. In one battle, pause and play into the next wave: filled locks stay filled.

The title screen may still show the last locks until the level starts.

CLAUDE TESTS AFTER:
- Only src/App.tsx, BUILD.md and the Studio session log changed; lint and build pass.
- Seed saved filled locks on two levels, start one: only that level's locks clear, and progress.patterns, battles, stars and wins are unchanged.
- Opening Settings or other overlays during a battle does not reset the locks.

---

## S-31: Speak mode catches wrong vowels Azure is sure about

Status: tested (8656304, Nov 30; replay of both fixtures matches Claude's test exactly)
Goes with: Test 23 (Mr. Scott's mic test after S-29, Nov 30), problem 1

Why: After S-29, Mr. Scott's second test showed that vowel mistakes between neighbors still pass: peg read as "pig" (twice), beg as "big" and "bag", rip as "rep", mix as "max" and "mex". In each, Azure's first vowel guess was the wrong vowel at 95 or higher, and the right vowel was weak (under 80) or not near the top. The game let them through because Azure's overall score for the vowel stayed above 60. The same test turned away a correct "net" where Azure could not split short e from short a (a 100, e 95). Claude replayed both of his test files (116 tries) with this change: all 7 vowel misreads now miss, the correct "net" passes, and nothing else changes, in plain, grace and Spanish L1 modes. Reading call (Claude): a short vowel is the heart of a CVC word, so a confident wrong vowel must fail. Vowels after j, ch, sh and y are left alone, because those sounds pull the vowel forward in Azure's ear (a correct "jut" looked like "jet").

```
S-31: Speak mode catches wrong vowels Azure is sure about

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these changes inside scoreAzureWord.

1. Just before the line "const vowelPass =", add:
     const vowelCands = bestList.filter((b) => VOWELS.includes(b.p));
     const targetCand = vowelCands.find((b) => ok.includes(b.p));
     const targetCandScore = targetCand ? targetCand.score || 0 : 0;
     const targetRank = targetCand ? vowelCands.indexOf(targetCand) : 99;
     const prevSound = vi > 0 ? ph[vi - 1].p : '';
     const palatalBefore = ['dʒ', 'tʃ', 'ʃ', 'j', 'ʒ'].includes(prevSound);
     const sureOtherVowel =
       !isRune && !offGuess && topOther && !relaxedShortIOK && !spanishShortIOK && !palatalBefore &&
       (bestList[0]?.score || 0) >= 95 &&
       (targetCandScore < 80 || targetRank >= 2);
     const closeSecond = !isRune && !offGuess && topOther && targetRank === 1 && targetCandScore >= 90;

2. Change the vowelPass statement so it reads:
     const vowelPass =
       !heardDroppedSilentE &&
       !sureOtherVowel &&
       (offGuess
         ? topOK || runeSecondOK || spanishShortIOK
         : spanishShortIOK ||
           (topOK && vs >= 10) ||
           relaxedShortIOK ||
           (vs >= vowelMin && !(topOther && vs < vowelClearMiss && !closeSecond)));
   Keep every other part of that statement exactly as it is now.

3. A sureOtherVowel miss uses the existing vowel_swap diagnostic branch (it already runs when vowelPass is false), so the readout shows the vowel Azure heard. No new diagnostic kind.

The numbers 95, 80 and 90 are fixed. Voice fits, Mic Grace and voice profiles do not change them, but a vowel a student's saved voice profile allows still counts as right (it is in ok).

Leave everything else alone: the S-29 consonant swap rule and glitch redo, S-30 voice fit changes, digraph rules, silent e rule, nasal rules, rune rules, SPEECH_SCORE_CONFIG numbers, Chrome fallback, Mic Grace, Spanish L1 fit, tap mode, crystals and save data.

4. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a short vowel word when Azure's first vowel guess is a different vowel at 95 or higher and the right vowel scores under 80 or is not in its top two, unless the vowel follows j, ch, sh or y. When the right vowel is a close second (90 or higher), it is not called a swap. (Claude, Nov 30, from Mr. Scott's second mic test)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-31: sure wrong vowel check in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on, Level 3):
1. Read "peg" as "pig", "beg" as "bag", "rip" as "rep", "mix" as "max". Each one misses.
2. Read every Level 3 word correctly once. Nothing misses.
3. Read a few Level 2 short u words correctly, including "jut" and "jub". They pass.

CLAUDE TESTS AFTER:
- The diff touches only scoreAzureWord, BUILD.md and the session log.
- Replay both fixtures (mic-fixtures/2026-11-30.json and 2026-12-01.json) with mic_replay.mts in plain, grace and Spanish modes. Expected: the 7 vowel misreads in 2026-12-01 miss, the 00:00:37 "net" passes, nothing else changes.

---

## S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

Status: tested (24a1063, Nov 30; diff checked; a fit saved for "map" no longer accepts "map" text)
Goes with: Test 22, problem 2

Why: When a student saves a word fit in Voice Check after an Azure miss, the game saves the text Azure "heard". With Azure, that text is always the target word itself (Azure scores against the word; it never writes down what was said). From then on every reading of that word passes, right or wrong, because Azure's text always matches. Mr. Scott decided voice fits stay on (Nov 29); this keeps them on and closes the hole. Also, a consonant swap from S-29 should not count toward Voice Check, since Voice Check tunes vowels and a fit saved there would loosen the vowel for no reason.

```
S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/lib/speech.ts, in saveWordVoiceOverride, after "const tokens = normTokens(heardText).filter((t) => t.length >= 2);" drop any token equal to the word itself: filter out t === key. If no tokens and no heardIpa are left, return null as today.
2. In matchesWordVoiceOverride, skip any accepted token equal to the target word (lowercase), so fits saved before this change stop matching everything. The heardIpa match stays.
3. In matchesWordVoiceOverride, add a fourth optional parameter diagnosticKind?: string. If it is 'consonant', return null. In the Azure result handling, pass scored.diagnostic?.kind as that argument where learnedWordMatch is computed.
4. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], also skip the count when res.diagnostic?.kind === 'consonant' (same as rune misses today). The miss still shows normal feedback and retry and counts in stats.
5. Leave everything else alone: Voice Check, Mic Grace, voice profiles, Spanish L1 fit, the S-29 rules, tap mode, crystals, save data.
6. Add to the Mr. Scott's decisions list in BUILD.md: "A word voice fit never accepts the target word's own text, so it can widen the checker for a student's voice but never switch it off. Consonant swap misses do not count toward Voice Check. (Claude, Nov 30)"
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-30: word voice fits cannot accept everything; consonant misses skip Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Miss a short a word three times on the vowel ("map" as "mop"): Voice Check still opens.
2. Miss "let" three times as "led": Voice Check does not open.
3. In Voice Check, save a word fit for "map". Then read "map" as "mad": it still misses.

CLAUDE TESTS AFTER:
- The diff touches only the listed functions.
- Unit check: saveWordVoiceOverride('map', 'map', 'æ') stores no "map" token; matchesWordVoiceOverride('map', ['map']) returns null.

---

## S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

Status: built (e063468; Claude checked Nov 30: only listed files, lint and build pass, replay of 78 tries matches expected in plain, grace and Spanish L1 modes; mic-test.html rebuilt; Mr. Scott's mic check pending)
Goes with: Test 22 (Mr. Scott's mic test, Nov 30), problems 1 and 3

Why: In Mr. Scott's mic test he misread Level 3 words on purpose and nearly all passed. Every one had the right vowel and a wrong consonant (let read as "led", dig as "big", pin as "pim"). Azure heard the wrong sound clearly (for "let" it rated d at 100 and t at 22), but the game checks consonants only with a floor of 8 and an average of 35, so the word passed. Claude replayed all 78 of his tries through the game's own scoring code with this change: it catches 10 of his planted errors, still accepts every good reading in the file, and also fixes three good readings that were turned away. Reading call (Claude): a decoding game must catch a wrong consonant as surely as a wrong vowel, but only when Azure is confident, so accents and soft final sounds still pass.

```
S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these four changes inside scoreAzureWord and the Azure result handling. Copy the code as written.

1. Vowel guess ignores a consonant in first place. In scoreAzureWord, replace these two lines:
     const bestList = Array.isArray(v.best) ? v.best : [];
     const top = bestList[0]?.p || null;
   with:
     const rawBest = Array.isArray(v.best) ? v.best : [];
     const vowelOnlyBest = rawBest.filter((b) => VOWELS.includes(b.p));
     const bestList = rawBest[0] && !VOWELS.includes(rawBest[0].p) && vowelOnlyBest.length ? vowelOnlyBest : rawBest;
     const top = bestList[0]?.p || null;
   (Why: a "y" glide at the start made Azure's first guess for the vowel "j", so a correct "mib" failed.)

2. Consonant swap check. Just after the line "const NASAL = ['m', 'n', 'ŋ'];" add:
     const CONS_PLAIN: Record<string, string> = {
       b: 'b', d: 'd', f: 'f', g: 'g', h: 'h', j: 'y', k: 'k', l: 'l', m: 'm', n: 'n', p: 'p', s: 's', t: 't',
       v: 'v', w: 'w', z: 'z', ɹ: 'r', ŋ: 'ng', ʃ: 'sh', tʃ: 'ch', dʒ: 'j', θ: 'th', ð: 'th', ʒ: 'zh',
     };
   Then in scoreAzureWord replace the line:
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss;
   with:
     const CONS_SAME: Record<string, string[]> = spanishL1
       ? { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'], v: ['v', 'b'], b: ['b', 'v'], ð: ['ð', 'd'], d: ['d', 'ð'] }
       : { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'] };
     let consSwap: { want: string; heard: string; score: number } | null = null;
     for (let ci = 0; ci < consPh.length; ci++) {
       const cp = consPh[ci];
       if (cp.p === 'ʃ' || cp.p === 'tʃ') continue;
       const nb = Array.isArray(cp.best) ? cp.best : [];
       const t1 = nb[0];
       if (!t1 || VOWELS.includes(t1.p)) continue;
       const same = CONS_SAME[cp.p] || [cp.p];
       if (same.includes(t1.p)) continue;
       const selfInList = nb.find((b) => same.includes(b.p));
       if ((t1.score || 0) >= 85 && (cp.score || 0) < 60 && !(selfInList && (selfInList.score || 0) >= 60)) {
         consSwap = { want: cp.p, heard: t1.p, score: Math.round(cp.score || 0) };
         break;
       }
     }
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss && !consSwap;
   In the diagnostic chain, add this branch right after the "} else if (digraphSwapMiss) {" branch and before "} else if (!vowelPass) {":
     } else if (consSwap && vowelPass) {
       diagnostic = {
         kind: 'consonant',
         expected: CONS_PLAIN[consSwap.want] || consSwap.want,
         heard: CONS_PLAIN[consSwap.heard] || consSwap.heard,
         score: consSwap.score,
         usedGrace: graceActive,
         usedProfile: Boolean(activeProfile || usedSpanishL1),
         observed: primaryObserved,
       };
   In the note line, put this right after ${digraphDetail}:
     ${consSwap ? `, swap ${CONS_PLAIN[consSwap.want] || consSwap.want}>${CONS_PLAIN[consSwap.heard] || consSwap.heard}` : ''}
   The numbers 85 and 60 are fixed. Voice fits, Mic Grace and voice profiles do not change them.

3. Glitch flag. In scoreAzureWord, just before "const nasalSchwa =", add:
     const tops = ph.map((p) => (Array.isArray(p.best) && p.best[0] ? p.best[0].p : ''));
     const sameTopEverywhere = ph.length >= 2 && tops[0] !== '' && tops.every((x) => x === tops[0]) && !ph.some((p) => p.p === tops[0]);
     const simpleWord = /^[a-z]+$/.test(targetCleanLower) && !/(sh|ch|th|wh|ck|ng|qu|ll|ss|ff|zz|ee|oo|ea|ai|oa|e$)/.test(targetCleanLower);
     const expectedSounds = simpleWord ? targetCleanLower.length + (targetCleanLower.match(/x/g) || []).length : 0;
     const glitchRedo = (sameTopEverywhere && Math.round(w.accuracy || 0) < 50) || (simpleWord && ph.length < expectedSounds);
   Add glitchRedo?: boolean to the return type next to alignmentDrop, and return glitchRedo next to alignmentDrop.

4. Glitch gets a free redo. In the Azure result handling (where scoreAzureWord's result is used, near the "aligner glitch" branch), add a new branch right after the spanishSBlendMatch branch and before the "scored.outcome === 'nothing'" branch:
     } else if (scored.glitchRedo) {
       finish({
         outcome: 'again',
         engine: 'azure',
         heard: heardText,
         note: `azure glitch (${scored.note})`,
       });
   This must never turn into a pass, and never into a miss. Leave the existing alignmentDrop branches as they are.

Leave everything else alone: vowel rules, digraph rules, the soft final sound rule, SPEECH_SCORE_CONFIG numbers, Chrome fallback, warm mic and pre-roll, Mic Grace, voice profiles, word voice fits, Spanish L1 fit, noSpeak runes, tap mode, crystals and save data.

5. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a word when Azure clearly hears a different consonant (its first guess 85 or higher, the right sound under 60 and not a close second at 60 or higher). s and z, and ch and j, count as the same; in Spanish L1 mode b and v, and d and th, also count as the same. When Azure returns noise (every sound guessed the same) or loses part of a simple word, the student gets a free redo. (Claude, Nov 30, from Mr. Scott's mic test)"
6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-29: consonant swap check and Azure glitch redo in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on):
1. Level 3: read "let" as "led", "dig" as "big", "pin" as "pim". Each one misses.
2. Level 3: read every word correctly once. Nothing misses that passed before.
3. Level 1 and 2: read the words correctly. Same results as your test today.
4. Test mode readout on a consonant miss shows "swap" with the two sounds, for example "swap t>d".

CLAUDE TESTS AFTER:
- The diff touches only speech.ts, BUILD.md and the session log.
- Replay all 78 tries in tools/studio-tests/mic-fixtures/2026-11-30.json through the new scoreAzureWord with tools/studio-tests/mic_replay.mts. Expected: 10 planted errors now miss, mib (9:12 pm) passes, map (7:55 pm) and mub (9:21 pm) give a free redo, every other good reading still passes, in plain, grace and Spanish L1 modes.
- Rebuild mic-test.html (tools/mic-test/build.mjs) so the test page uses the new code.

---

## S-27: New creature health for every built level (balance numbers only)

Status: tested (fa2ca86; Claude checked the diff, Nov 30: only the 12 balance lines and two docs; Lab run matches the sweep; Mr. Scott's playtests played as expected)
Goes with: CHECKLIST Step 8 (rebalance); docs/BALANCE-RESULTS.md "Run after S-26" and "Sweep, Nov 30"

Why: the S-26 run showed most random plans winning on Hard and Expert in Worlds 1 and 2 (up to 100%), while W3-L1 Hard could not be won (Mr. Scott lost about 7 times; the Lab won 0% of random plans). The old health cuts (0.25 to 0.45) were set for the weaker robot before S-23. Claude ran the Lab's own code headlessly on every graded cell, two seeds each, and picked the creature health (balance) that puts each cell near its tries-to-win target while the robot's best plans still win (Easy and Normal 100%, Hard and Expert 90% or more). Data only: no waves, creatures, defenders or costs change. W3-L2 Expert stays 0.43 (Mr. Scott's Expert reference). Start crystals stay as they are.

```
Task S-27: set new creature health numbers for every built level. Do only this task.

File to change: src/data/level1.ts (only the balance lines named below), plus docs/SESSION-LOG.md and BUILD.md (decisions list only).
Leave alone: every other field in every level (startCrystals, waves, words, runes, defenders, anchor, maps), creatures, defenders, costs, difficulty settings, the Balance Lab code, speech, voices, Spanish supports, save data.

1. Set each level's balance line to exactly these numbers (easy, normal, hard, expert):
   W1-L1 Thornwood Edge: it has no balance line today. Add one right after its startCrystals line:
     balance: { easy: 0.70, normal: 1.0, hard: 0.80, expert: 1.05 },
   W1-L2 Bramble Crossing: balance: { easy: 0.60, normal: 0.95, hard: 0.60, expert: 0.90 },
   W1-L3 Hollow Bridge: balance: { easy: 0.50, normal: 0.75, hard: 0.65, expert: 0.70 },
   W1-L4 Sunless Ruins: balance: { easy: 0.55, normal: 0.75, hard: 0.50, expert: 0.65 },
   W1-L5 Thornking's Heart: balance: { easy: 0.60, normal: 0.70, hard: 0.50, expert: 0.55 },
   W2-L1 Ashgate Outpost: balance: { easy: 0.50, normal: 0.60, hard: 0.50, expert: 0.55 },
   W2-L2 Smelter Causeway: balance: { easy: 0.20, normal: 0.45, hard: 0.35, expert: 0.50 },
   W2-L3 Ironrift Crossing: balance: { easy: 0.45, normal: 0.50, hard: 0.45, expert: 0.55 },
   W2-L4 Crucible Bastion: balance: { easy: 0.35, normal: 0.37, hard: 0.30, expert: 0.40 },
   W2-L5 The Furnace Core: balance: { easy: 0.40, normal: 0.45, hard: 0.30, expert: 0.35 },
   W3-L1 Dawnbreak Terrace: balance: { easy: 0.35, normal: 0.48, hard: 0.30, expert: 0.40 },
   W3-L2 Stonewatch Pass: today it copies W3-L1's balance (balance: W3_LEVEL1.balance ? { ...W3_LEVEL1.balance } : undefined). Replace that line with its own:
     balance: { easy: 0.20, normal: 0.35, hard: 0.30, expert: 0.43 },
2. Change nothing else. The Lab and the game both read these lines, so no other file needs a change.
3. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-27: new balance numbers for W1-L1 to W3-L2 from Claude's Lab sweep." Add to the Mr. Scott's decisions list in BUILD.md: "Level balance is set from the Lab so each difficulty matches its tries-to-win target: Easy 1 to 2 tries, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12, while a good plan still wins. W3-L2 Expert stays the Expert reference. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Play W1-L1 on Easy: it should feel easy.
2. Play W3-L1 on Hard: it should be beatable in a few tries.
3. Play one World 2 level on Expert: you should not win it without a loss on your first try.

CLAUDE TESTS AFTER:
- The diff changes only the 12 balance lines (11 edited, 1 added) and the two docs.
- Run the Lab (All levels, Ramp) after S-28 and compare with the sweep.

---

## S-28: Lab aims at tries-to-win, with targets measured from Mr. Scott's games

Status: tested (abb7e51; Claude checked, Nov 30: only listed files, sim.ts and bot.ts untouched, grades match; Lab suggestion estimates are not reliable, see BALANCE-RESULTS.md)
Goes with: docs/BALANCE-RESULTS.md "Calibrating any plan wins"

Why: S-26's "any plan wins" targets were guesses. Mr. Scott's own games now calibrate them: W3-L2 Expert took him 10 to 12 tries and the Lab's random plans win 22%; W1-L4 Hard and W2-L5 Expert he won on his first try (Lab 96% and 79%); W3-L1 Hard he never won (Lab 0%). Fitting those gives new targets for his tries table. The Lab's suggestions should also aim at this number (how many tries a student needs), since that is the feel Mr. Scott asked for. Builder Mode Lab only.

```
Task S-28: update the Balance Lab's "any plan wins" targets and aim suggestions at them. Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx (text only if needed), docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, level data, and everything the game uses. "W1-L1 (old)" grading works exactly as now.

1. In labTypes.ts ANY_PLAN_WIN_TARGETS, set (top is W1-L1, bottom is W8-L5; tolerances unchanged):
   easy: top 95, bottom 80. normal: top 65, bottom 50. hard: top 50, bottom 36. expert: top 27, bottom 21.
2. Change ANY_PLAN_SUMMARY_LINE to:
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21% (about 1 to 2, 2 to 3, 3 to 5 and 8 to 12 tries)"
3. Suggestions in Ramp mode aim at the any-plan target instead of the Anchor ramp:
   - Make a suggestion for a target cell when its any-plan grade is red, or its best plans win under 90%.
   - "Easier than target" means the probe's report.winRateRandom is above the any-plan target and its best plans win 90% or more. Anything else is harder.
   - Distance to target is the any-plan gap in points, plus 100 when best plans win under 90%.
   - Keep the same search steps and bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "any plan wins target".
4. The Anchor ramp grade stays in the table and the target lines exactly as now, as a second check. It no longer drives suggestions.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-28: any plan wins targets calibrated from Mr. Scott's games; suggestions aim at them." Add to the Mr. Scott's decisions list in BUILD.md: "Tries to win is the main balance target. The Lab's any plan wins targets come from Mr. Scott's own games: Easy 95 to 80%, Normal 65 to 50%, Hard 50 to 36%, Expert 27 to 21%. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Balance Lab, Ramp: the header shows "Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21%".
2. Run All levels and paste Copy results to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched.
- Grades match tools/studio-tests/regrade_ramp.py with the new table, and each cell matches the Nov 30 sweep at the S-27 numbers.

---

## S-26: Lab grades every level on the difficulty ramp and reports "any plan wins"

Status: tested (db8d5a7; Lab run pasted Nov 30; 45 of 48 grades match regrade_ramp.py, the other 3 sit on a grade edge where the Lab uses unrounded Anchor, so the Lab is right)
Goes with: CHECKLIST Step 8 (Lab targets); docs/BALANCE-RESULTS.md ("Losing is part of the fun" and the difficulty ramp, both OK'd by Mr. Scott Nov 29)

Why: today the Lab compares every level to W1-L1, so a later level that is harder on purpose shows red. The ramp gives each level its own target: a little harder each level, each new world starting a bit easier than the last world's final level. The Lab also only grades the robot's best plans (a student who has figured the level out). Mr. Scott wants students to lose some first tries, so the Lab adds a second number: the share of the robot's random plans that win, as a stand-in for a first try. Measurement call (Claude): use the random plans only (bot.ts winRateRandom). The refined plans are small tweaks of the best plans and would make first tries look too easy. This changes only the Builder Mode Balance Lab.

```
Task S-26: grade the Balance Lab on the difficulty ramp and report "any plan wins". Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, and everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data). Both robots must play exactly as now.

1. Grading setting. Add a Lab setting "Grade against" next to "Robot", with "Ramp" (default) and "W1-L1 (old)". "W1-L1 (old)" must work and print exactly as now, Expert ceiling included. Steps 2 to 6 apply to Ramp only. In Ramp mode skip the W1-L1 calibration run.

2. Ramp targets. In labTypes.ts add getRampTarget(levelId, difficulty). World number w comes from the level's worldId ('w3' is 3), level number n from level.num. Best-plan Anchor target, in percent:
   Easy: 95 on every level.
   Normal: 95 - 0.5*(n-1) - 0.5*(w-1).
   Hard: 92 - 1.5*(n-1) - 1.5*(w-1).
   Expert: 86 - 1.5*(n-1) - 1.5*(w-1), then kept between 70 and 85.
   Check numbers: W1-L1 Hard 92, W1-L5 Hard 86, W2-L5 Expert 78.5, W3-L2 Expert 81.5, W1-L1 Expert 85.

3. Ramp grade for each target cell (Easy at 40%, Normal at 60%, Hard at 80%, Expert at 100%), using the cell's winRate and anchorPct as today:
   Red "Too hard" if winRate is under 90%.
   Otherwise compare anchorPct to the ramp target: Green within 5 points; Yellow within 10; Red beyond 10. Yellow and Red are labeled "Too hard" when Anchor is below the target and "Too easy" when above.
   In Ramp mode there is no separate Expert ceiling check (the ramp replaces it).

4. Any plan wins. Add anyPlanWinRate to LabCellResult, set from report.winRateRandom in buildLabCell. Give each target cell a second grade against this per-difficulty table (put it in labTypes.ts as one table so it can be changed later):
   Easy: top 90%, bottom 75%. Normal: top 60%, bottom 40%. Hard: top 30%, bottom 15%. Expert: top 10%, bottom 2%.
   Level index i = 5*(w-1) + (n-1), from 0 (W1-L1) to 39 (W8-L5). Target = top - (top - bottom) * i / 39.
   Green within 10 points of the target (Expert: within 4); Yellow within 20 (Expert: within 8); Red beyond. Label "Too hard" when below, "Too easy" when above.
   This grade is report only. It does not change suggestions.

5. Suggestions in Ramp mode. Red ramp cells get suggestions as today, aimed at the ramp target instead of W1-L1: a result counts as "easier than target" when winRate is 90% or more and anchorPct is above the ramp target; anything else counts as harder. Distance to target is the Anchor gap in points, plus 100 when winRate is under 90%. Keep the same search steps and the same bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "ramp" instead of "W1-L1 green band".

6. Copy results text in Ramp mode:
   Header lines: "Robot: ..." as now, then "Grading: Ramp", then
   "Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85"
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 90 to 75% | Normal 60 to 40% | Hard 30 to 15% | Expert 10 to 2%"
   "Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins"
   Remove the "W1-L1 targets" and "Expert ceiling" lines in Ramp mode only.
   Widen each column to 34 characters. Target cells print like this:
   "100%W / 78%A [G] any 6% [G]"
   Non-target cells print as now.
   Under each level's table add one line per difficulty with the targets and grades, for example:
   "  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 8.4% (got 6%, G)"
   Round targets to one decimal.

7. Lab screen: in Ramp mode, the legend says "Green: within 5 pts of the ramp", "Yellow: within 10 pts", "Red: beyond 10 pts or wins under 90%", and the W1-L1 targets strip is replaced by the ramp and any-plan lines from step 6. Each target cell shows its any-plan number and color under its main number.

8. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-26: Lab grades on the difficulty ramp; reports any plan wins." Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab grades every level on the difficulty ramp, not against W1-L1: a little harder each level, each new world a bit easier than the last world's final level. Every Expert level stays about as hard as W3-L2 Expert (Anchor 70 to 85%). (Nov 29)" and "Losing is part of the fun. The Lab reports the share of random plans that win as a stand-in for a student's first try. Targets: Easy 90 to 75%, Normal 60 to 40%, Hard 30 to 15%, Expert 10 to 2%, from World 1 to World 8. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: "Grade against" shows, set to Ramp.
2. Run All levels. Each target cell shows a second number ("any") with its own color.
3. Under each level, the target lines show (for example "Expert target 81.5% Anchor").
4. Switch to "W1-L1 (old)" and run W1-L1 only: it looks like before.
5. Click Copy results (Ramp, all levels) and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched, so wins and Anchor numbers match the S-23 run.
- Regrade the pasted run with tools/studio-tests/regrade_ramp.py; the Lab's grades must match.
- Read the any-plan numbers on W3-L2 Expert and set exact any-plan targets from it (BALANCE-RESULTS.md).

---

## S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

Status: built (c4fc193, Nov 30; diff checked by Claude: only the three noSpeak entries and the rune miss guard; his mic checks pending)
Goes with: B5 (Azure cannot judge "baf"); Mr. Scott's report Nov 29 that baf and yit are read right, miss, and open Voice Check

Why: Azure scores a reading against how it thinks a word sounds. For a made-up word it guesses, and for baf and yit it guesses wrong, so a correct reading fails (B5). Three of those false misses open Voice Check, and a voice fit saved there would loosen that vowel for real words too. Reading call (Claude): voice fits get built only from real-word misses, where the checker knows the right sounds. Runes Azure cannot judge become tap only, like the old build did for baf. Mr. Scott decided Voice Check and voice fits stay on (Nov 29).

```
S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/data/level1.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/data/level1.ts add noSpeak: true to every entry whose w is 'baf' or 'yit' (today: baf near line 507, yit near line 1617, baf near line 1902). Keep every other field on those entries. These runes stay tap only even when the Spoken Runes setting is on.
2. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], count it only when the current word's kind is not 'rune'. A rune miss still shows the normal miss feedback and retry, and still counts as a miss in the stats. It just never moves toward opening Voice Check or the voice check offer.
3. Leave everything else alone: src/lib/speech.ts, QuickVoiceCheckModal.tsx, saved voice fits, Spanish L1 Voice Fit, the Spoken Runes setting, tap mode, crystals and save data all work exactly as now.
4. Add to the Mr. Scott's decisions list in BUILD.md: "Voice Check and voice fits stay on. A student could train a voice fit to accept a wrong reading; Mr. Scott judges the benefit worth that risk. (Nov 29)" and "Made-up runes Azure cannot judge (baf, yit) are tap only. Rune misses never open Voice Check; voice fits come only from real-word misses. (Nov 29)" and "Spoken Runes is on by default. Speech checking was balanced well enough to turn it back on. (Nov 29)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-25: baf and yit tap only; rune misses never open Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Spoken Runes on: baf and yit show no Say it button. Other runes still do.
2. Say three runes wrong on purpose in one level: Voice Check does not open.
3. Say three real short a words wrong on purpose in one level: Voice Check still opens.
4. Write down any other rune you read right that still misses, so Claude can add it to the tap-only list.

CLAUDE TESTS AFTER:
- The diff touches only the three data entries and the miss counter.
- Headless check that baf and yit come up tap only with Spoken Runes on.

---

## S-24: Two more cognate fixes (clip, mix)

Status: tested (f68e967, Nov 29; only the two entries changed)
Goes with: Spanish supports; Claude's cognate check of src/data/ellSpanish.ts after the chat and pin fix (5dd3f6f)

Why: a cognate tag tells a Spanish speaker "this English word looks and sounds like the Spanish one." For clip, the Spanish shown (sujetador / recortar) looks nothing like clip, though Spanish does use "clip" for a paper clip. For mix, mezclar is too far from mix in spelling and sound to help a reader. Reading call (Claude): show "clip" first for clip and keep its tag; remove the tag from mix.

```
S-24: Two more cognate fixes (clip, mix)

PASTE INTO AI STUDIO:
Change only src/data/ellSpanish.ts. Touch no other file except docs/SESSION-LOG.md.
1. The clip entry: change es to 'clip / sujetador'. Keep enDef and keep cognate: true.
2. The mix entry: remove cognate: true. Keep es 'mezclar' and keep enDef.
3. Change nothing else in the file. Every other word, translation, definition and cognate tag stays exactly as it is.
4. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-24: clip shows 'clip / sujetador'; mix is no longer marked as a cognate."
```

Done when (Mr. Scott checks, after syncing):
1. Spanish supports on: the clip card shows "clip / sujetador" with the cognate tag.
2. The mix card shows "mezclar" with no cognate tag.

CLAUDE TESTS AFTER:
- The diff touches only those two entries in ellSpanish.ts.

---

## S-23: Lab robot buys during waves, tries Rail openings, spends its crystals

Status: built (synced 324e92d, Nov 29; Lab only, behind Builder Mode; waiting on Mr. Scott's Copy results)
Goes with: CHECKLIST Step 8 (World 3 Lab robot); Test 19 (corrected)

Why: the Lab fights like the real game (checked side by side), but the robot does not play like Mr. Scott. It buys only between waves, puts new towers ahead of upgrades, never tries his openings or layout, fires powers as soon as they charge, and stops spending (Tests 19 and 20). Played his way, the Lab wins World 3 Expert, rarely, like his 10 to 12 tries (Test 19). This changes only the Builder Mode Balance Lab. Students and teachers never see it.

PASTE INTO AI STUDIO:

```
Task S-23: make the Balance Lab robot play like Mr. Scott. Do only this task.

Files to change: src/balance/sim.ts, src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data).

Mr. Scott's method: press Fluent, build, start the wave, add towers during the wave with crystals from kills, then Fluent and build again. He does not read during waves.

1. Buying during waves. In sim.ts run(), while a wave runs, check every 0.5 seconds of wave time and buy the robot's next planned builds and upgrades that it can pay for, in plan order. Planned items for the next wave may be bought during the current wave.
2. Spend leftover crystals. Before every wave, after the planned buys, spend what is left on the cheapest upgrade of a defender the robot owns (level 2, then level 3, then the specialization the plan picked, else the Lab's smart choice). Repeat until nothing is affordable.
3. Mr. Scott's openings. In bot.ts generateRandomGenes, make 40 percent of random plans start with one of these two openings (half each), then follow the normal counter-aware rules: (a) one Rail Turret upgraded all the way to Piercing Rail (spec a), target Strong, plus one Archer Tower upgraded as soon as crystals allow; (b) as many Rail Turrets as the start crystals plus one Fluent round can buy (at most 4), plus one Gravity Snare on the trail past the first quarter if crystals are left. Try many spots for the first towers: placement changes wave 1 losses from 1 to 14 Anchor.
3b. Plan order. Today buildActionQueue in sim.ts sorts every new tower ahead of every upgrade in the same wave, so the robot cannot upgrade an Archer while saving for its next Rail. Keep each plan's own order instead (an upgrade may come before a later new tower).
3c. Mr. Scott's layout. Add one more opening template from his W3-L2 Expert win (BUILD.md decisions list, Test 20 in jimmaoscott-lang/rift-runners docs/STUDIO-TESTS.md): Rail Turrets on tower spots beside the first 45 percent of the trail, nearest the Rift, preferring spots whose range covers two passes of the trail; Archer Towers (Volley) beside the last 25 percent near the Anchor; Gravity Snares on the trail between the Rails. On W3-L1 and W3-L2 also try his exact spots (u, v): Rails 0.371 0.429, 0.535 0.372, 0.313 0.290, 0.173 0.403, 0.624 0.385; Archers 0.624 0.618, 0.733 0.668; Snares 0.453 0.309, 0.641 0.221; Tesla 0.696 0.661.
3d. Save hero powers. Add a robot choice that holds Rally, Meteor and Freeze until the Final Wave (and Bonus waves). Try both and report the better.
4. Better budget guess. In estimateCumulativeBudgetAtWave, replace the flat 75 kill crystals per wave with 0.9 times the shards of every creature in the wave before it. Raise maxTowers by 4 in each style (12, 14, 16) and let the spend loop take up to 14 steps per wave instead of 6.
5. Old robot switch. Add a Lab setting "Robot" with "Current" and "Plays like Mr. Scott" (default). "Current" must give exactly the same results as before this task.
6. W1-L1 targets. Green, yellow and red compare every level to W1-L1 measured by the same robot. Measure W1-L1 again with the chosen robot and use those targets (the same way custom dials already recompute them). Show them in the Copy results text, and put "Robot: Plays like Mr. Scott" or "Robot: Current" in its header.
6b. Expert ceiling. Mr. Scott decided W3-L2 Expert as it is now is close to the hardest Expert should be. After the robot changes, run W3-L2 Expert at 100% and save its win rate and Anchor as the "Expert ceiling" in labTypes.ts. Mark any Expert target cell that is harder than the ceiling as red "Too hard", even when W1-L1 says otherwise. Show the ceiling numbers in the Copy results text.
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-23: Lab robot buys during waves, tries Rail openings, spends leftover crystals". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab robot plays like Mr. Scott: Fluent between waves, buys during waves with kill crystals, spends everything. (Nov 29)" and "W3-L2 Expert as it is now is close to the ceiling for Expert. Do not make Expert harder than this; the Lab uses it as the top of the Expert scale. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: the Robot setting shows. Run W3-L2 with the default.
2. Expert at 100% shows at least some wins (today it shows 0).
3. The Copy results text shows the Expert ceiling numbers.
4. Click Copy results and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; nothing the game uses changed.
- "Current" gives the same numbers as Test 13 (W3) and Run 4 (W2).
- Compare W3-L2 and W3-L1 with Test 19; then decide whether World 3 Hard needs retuning (Test 19 problem 2).

---

## S-22: Re-record three wrong sounds (chib, grem, wh)

Status: tested (031949b, Nov 29; voices accepted by Mr. Scott, no more re-records)
Goes with: Test 14; Mr. Scott's listening check after S-21, Nov 29

PASTE INTO AI STUDIO:

```
Task S-22: re-record 4 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, docs/word-ipa.json, all other word and sound clips, the "es" Spanish audio, UI sounds, narration, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott marked the current clips wrong.

1. "chib" /tʃɪb/. Made-up word. It rhymes with "rib" and "bib". The last sound is a clear voiced b with a slightly longer vowel before it. It must not sound like "chip". No "uh" after the b.
2. "grem" /gɹɛm/. Made-up word. It rhymes with "them" and "stem", with the same vowel as "get" and "bed". It must not sound like "gram" or "grim".
3. "snd:wh" and "snd:w" /w/. Use one new take for both. It is a quick glide that starts with round lips, like the very start of "wet". End it before the mouth opens into "ah" or "uh". Aim for about 0.2 seconds of sound.

Clean them the same way as S-21: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB, "snd:" clips peak at -6 dB.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and recent word; slow blend; the rule card; speech checking; Spanish clips; save data.

Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-22: re-recorded chib, grem, snd:wh, snd:w" with the check:audio output.
```

Done when (Mr. Scott checks, after syncing):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html.
2. chib ends in b. grem has the short e in "get". The wh and w tiles sound right.
3. Play chip, grid, when and whip to be sure they still sound right.

CLAUDE TESTS AFTER:
- Only the listed files changed; the 4 clips are new and the others keep the same lengths.
- Timing and loudness measure on all 512 clips; Spanish clips unchanged.

---

## S-21: Rebuild the word sound file (every clip, Leda, exact sounds)

Status: tested (fe623a7, Test 14, Nov 29; follow-up S-22)
Goes with: Test 10 problem 1; Mr. Scott's listening check with word-sound-check.html, Nov 29

Why: Mr. Scott listened through every clip and Claude measured them all (Nov 29). Wrong words (zime says something else, so no button matches), 18 near-silent clips, 90 clips with up to 0.44 seconds of silence before the word (zap, pan, fan), and about 90 that end too soon (cap). Fixing one clip at a time would not end, so every clip is re-made the same way, from exact sounds Claude wrote for each one in docs/word-ipa.json. That is how the S-20 words were made, and they came out right.

PASTE INTO AI STUDIO:

```
Task S-21: rebuild public/assets/audio/words/sprite.mp3 so every word and sound clip is correct, clear, even and tight. Do only this task.

Source of truth: docs/word-ipa.json in jimmaoscott-lang/rift-runners (read it from GitHub). It has one entry for every key in our manifest's "en" section: the key and its exact sounds in IPA. Use those sounds. Never guess a sound from the spelling, especially for made-up words.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section only), new scripts/check-audio.mjs, package.json (one script line), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything in src/, the "es" Spanish clips, UI sounds, narration, word lists and levels.

1. Record every "en" key again in Leda's voice from its IPA. Word alone, no carrier phrase, normal speed, American English.
   For "snd:" keys record the pure sound with no added vowel (BUILD.md section 5). Stop sounds (b, c, d, g, k, p, t, ck) are one short clean burst. Long vowel keys (snd:a_e, snd:i_e, snd:o_e) are the vowel name only.

2. Clean each clip:
   - Start: cut silence so the sound begins within 0.03 seconds of the clip start.
   - End: keep the whole word, including final sounds like the p in cap and the t in get. Leave 0.12 seconds of quiet after the sound fades out. Never cut while the word is still sounding.
   - Loudness: word clips peak at -3 dB. "snd:" clips peak at -6 dB.

3. Put all clips into one new sprite.mp3 (mono, 64 kbps or better) and rewrite the "en" start and length numbers in manifest.json. Same keys as now, no extras, none missing. Clips must not overlap.

4. Add scripts/check-audio.mjs and the package.json script "check:audio". For every "en" key it measures and prints any clip that fails:
   - word peak below -6 dB, or "snd:" peak below -9 dB
   - more than 0.06 seconds of silence before the sound
   - the last 0.05 seconds not quiet (louder than 40 dB below that clip's peak), which means the word is cut off
   - a key in docs/word-ipa.json missing from the manifest
   It must end by printing "0 problem clips".

5. Must keep working: tapping any word, choice, sound tile or recent word plays the right clip; slow blend; the rule card; speech checking; Spanish clips; save data.

6. Run npm run check:audio (it must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-21: word sound file rebuilt from word-ipa.json" with the check:audio output. Add to the Mr. Scott's decisions list in BUILD.md: "Word clips are recorded in Leda's voice from the exact sounds in docs/word-ipa.json (jimmaoscott-lang/rift-runners). New words get their sounds from Claude first. Run npm run check:audio after any clip change; it must show 0 problem clips. (Nov 29)"
```

Done when (Mr. Scott checks):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html after the sync (it plays the live game's sounds).
2. Play the rows that were wrong before: zime, gate, tape, cap, zap, pan, and a few sound tiles (bl, cl, fr, m, r). Each says the right thing right away, is easy to hear, and is not cut off.
3. Spot-check 10 other rows. Copy any new problems to Claude.
4. Sync to GitHub.

CLAUDE TESTS AFTER:
- Manifest "en" keys match docs/word-ipa.json exactly; "es" unchanged.
- Re-run Claude's timing and loudness measure (start delay, end cut, peak) on every clip.
- Diff touches only the listed files.

---

## S-20: World 3 Level 2, Stonewatch Pass (silent e long o, o_e)

Status: built (synced 8335f7d, Nov 29; word list and new clips checked by Claude)
Goes with: CHECKLIST Step 8 (World 3 Level 2); DESIGN.md section 5, "World 3 Level 2 word list"

Why: next level in the skill sequence. Long o with silent e (o_e) is the new lock; a_e and i_e from Level 1 come back as review locks. Claude wrote and checked the word list (word_check.py: 0 flags). This prompt adds the words, the sound rule and the level shell. The level borrows the Dawnbreak Terrace map and waves for now; its own map and new creatures come in a later prompt, and the Balance Lab sets its numbers.

PASTE INTO AI STUDIO:

```
Task S-20: add World 3 Level 2, "Stonewatch Pass", with the silent e long o (o_e) words below. Do only this task.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/components/QuickVoiceCheckModal.tsx, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips added to the sprite and manifest), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts (it already has an o_e entry), src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Sound rule. In PATTERN_RULES add o_e: label "Long o (o_e)", shortLabel "o_e", show "/ō/", word "home", ruleAudioId "rule.magice.v1", ruleLine "When a silent e sits at the end, it makes the vowel say its long name."

2. Spanish support. In ellSpanish.ts add o_e:
   labelEs: 'Vocal larga "o_e" (e muda)'
   tipEs: 'La "e" al final es muda y hace que la "o" diga su nombre en inglés: "ou".'
   bridgeEs: 'Compara "hop" (o corta) con "hope" (o larga /ou/). Practica con "home", "note" y "rope".'

3. Voice check profile. In QuickVoiceCheckModal.tsx add o_e: label "Long o (o_e)", soundTile "o_e", anchor "hope", contrast "hop", contrastPattern "o", tip "Let the silent e make the vowel say its long name, "oh", and round your lips as you say it.", swapHint "Round the vowel into its name ("oh") instead of the short "o" in hop."

4. Words. Add W3_L2_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). Mark cognate: true on note, code, zone and vote.
   home  o_e  [h,o,m,e]   1  [hum, hike]   casa
   hope  o_e  [h,o,p,e]   1  [hop, hate]   esperanza
   note  o_e  [n,o,t,e]   1  [not, nine]   nota
   rope  o_e  [r,o,p,e]   1  [rap, ride]   cuerda
   robe  o_e  [r,o,b,e]   1  [rob, rib]    bata
   code  o_e  [c,o,d,e]   1  [cod, cake]   código
   zone  o_e  [z,o,n,e]   1  [zip, zap]    zona
   joke  o_e  [j,o,k,e]   1  [jug, jab]    chiste
   vote  o_e  [v,o,t,e]   1  [vat, vet]    votar
   pole  o_e  [p,o,l,e]   1  [pot, pine]   poste
   stone o_e  [st,o,n,e]  1  [stun, stem]  piedra
   spoke o_e  [sp,o,k,e]  1  [spun, spin]  habló
   froze o_e  [fr,o,z,e]  1  [frog, frill] se congeló
   chose o_e  [ch,o,s,e]  1  [chop, chip]  eligió
   gate  a_e  [g,a,t,e]   1  [got, get]    portón
   name  a_e  [n,a,m,e]   1  [nine, nap]   nombre
   tape  a_e  [t,a,p,e]   1  [tap, top]    cinta
   time  i_e  [t,i,m,e]   1  [tame, tin]   tiempo
   kite  i_e  [k,i,t,e]   1  [kit, cat]    cometa
   ride  i_e  [r,i,d,e]   1  [rid, red]    montar
   Add W3_L2_RUNES (kind rune, azureRef = the rune itself):
   zote o_e [z,o,t,e] 1 [zot, zite]
   vope o_e [v,o,p,e] 1 [vop, vipe]
   fobe o_e [f,o,b,e] 1 [fob, fibe]
   jome o_e [j,o,m,e] 1 [jom, jime]
   dobe o_e [d,o,b,e] 1 [dob, dabe]
   tobe o_e [t,o,b,e] 1 [tob, tibe]
   bape a_e [b,a,p,e] 1 [bipe, bap]
   zime i_e [z,i,m,e] 1 [zame, zim]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

5. New clips in Leda's voice, added to the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Sounds (IPA):
   home hoʊm, hope hoʊp, note noʊt, rope roʊp, robe roʊb, code koʊd, zone zoʊn, joke dʒoʊk, vote voʊt, pole poʊl, stone stoʊn, spoke spoʊk, froze froʊz, chose tʃoʊz,
   hop hɑp, not nɑt, rob rɑb, cod kɑd,
   zote zoʊt, vope voʊp, fobe foʊb, jome dʒoʊm, dobe doʊb, tobe toʊb,
   vop vɑp, fob fɑb, jom dʒɑm, dob dɑb, tob tɑb, vipe vaɪp, fibe faɪb, jime dʒaɪm, dabe deɪb.
   Also add snd:o_e: a pure long o sound /oʊ/, no schwa, made the same way as snd:a_e and snd:i_e (BUILD.md section 5).
   Keep every existing clip exactly as it is.

6. Level. Add W3_LEVEL2 by copying W3_LEVEL1, then change only these:
   id 'w3-l2', num 2, name 'Stonewatch Pass'
   headline 'Hold Stonewatch Pass'
   description 'Wind-carved stone towers guard the high pass. Hold the road while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp.'
   wordsSummary 'silent-e long o (o_e), with a_e and i_e review, plus runes'
   rewardSummary 'Long o (o_e) sealed'
   vowels ['o_e', 'a_e', 'i_e'] (o_e first)
   runeRate 0.28
   realWords W3_L2_REAL_WORDS, runes W3_L2_RUNES
   Keep the same map, backdrop, path, no-build areas, waves, defenders, startCrystals 520, minWaves 7 and balance numbers as W3-L1 for now.
   Cutscenes: reuse W3-L1's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Stonewatch Pass. Master silent-e long o (o_e) to seal the pass."
     victory: "Stonewatch Pass is sealed. Long o (o_e) mastered."
     defeat: "The rift creatures broke through the pass. Regroup and try again."
   Spanish for those three lines:
     "Paso de la Atalaya de Piedra. Domina la o larga con e muda ("o_e") para sellar el paso."
     "El Paso de la Atalaya de Piedra está sellado. Dominaste la o larga ("o_e")."
     "Las criaturas del rift cruzaron el paso. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL1.nextLevelId = 'w3-l2'. Add 'w3-l2' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e) · Free Placement'. In MAP_URLS set 'w3-l2' to the W3-L1 map image.
   W3-L2 opens on the world map only after W3-L1 is won, like every other level.

7. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode.

8. Run the multi-voice Azure speech benchmark (BUILD.md section 4) on the o_e words and the six o_e runes. Report any word or rune that fails when read correctly. Do not change speech.ts in this task; just list the failures in the session log.

9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-20: World 3 Level 2, Stonewatch Pass (o_e)". Update docs/DESIGN.md section 7 with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 2 (Stonewatch Pass) teaches silent-e long o (o_e) with a_e and i_e as review locks. Its word list is Claude's and must not change without Claude. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Win W3-L1 (or use Unlock All Levels in Teacher Mode). Stonewatch Pass shows on the World 3 map.
2. In the level, the Forge shows three locks: o_e, a_e, i_e.
3. Tap the speaker on home, hope, stone and a rune like zote. Each sounds right in Leda's voice, long o clearly, not "hop".
4. Miss an o_e word on purpose. The rule card says long o and plays the silent e rule.
5. Spanish on: an o_e word shows its Spanish meaning.
6. Run the Balance Lab on W3-L2 and paste the results to Claude.
7. Sync to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L2 matches this list word for word.
- Every W3-L2 word and choice has a clip; snd:o_e exists.
- W3-L1 plays the same as before. Lint and build pass.
- Read the Azure benchmark results in the Studio session log.
- Next prompt: Stonewatch Pass map, plus new creatures and a defender (Mr. Scott's rule: at least two new creatures and one new defender per level), then balance from the Lab run.

---

## S-19: Kill box robot in the Balance Lab

Status: on hold (Mr. Scott, Nov 28). Do not run unless he asks.
Goes with: CHECKLIST Step 5b; Mr. Scott's report Nov 28

Why: Mr. Scott beat W1-L5 without losing any Anchor using one Golem in front of the bridge and about 4 Tesla Spires and 4 Ember Cannons (difficulty not stated). He expects this to work on nearly every level. The Lab robot clusters defenders in most random plans but does not follow this recipe, and it buys only between waves.

PASTE INTO AI STUDIO:

```
Task: add a "Kill box" robot to the Balance Lab. This is Mr. Scott's strategy. Do only this task.

Files: src/balance/ and the Balance Lab screen only. Do not change the game itself.

1. Add a Lab choice called "Robot style" with "Current" and "Kill box". Current must give the same results as before.
2. Kill box defenders: one Stone Golem blocking the trail, then Tesla Spires and Ember Cannons on legal tower spots that cover the trail closest to that Golem. Up to 4 Tesla Spires and 4 Ember Cannons, built in turns (Tesla, Ember, Tesla, Ember). No other defenders. If a level has only Tesla or only Ember, use the one it has. If it has no Golem, or neither tower, show "not unlocked".
3. Golem position: try every legal spot from 5 percent to 85 percent of the trail, in steps of 5 percent, measured from the Rift. Report the best one. Follow whatever placement limits the game has now.
4. Spend as fast as possible: the Golem comes first. Then buy the next item as soon as it is affordable, at any moment, including during a wave. In Kill box style the simulation must allow building and upgrading during waves, using the same costs and rules as the game. Try three orders and report the best: (a) build all towers, then upgrade; (b) fully upgrade each tower before building the next; (c) build two towers, upgrade both, then repeat. Include specializations, trying both Golem choices and using the Lab's existing smart choice for towers.
5. Hero powers work the same as in the Current robot.
6. Reading: first use the Lab's current reading model unchanged. Then, for each difficulty's target cell only (Easy 40, Normal 60, Hard 80, Expert 100), run the best kill box again with the robot reading fewer words between waves: 5, 3, 1 and 0 (skip any number that is not lower than the level's normal count). The robot starts the next wave right away after those words. Keep all Rift Lock and Final Wave rules. If the locks never fill, stop at the Lab's wave limit and call it "did not finish". Report the lowest number that still wins at least 80 percent of runs, and the total words read.
7. Results: use the same grid for the best kill box. Under each level list the Golem position (percent of trail), the build order, and the fewer-words results. The Copy results header must say "Robot: Kill box". Turn balance suggestions off for this style. Let Mr. Scott run one level or all levels.
8. Do not change levels, creatures, defenders, costs, balance numbers, waves, words, the game engine's rules, speech, voices, Spanish supports, difficulty settings or save data. If the game and the Lab need a shared rule, read it from the game without changing how the game behaves.
9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-19: Kill box robot in the Balance Lab". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab must test Mr. Scott's kill box (one Golem plus Tesla Spires and Ember Cannons, built as fast as possible) before levels are retuned. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Balance Lab, Robot style Kill box, run W1-L5. The copied results say "Robot: Kill box".
2. Run all levels and paste the results to Claude.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- Only src/balance/, the Lab screen, BUILD.md and the session log changed.
- Current robot results are unchanged.
- Kill box buys during waves; compare W1-L5 with Mr. Scott's play.

---

## S-18: Limit trail defenders

Status: parked (Mr. Scott, Nov 28). Do not run unless he asks.

Rules: at most 2 Stone Golems and 2 Spike Pits; no Golem, Spike Pit or Gravity Snare in the first 25 percent of the trail from the Rift; the Lab follows the same rules. Full prompt text was given in chat.

---

## S-17: Words read during a wave count toward the next wave

Status: synced (a6f92b9); code read, lint and build pass; play check from Mr. Scott
Goes with: CHECKLIST Step 5b; Mr. Scott's decision Nov 28

Why: words read during a wave pay full crystals but do not bring the next wave closer, so a fast reader earns far more per wave than the Balance Lab assumes (the Lab models only the words read between waves). Mr. Scott's son won Expert easily this way. With this change, every word still pays in full, crystals per wave stay what the Lab expects, and a fast reader simply gets the next wave sooner.

PASTE INTO AI STUDIO:

```
Task: let words read during a wave count toward the next wave. Do only this task.

Files: src/game/CanvasBattleEngine.ts, and src/components/BattleHUD.tsx only if the wave chip needs it. Leave everything else alone.

1. Add a private counter wordsBankedInWave (starts at 0). While phase is 'wave', every word that would count toward wordsUntilWave between waves (use the exact same rule as the existing code that does this.wordsForgedInWait += 1) adds 1 to wordsBankedInWave, up to a cap of getWordsPerWave(). Words past the cap still pay crystals and everything else as they do now; they just do not bank. Do not start a wave from inside a wave.
2. Every word keeps paying exactly what it pays now, during waves and between waves: crystals, Mega Forge, hero power charge, Rift Lock and mastery credit. Do not reduce any payout.
3. At both places where a cleared wave goes to phase 'between' (the normal wave clear and the bonus wave clear), replace the reset with:
   this.wordsForgedInWait = this.wordsBankedInWave;
   this.wordsUntilWave = Math.max(0, this.getWordsPerWave() - this.wordsBankedInWave);
   this.wordsBankedInWave = 0;
   Keep the wave bonus crystals and the toast as they are.
4. If wordsUntilWave is 0 after step 3, the next wave starts on its own after 3 seconds. Show this toast at the moment of the wave clear: "Next wave words already read! Wave {n} starts in 3 seconds." where {n} is the next wave number. The 3 seconds run on game time: they stop while the game is paused, while the miss instruction card is up, and during Time Freeze, and they follow 2x speed. Students can still build, upgrade and use the Send button during those 3 seconds. If the next wave is the Final Wave, use the same rule.
5. Reset wordsBankedInWave to 0 when a battle starts, when the final wave is cleared, and in startBonusSurge.
6. During a wave, the wave chip in BattleHUD shows the countdown for the next wave the same way it does between waves (for example "W4 · 5w"), going down as words are banked. Only change BattleHUD if it does not already show this.
7. Keep working exactly as now: the Wave 3s and Fluent playtest buttons (still in Teacher Mode only), speech checking, tap mode, voices, Spanish supports, save data, difficulty and dials, the Balance Lab (src/balance/ stays untouched), Expert grace and the miss instruction card.
8. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-17: words read during a wave count toward the next wave (3 second start when already read)". Add this line to the Mr. Scott's decisions list in BUILD.md: "Words read during a wave count toward the next wave; every word still pays in full. A fast reader gets the next wave sooner instead of extra crystals per wave. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Play a World 1 level, keep reading during wave 1: the wave chip counts down during the wave, and after the wave clears, the toast says the next wave starts in 3 seconds and it does.
2. Read nothing during a wave: after it clears, you still need the usual words before the next wave.
3. Teacher Mode, Wave 3s button on an Expert level: it should no longer feel like an easy win.
4. Your son replays an Expert level reading as fast as he can: still winnable, but hard.
5. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only CanvasBattleEngine.ts (and BattleHUD.tsx if needed), BUILD.md and the session log.
- Read the banking code: cap at one wave of words, payouts unchanged, 3 second start uses game time.
- Headless play: read during a wave and check the next wave starts 3 seconds after the clear.

---
## S-14: World 2 creature health and start crystals

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 3 (Claude's sim)

Why: World 2 still uses balance 1.0 (full creature health), while World 1 Levels 3 to 5 needed 0.40 to feel right. Claude ran the Studio's own Lab code (matches Run 2 exactly) with these numbers: every World 2 target cell comes out green or yellow, none red. W2-L4 and W2-L5 also need more start crystals (440, the same as W1-L5) so students can buy the armor and swarm counters their early waves need.

PASTE INTO AI STUDIO:

```
Task: change World 2 balance numbers. Data only. Do only this task.

1. In src/data/level1.ts, set these exact values:
   - w2-l1: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l2: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l3: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l4: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   - w2-l5: balance: { easy: 0.15, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   If a level has no balance line yet, add it next to startCrystals the same way World 1 levels have it.
2. Change nothing else: World 1 and World 3 levels, waves, creatures (including Cinder Imps), defenders, words, DIFFICULTIES, dials, src/balance/, speech checking, voices, Spanish supports and save data.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-14: World 2 balance 0.25 (W2-L5 Easy 0.15), W2-L4 and W2-L5 start with 440 crystals". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start W2-L4 on Hard: 440 crystals before reading any word.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the five World 2 balance lines, two startCrystals lines and the session log changed.

---

## S-15: Cinder Imps match what the game tells students

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b

Why: the W2-L1 briefing tells students Cinder Imps "resist half of slows" and to "blast clusters with Ember Cannons." The data says 85% slow resist and 65% fire resist, so the game's own advice does not work. Claude's sim shows the change below does not change win rates (World 2 stays green either way), so this is about the advice being true. Changing the data keeps the voiced briefing as is (cutscenes are paused).

PASTE INTO AI STUDIO:

```
Task: make the Cinder Imp match its briefing. Data only. Do only this task.

1. In src/data/level1.ts, in CREATURES.cinderimp: change slowResist from 0.85 to 0.5, and delete the fireResist line. Leave hp, speed, anchor, shards, hit and size as they are.
2. If src/balance/sim.ts or src/game/CanvasBattleEngine.ts has its own copy of Cinder Imp resist numbers, make it match. If both read CREATURES, change nothing there.
3. Change nothing else: other creatures, waves, levels, balance numbers, briefing text, defenders, words, src/balance/ logic, speech checking, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-15: Cinder Imp slowResist 0.5, no fire resist (matches the W2-L1 briefing)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Play W2-L1 a minute: Frost Totems visibly slow Cinder Imps, and Ember Cannon blasts take out imp packs.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the cinderimp lines and the session log changed.

---

## S-16: Balance Lab can suggest lower health

Status: tested (passed, Test 12 follow-up, Studio commit 6f95025)
Goes with: CHECKLIST Step 5b

Why: the Lab never suggests a balance below 0.40. World 2 needed 0.25, so the Lab said "Needs wave redesign" for W2-L4 and W2-L5 when numbers alone fixed them (Claude tested 0.15 and 0.25 with the Lab code). A lower floor makes its suggestions useful for future levels.

PASTE INTO AI STUDIO:

```
Task: lower one Balance Lab limit. Do only this task.

1. In src/balance/labTypes.ts, change SUGGEST_MIN_BALANCE from 0.4 to 0.1.
2. Change nothing else: SUGGEST_MAX_BALANCE, the bot, the sim, the targets, the results format (it already prints the new floor), levels, creatures and everything in the game itself.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-16: Lab suggestion floor 0.10 (was 0.40)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Builder Mode, open the Balance Lab, run all levels (or only World 2 if the Lab lets you pick levels). The results header says "balance 0.10 to 1.20".
2. Click Copy results and paste them into the next Claude chat.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the one constant and the session log changed.
- Compare the pasted World 2 run with Run 3 in docs/BALANCE-RESULTS.md: every target cell green or yellow.

---

## S-13: W1-L5 start crystals bug, W1-L2 Normal nudge

Status: tested (Nov 28: synced as e9698c7; diff shows only the w1-l2 balance line and the session log)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 2

Why: after S-12, Mr. Scott played W1-L5 and started with 520 crystals, but S-12 set W1-L5 startCrystals to 440 and the Lab ran it at 440 (Run 2 header). 520 is W3-L1's test value, so some code is likely giving W1-L5 (or every level) the wrong start. S-12 never reached GitHub (account was down), so Claude cannot see the code; AI Studio must find the cause. W1-L5 cannot be judged until real play matches the Lab. Also W1-L2 Normal @ 60% stays red (72% Anchor) in both runs, so it gets a small step down (0.80, not the Lab's 0.40).

PASTE INTO AI STUDIO:

```
Task: fix a start crystals bug and change one balance number. Do only this task.

1. Bug: World 1 Level 5 (w1-l5) has startCrystals 440 in src/data/level1.ts, but in real play the battle starts with 520 crystals (520 is W3-L1's startCrystals). Find the cause. Check: every place that sets crystals at battle start (App.tsx makeInitialSnapshot, CanvasBattleEngine constructor), whether the battle uses a stale or wrong level object, any leftover W3-L1 test value applied to other levels, and any bonus added at start. Fix it so every level starts every difficulty with exactly its own startCrystals, before any word is read. Do not change any startCrystals or balance number to hide the bug. If you find no bug and the 520 came from crystals earned by reading words before wave 1, change nothing for step 1 and say so.
2. In src/data/level1.ts, w1-l2 balance becomes exactly:
   balance: { easy: 1.0, normal: 0.80, hard: 0.70, expert: 1.0 },
3. Change nothing else: other levels' startCrystals and balance, waves, words, creatures, defenders, DIFFICULTIES, dials, src/balance/, speech, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-13: start crystals bug (cause: <one sentence>) and W1-L2 Normal 0.80". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start a battle on Hard and look at crystals before reading any word: W1-L1 shows 105, W1-L5 shows 440, W3-L1 shows 520.
2. Sync to GitHub if the account is back.
3. Play W1-L5 on Hard with the Fluent button and say whether it still feels too easy.

CLAUDE TESTS AFTER:
- Read the session log cause and the fix (git diff, once synced): only the start crystals code and the w1-l2 balance line changed.
- If W1-L5 is still too easy at 440: raise W1-L5 hard balance in 0.10 steps (0.45 to 0.55) and rerun the Lab, keeping Hard @ 80% green or yellow.
- Lab rerun (W1-L2 only is enough): Normal @ 60% should move to yellow or green.

---

## S-12: World 1 balance from the Lab (health scale and start crystals)

Status: tested (Nov 28: Lab Run 2 shows W1-L3 and W1-L4 green or yellow; W1-L3 Hard playtest felt great; W1-L5 start crystals bug found, see S-13)
Goes with: CHECKLIST Step 5b (apply prompt, World 1 first); docs/BALANCE-RESULTS.md Run 1

Why: the Lab run with hero powers and the counter-aware robot shows World 1 getting much harder after Level 2. On W1-L3, W1-L4 and W1-L5 the robot loses every target cell, and on W1-L5 Hard and Expert it loses even at 100% reading. This matches Mr. Scott's W1-L3 Hard playtest (lost twice, then barely won using every hero power). World 1 has no Cinder Imps, so these levels can be fixed with numbers alone. World 2 waits for a creature fix.

Claude's choices: take the Lab's tested values for every cell that lost games. W1-L2 Normal keeps 1.0, because the robot already wins every game there and only loses some Anchor health, which is fair challenge. W1-L2 Expert keeps 1.0 for the same reason. W1-L1 is the target and does not change.

PASTE INTO AI STUDIO:

```
Task: set the balance numbers for World 1 Levels 2 to 5. Do only this task. Claude (the director) picked every number below from the Balance Lab; use them exactly.

File: src/data/level1.ts only. In each level object below, set startCrystals to the number given and add (or replace) the balance line exactly as written. balance scales creature health for that level and difficulty (1.0 = no change). Change nothing else in these levels: waves, words, runes, pads, names and story stay the same.

1. w1-l1: no change. Do not add a balance line.
2. w1-l2: startCrystals 140 (unchanged).
   balance: { easy: 1.0, normal: 1.0, hard: 0.70, expert: 1.0 },
3. w1-l3: startCrystals 155 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 },
4. w1-l4: startCrystals 205 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.40 },
5. w1-l5: startCrystals 440 (was 255).
   balance: { easy: 0.40, normal: 0.40, hard: 0.45, expert: 0.40 },

Leave alone: every World 2 and World 3 level (W3-L1 keeps its current test values), CREATURES, DIFFICULTIES, the difficulty dials, src/game/CanvasBattleEngine.ts, everything in src/balance/, speech checking, voices, Spanish supports and save data.

Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-12: World 1 balance from the Lab (W1-L2 to W1-L5)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. The game builds and W1-L1 plays the same as before.
2. Builder Mode, Balance Lab, Run All, Copy results, paste into the next Claude chat.
3. Play W1-L3 on Hard with the Fluent button. It should feel close to W1-L1 Hard: a real fight you can win without needing every hero power.

CLAUDE TESTS AFTER:
- level1.ts has exactly these values and no other level changed (git diff).
- Lab rerun: every World 1 target cell is green or yellow, with no losses on the diagonal.
- If W1-L3 to W1-L5 now feel too easy in Mr. Scott's playtest, raise balance in steps of 0.10 and rerun the Lab.

---

## S-11: Word list fixes (choices, runes and a few words)

Status: tested (passed, Claude Test 10, Nov 27)
Goes with: CHECKLIST Step 4 (word list check); Test 9, problems 1 to 5

Why: Test 9 found tap choices that are slurs or crude words when the game says them aloud, short i and short e choice pairs before m or n that sound the same for many Gulf Coast speakers, one choice that sounds exactly like its word, three words that use patterns not taught yet, and one rune with a spelling English does not use. Every new word below already has a clip in the word sprite, so no audio is added.

PASTE INTO AI STUDIO:

```
Task: replace some words and tap choices in the level word lists. Do only this task. Claude (the director) picked every word below; use them exactly.

File: src/data/level1.ts only. Change only the entries listed. Keep each entry's other fields (es, sayAlso, azureRef, pattern, tiles) unless a new line is given in full.

1. LEVEL1_RUNES and LEVEL5_RUNES: replace the rune entry "fim" with
   { w: 'zim', kind: 'rune', options: ['zam', 'zum'] },
2. LEVEL2_REAL_WORDS and LEVEL4_REAL_WORDS: "fog" options become ['fig', 'dog'].
3. LEVEL2_RUNES: "fum" options become ['fam', 'fub'].
4. LEVEL3_REAL_WORDS: replace these five entries, in the same spots:
   hem -> { w: 'bed', kind: 'real', options: ['bad', 'bud'], es: 'cama' },
   pen -> { w: 'leg', kind: 'real', options: ['lag', 'log'], es: 'pierna' },
   men -> { w: 'set', kind: 'real', options: ['sit', 'sat'], es: 'poner' },
   den -> { w: 'beg', kind: 'real', options: ['big', 'bag'], es: 'rogar' },
   ten -> { w: 'let', kind: 'real', options: ['lot', 'lad'], es: 'dejar' },
5. LEVEL3_REAL_WORDS, new options:
   net ['nit', 'nap'], pin ['pan', 'pun'], fit ['fet', 'fot'], mix ['mux', 'max'], win ['wan', 'wun']
6. LEVEL3_RUNES: replace "tev" with { w: 'teb', kind: 'rune', options: ['tab', 'tib'] }, and "zem" options become ['zum', 'zam'].
7. LEVEL4_REAL_WORDS, new options:
   net ['nit', 'nap'], pen ['pun', 'pan'], pin ['pan', 'pun'], win ['wan', 'wun'], sun ['sin', 'san']
8. LEVEL5_REAL_WORDS, new options:
   hem ['hum', 'ham'], den ['dan', 'dug'], fit ['fet', 'fot'], pin ['pan', 'pun']
   LEVEL5_RUNES: "zem" options become ['zum', 'zam'].
9. W2_L3_REAL_WORDS: delete the "frost" and "frill" entries.
   W2_L3_RUNES: "frab" options become ['frib', 'frop'].
10. W2_L5_REAL_WORDS: replace "blink" with
   { w: 'blip', kind: 'real', pattern: 'bl', tiles: ['bl', 'i', 'p'], targetTileIdx: 0, options: ['lip', 'blob'], es: 'señal breve' },
   W2_L5_RUNES: "thab" options become ['tab', 'shab'].
11. W3_L1_REAL_WORDS: "cake" options become ['cap', 'bike'].
    W3_L1_RUNES: "dake" options become ['dak', 'dime'].
12. Do not change: placement probe words, any other entry, speech checking (src/lib/speech.ts), voice fits, the word audio sprite or manifest, Spanish supports, save data, difficulty, waves or defenders. Old saved progress must still load.
13. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: word list rules (Claude): tap choices are heard, so a choice never sounds like its word, never sounds like a crude or hurtful word, and never pairs short i with short e before m or n (pin and pen sound alike for many Gulf Coast students). Words on screen use only patterns taught so far. Claude checks every word list before a level ships. Use only words that already have a clip in public/assets/audio/words, or record new ones in Leda's voice."
14. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you changed and their total size.

Done when:
- In tap mode, World 1 Level 3 shows bed, leg, set, beg and let, and never hem, pen, men, den or ten.
- No word anywhere has a choice that swaps short i and short e before m or n.
- "sun" plays sin and san as its choices.
- World 2 Level 3 has no frost or frill; World 2 Level 5 shows blip in place of blink.
- Every choice button still plays a recorded voice (no computer voice).
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Re-run `dump_words.ts` and `word_check.py` on the new Studio commit: 0 flags.
- Every word and choice is in the word audio manifest.
- Only `src/data/level1.ts`, BUILD.md and the session log changed.
- Play W1 L3 in tap mode in headless Chrome at 1093 x 614: new words appear, choices play, no console errors.

---

## S-10: Expert grace, part 2: overtime waves stop growing on Expert

Status: cancelled (Mr. Scott, Nov 27: missing many words should be able to cost the level; that is motivation to read carefully). Do not run.
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 1.

Why: a level is won only after every Rift Lock fills, and a lock needs nearly all first-try reads (for example 10 of the last 11). Each miss delays the locks. After the level's listed waves run out, every extra wave gets 10 to 18% more creature health and about 14% more creatures. On Expert, a student who misses words falls into extra waves that keep growing until the anchor falls. That is a miss ending the level.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 2. On Expert only, extra waves (waves past the level's listed waves, while the Rift Locks are still open) stop getting stronger. Do only this task.

1. In startNextWave in src/game/CanvasBattleEngine.ts, in the regular (not bonus) branch: when this.difficulty is 'expert', treat extraWaves as 0 for strength. So on Expert, extraScale is 1 and waveCountMult is 1, and every extra wave plays at the strength of the level's last listed wave (still with the Expert preset and dials applied, as now).
2. Keep the Final Wave boost (finalBoost) working on Expert. When the locks fill, the Final Wave is still the last listed wave times finalBoost.
3. Easy, Normal and Hard keep growing extra waves exactly as now.
4. Bonus Surge waves (after the level is won) are unchanged on every difficulty.
5. Do not change: level data, endless hpStep and countStep values, creature stats, the S-07 difficulty presets, Builder Mode dials, lock rules, crystal payouts, speech checking, voice fits, Spanish supports or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 2: on Expert, extra waves while the Rift Locks are still open stay at the strength of the level's last listed wave. Misses can slow a win on Expert but cannot make the level unwinnable. Bonus Surge waves are unchanged."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert, wave 8 of a 6-wave level has the same creature counts and health as wave 6.
- On Hard, wave 8 of a 6-wave level is stronger than wave 6, as before.
- On Expert, the Final Wave still gets its boost.
- Bonus Surge waves play the same as before on every difficulty.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Start waves in World 1 Level 3 (6 listed waves) on Expert and Hard with locks open, through wave 9. Expert waves 7 to 9 match wave 6 in counts and health; Hard waves grow as in commit 72b0305.
- Fill the locks on Expert in overtime: the Final Wave is wave 6 strength times finalBoost.
- Bonus Surge waves match commit 72b0305 on all four difficulties.
- Easy, Normal and Hard regular waves 1 to 6 match commit 72b0305.

---

## S-09: Expert grace, part 1: half crystals for a second-try read on Expert

Status: tested (passed, Claude Test 8, Nov 27)
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 2.

Today every difficulty pays 30% for a second-try read (real word 4, rune 8). The approved Expert grace pays half on Expert.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 1. On Expert only, a word read right on the second try earns half crystals. Do only this task.

1. In src/data/level1.ts add expertSecondShare: 0.5 to FORGE_CONFIG. Leave every other FORGE_CONFIG number as it is.
2. In currentPayout in src/components/RuneForgePanel.tsx: when settings.difficulty is 'expert', tries is exactly 1, usedHelp is false and the word is not revealed, pay Math.round(refBase * FORGE_CONFIG.expertSecondShare). That gives real word 6, rune 13, and a spoken second try 6 (spoken reads use the real word base after a miss, as now).
3. Everything else pays as now on every difficulty: first-try reads, heard-it-first (speaker used) at 30%, a second try after using the speaker at 30%, a shown word at 3, and Mega Forge.
4. A second-try read still does not count as a clean read: no Mega Forge pip, no Rift Lock credit, and the word still goes on the practice list.
5. In completeForge, when the Expert half payout is used, change the feedback line to exactly "Second try, and it landed. Half crystals." (with voice fit: "Second try, and it landed (matched your voice profile). Half crystals."). Other difficulties keep the current lines.
6. Do not change: the simulate buttons (computeSimRound), lock rules, wave timing, the difficulty presets, Builder Mode dials, speech checking, voice fits, Spanish supports, the miss instruction card, or save data.
7. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 1: on Expert, a word read right on the second try earns half crystals (real word 6, rune 13). Misses never cost crystals. One miss never ends a level; missing many words can, and that is intended."
8. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert: miss a real word, then pick it right: +6 crystals and the new feedback line.
- On Expert: miss a rune, then pick it right: +13.
- On Expert: use the speaker, then read right: +4 (unchanged).
- On Normal: miss a real word, then pick it right: +4 and the old feedback line.
- Mega Forge streak and Rift Lock counts behave as before after a second-try read.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Payout table on all four difficulties: first try, second try, heard first, heard first then second try, shown; real word, rune and spoken. Only the Expert second-try cells change (4 to 6, 8 to 13).
- Second try on Expert: streak resets, lock shows a miss, word on practice list.
- Diff touches only FORGE_CONFIG, currentPayout, the feedback line, BUILD.md and the session log.

---

## S-08: Correct the GitHub sync rule in BUILD.md

Status: tested
Goes with: CHECKLIST Step 3; Test 5 limits check

PASTE INTO AI STUDIO:

```
Task: correct the GitHub sync rule. This is a documentation task only. Do only this task.

1. In BUILD.md section 6, replace the whole "GitHub Sync File-Count and Size Lock" bullet with:
   - **GitHub Sync Rules**: Each sync (one task) changes fewer than 150 files and less than 15 MB, counting the full size of every added or changed file. These are cautious project numbers; the exact limit is not published. Split bigger work into more than one task and sync. The 150 file and 15 MB numbers do not apply to the whole repo. Keep the whole repo under 1,000 files (the reported AI Studio GitHub import limit), every file under 50 MB (GitHub blocks files over 100 MiB), and the published site under 1 GB. Project history: a 653 file commit failed; a 106 file, 9.0 MB commit worked.
2. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: the 150 file and 15 MB numbers apply to each sync, not to the whole repo. See the GitHub Sync Rules in section 6."
3. Search BUILD.md, README.md and docs/DESIGN.md for any other line that applies 150 files or 15 MB to the whole repo, and change it to match. Leave old docs/SESSION-LOG.md entries as they are.
4. Keep the Audio Sprite Packing Rule and the Image and Voice Compression Rule as they are.
5. From now on, at the end of each task, report how many files the task added or changed and their total size.
6. Change no code, art or audio.
7. Housekeeping: add a docs/SESSION-LOG.md entry.

Done when:
- BUILD.md says the 150 file and 15 MB numbers are per sync.
- No current rule applies them to the whole repo.
- Only documentation files changed.
```

CLAUDE TESTS AFTER:
- Diff shows only documentation changes; rule and decision lines match.

---

## S-07: Make Mr. Scott's difficulty numbers the standard

Status: tested (passed, Claude Test 5, Nov 27)
Goes with: CHECKLIST Step 2; Mr. Scott's dial test, Nov 27

His dial settings: Easy health 50, speed 90. Normal health 60, speed 90. Hard 100, 100. Expert health 100, speed 110, creatures 110. Extra words 0 on all four.

PASTE INTO AI STUDIO:

```
Task: Mr. Scott tested the difficulty dials and chose new standard numbers for every level. Build them into the difficulty presets, so the game plays his way with all dials at their default of 100. Do only this task.

1. In src/data/level1.ts add a countMult number to DifficultyConfig, then set DIFFICULTIES to exactly:
   - easy: hpMult 0.38, speedMult 0.828, countMult 1.0
   - normal: hpMult 0.504, speedMult 0.855, countMult 1.0
   - hard: hpMult 0.92, speedMult 0.98, countMult 1.0
   - expert: hpMult 1.0, speedMult 1.1, countMult 1.1
2. In startNextWave in src/game/CanvasBattleEngine.ts, apply the preset countMult together with the count dial, rounding once: for creatures that are not bosses, count = Math.max(1, Math.round(baseCount * preset countMult * dial countPct / 100)). Boss counts never change. Keep the existing local wave countMult for bonus and endless waves working as it does now (rename it if the names are confusing). This applies to every level and every wave, including bonus and endless waves.
3. Change the four desc texts to exactly:
   - easy: "Weakest creatures, so students can focus on reading."
   - normal: "Balanced for steady runs."
   - hard: "Tough waves that reward smart upgrades."
   - expert: "The most, fastest and strongest creatures for veteran Rift Runners."
4. Keep the Builder Mode dials. All of them stay at default 100 (extra words 0), and Reset to default returns to 100.
5. Do not change anything else: no level data, creature stats, defenders, crystals, words between waves, speech checking or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: standard difficulty for all levels is Easy health 0.38 and speed 0.828; Normal health 0.504 and speed 0.855; Hard health 0.92 and speed 0.98; Expert health 1.0, speed 1.1 and creature count 1.1. This replaces the earlier note to keep the Level 1 Hard and Expert numbers."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- With every dial at 100, Easy and Normal creatures are clearly weaker and a little slower than before.
- Hard plays exactly as before.
- Expert creatures are a little faster, and bigger groups have more creatures.
- Boss counts are unchanged.
```

CLAUDE TESTS AFTER:
- Run commit b4049ab with his dial settings and the new build with default dials: counts, health and speed match on all four difficulties in several levels, including bonus waves (health may differ by 1 from rounding).
- Boss counts unchanged; dials still default to 100.

---

## S-06: Level names and the silent e rule get recorded voices

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 3

PASTE INTO AI STUDIO:

```
Task: record the missing level name lines and the silent e rule line in the Leda voice. Do only this task.

1. Generate these clips with Leda, calm and clear. Say exactly this text, nothing added.
   - rule.magice.v1: "When a silent e sits at the end, it makes the vowel say its long name."
   - level.w1-l1: "Thornwood Edge"
   - level.w1-l2: "Bramble Crossing"
   - level.w1-l3: "Hollow Bridge"
   - level.w1-l4: "Sunless Ruins"
   - level.w1-l5: "Thornking's Heart"
   - level.w2-l1: "Ashgate Outpost"
   - level.w2-l2: "Smelter Causeway"
   - level.w2-l3: "Ironrift Crossing"
   - level.w2-l4: "Crucible Bastion"
   - level.w2-l5: "The Furnace Core"
   - level.w3-l1: "Dawnbreak Terrace"
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
3. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
4. This is not cutscene or story narration. Do not record the level story paragraph or touch any cutscene.
5. Do not change anything else.
6. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- The speaker on every level card says the level name in Leda's voice.
- The silent e Sound Rule card reads its rule line in Leda's voice.
- Older clips (Wave 1, Final wave, Mega Forge) still sound right.
- If you could not generate a clip, say which one. Do not substitute the computer voice or another voice.
```

CLAUDE TESTS AFTER:
- All 12 ids in the manifest, clips inside the sprite length, old entries unchanged.
- `robot_voice_check.py`, plus level card speaker and silent e card: no computer voice.
- File count and size.

---

## S-05: Walkthrough steps get a recorded voice

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 2

PASTE INTO AI STUDIO:

```
Task: record the 7 Level 1 walkthrough steps in the Leda voice. Do only this task.

1. For each step in WALKTHROUGH_STEPS (src/App.tsx), record one clip with Leda, calm and clear. Say the title, pause briefly, then the body, using the exact words in the code today. Say "Rift Locks and Hero Powers" for the "&" in step 6. Do not rewrite any text.
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with ids walk.step1 through walk.step7 under "en" in public/assets/audio/ui/manifest.json. Do not shift or change any existing clip.
3. In src/components/BattleHUD.tsx, make the "Hear tutorial step" button call sound.speakUI with the id walk.step plus the step number, with the title and body as fallback text.
4. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
5. This is tutorial audio. It is not cutscene or story narration, so the cutscene pause does not block it. Touch no cutscene.
6. Do not change anything else: no walkthrough order, text, highlights or Spanish text.
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- All 7 speaker buttons play Leda's voice, and each clip matches the words on screen.
- No clip is cut off or runs into the next one.
- If you could not generate a clip, say which one. Do not substitute another voice.
```

CLAUDE TESTS AFTER:
- walk.step1 to 7 in the manifest, old entries unchanged.
- `robot_voice_check.py`: walkthrough speaker shows no computer voice.
- File count and size.

---

## S-04: Hero powers use the recorded voice

Status: tested (passed, Claude Test 4, Nov 27)
Goes with: CHECKLIST Step 4; Test 3 voice problem 1

PASTE INTO AI STUDIO:

```
Task: make the three hero powers play their recorded voice clips instead of the computer voice. Do only this task.

Cause: castHeroPower in src/game/CanvasBattleEngine.ts sends the speech ids power.rally, power.meteor and power.freeze. public/assets/audio/ui/manifest.json has the recordings under hero.rally, hero.meteor and hero.freeze, so the game never finds them.

1. Change the three ids in castHeroPower to hero.rally, hero.meteor and hero.freeze.
2. Keep the on-screen messages exactly as they are.
3. Tell me what words each of the three existing clips says, if you know from how they were made. If a clip says something that does not fit its power, tell me and do not re-record it yet.
4. Do not change anything else: no audio files, numbers, gameplay, speech checking or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- Rally, Meteor and Time Freeze each play a recorded clip. No computer voice.
- The messages on screen look the same as before.
```

CLAUDE TESTS AFTER:
- `robot_voice_check.py`: all three hero powers show no computer voice.
- Diff: only the three ids and the session log changed.

---

## S-03: Top bar fits small Chromebook screens

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 5; Test 1 problem 8

PASTE INTO AI STUDIO:

```
Task: stop the battle top bar from overlapping on small screens. Do only this task.

Problem: at a 1093 x 614 window (a Chromebook at 125% zoom), the pause button covers the "Send now" part of the wave button in the top bar of src/components/BattleHUD.tsx.

1. Make the top bar fit with no overlap at every window size from 1024 x 576 up to 1920 x 1080.
2. When the window is narrower than 1200 pixels, the hero power buttons (Rally, Meteor, Freeze) show only their icon and charge count (for example "12/15" or "GO!"), and their name moves into the button's title tooltip and aria-label. Wider windows look exactly as they do now.
3. Every top bar button keeps a tap target of at least 32 by 32 pixels.
4. Do not change anything else: no gameplay, numbers, text, Teacher Mode, speech or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- At 1093 x 614 and at 1024 x 576, every top bar button is fully visible and none overlap, including "Send now", pause, speed, help, settings, Stop and the Teacher Mode badge.
- At 1366 x 768 the top bar looks the same as before.
```

CLAUDE TESTS AFTER:
- Screenshots and button-overlap check at 1024 x 576, 1093 x 614, 1366 x 768 (student view and Teacher Mode).

---

## S-02: Builder-only difficulty dials (replaces the earlier Easy and Normal balance prompt)

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 2

Why it changed: Mr. Scott played Easy and Normal and is happy with all four difficulties as they are (Nov 27). He wants dials only for himself while building future levels. Teachers and students never see or change them.

PASTE INTO AI STUDIO:

```
Task: add a Builder Mode with difficulty dials, for the game builder only. Do only this task. With every dial at its default, the game must play exactly as it does now on all four difficulties.

1. Builder Mode
   - In src/lib/metrics.ts add a constant BUILDER_CODE = "runner-build". It is not a setting and is not shown or changeable anywhere in the game.
   - In the Teacher Tools code box (src/components/SettingsModal.tsx), typing BUILDER_CODE turns on Teacher Mode AND Builder Mode. The teacher code still turns on Teacher Mode only.
   - Builder Mode lives in React state in src/App.tsx only, like Teacher Mode. It is never saved and turns off on every page load.
   - While Builder Mode is on, the amber badge reads "Builder Mode on" instead of "Teacher Mode on".

2. Difficulty dials (shown only in Builder Mode)
   - In Settings, add a "Difficulty dials" panel with one row each for Easy, Normal, Hard and Expert.
   - Each row has 4 number fields: Creature health %, Creature speed %, Number of creatures %, Extra words between waves.
   - Defaults: 100, 100, 100, 0 for every row. These multiply on top of the current DIFFICULTIES values in src/data/level1.ts, which do not change.
   - Allowed ranges: health 25 to 300, speed 50 to 200, number 25 to 300, extra words -5 to 10.
   - A "Reset to default" button sets every row back to 100, 100, 100, 0.
   - A "Copy dial values" button copies a short text table of all four rows to the clipboard.
   - Dial values are kept in React state only. They are never saved, and they reset on page load. Do not add any localStorage keys.

3. Apply the dials in one place each, so they work on every level, now and future:
   - Health and speed: where creatures are spawned in src/game/CanvasBattleEngine.ts, multiply on top of the existing hpMult and speedMult.
   - Number of creatures: where wave groups are queued in src/game/CanvasBattleEngine.ts, multiply each group's count and round to the nearest whole number, minimum 1. Bosses are never removed or reduced.
   - Extra words: write one helper function that returns words between waves (the level's waveEvery plus the dial, never below 3 and never above 15). Use it everywhere waveEvery is read: the top bar wave counter, the Rune Forge and the engine. Rift Lock targets do not change.
   - Never change difficulty during a battle based on how the student is doing.

4. Do not change anything else: word lists, crystal rewards, speech checking, voice fits, Spanish supports, Runner Basic Training, defender stats, wave definitions in the level data, Teacher Mode tools, save data keys, Copy Teacher Note.

5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; add to "Mr. Scott's decisions" in BUILD.md: "Difficulty dials are a builder-only tool behind Builder Mode. Teachers and students never see them. Good dial values get written into the game as the real numbers, then dials go back to default. Builder Mode and the dials are removed before release."

Done when:
- A fresh page load shows no dials and no Builder Mode, and Teacher Mode with the teacher code shows no dials either.
- Code runner-build shows the "Builder Mode on" badge and the Difficulty dials panel.
- With all dials at default, Level 1 wave 1 on every difficulty has the same creatures as before (Hard: 10 Rift Wisps and 4 Thornbacks, 8 words to the first wave).
- Setting Normal "Number of creatures" to 50% gives half as many creatures in Level 1 on Normal and no change on the other three difficulties.
- Setting Normal "Extra words" to 2 makes the top bar count 2 more words to the first wave on Normal only.
- Reloading the page turns Builder Mode off and puts every dial back to default.
```

CLAUDE TESTS AFTER:
- Student view and Teacher Mode show no dials; builder code shows them.
- Wave counts and words-to-wave match the level data on all four difficulties at default, in Level 1 and one World 2 level.
- One dial change at a time affects only its own difficulty; reload clears everything; no new localStorage keys.

---

## S-01: Teacher lock for test and setup tools

Status: tested (passed, Claude Test 2, Nov 27)
Goes with: CHECKLIST Step 1; Test 1 problem 1

PASTE INTO AI STUDIO:

```
Task: put every test and setup tool behind a Teacher Mode, so students never see them. Do only this task.

Why: students can see the Playtest buttons (free crystals), the cutscene preview links, the lock Clear buttons, Unlock All Levels and Reset Placement. Students will find them in minutes, skip the reading, and the teacher data becomes meaningless.

1. Add Teacher Mode.
   - In src/lib/metrics.ts settings, add teacherCode (string, default "rift2026"). Do not add a saved "teacher mode on" flag.
   - Teacher Mode lives in React state in src/App.tsx only. It starts off every time the page loads, so a student never inherits it.
   - In src/components/SettingsModal.tsx, add a "Teacher Tools" button at the bottom. Tapping it asks for the teacher code. A right code turns Teacher Mode on. A wrong code shows "That code did not work." and nothing else.
   - While Teacher Mode is on, show a small amber badge "Teacher Mode on" in the top bar of the title screen and the battle screen, with a "Turn off" button.
   - In Teacher Mode, Settings shows a "Change teacher code" field (4 to 20 letters or numbers).

2. Hide these unless Teacher Mode is on (remove them from the page, do not just grey them out):
   - The Playtest panel (Fluent, Steady, Guided) in src/components/RuneForgePanel.tsx, about line 1223.
   - The Opening Scene, Victory Scene and Defeat Scene links in the title header, and the "Preview Opening / Victory / Defeat" links at the bottom of the title screen (src/components/TitleScreen.tsx, about lines 112 to 125 and 660), plus the "Preview" tags on level cards (about line 371).
   - Every lock Clear button: src/components/BattleHUD.tsx (about lines 659, 695 and 734) and src/components/TitleScreen.tsx (about line 571).
   - Unlock All Levels and Reset Placement in src/components/SettingsModal.tsx (about lines 311 to 346). The Unlock All Levels setting itself stays saved as it is now, so a teacher can open levels on a student's device and leave.
   - The "Load MP4" button in src/components/CutscenePlayer.tsx (about line 279).
   - Any other button whose only job is testing or previewing that you find while doing this. List each one in the session log.

3. Do not change anything else. These must keep working exactly as they do now: Rune Forge words and crystals, SAY IT and speech checking, Listen and Pick, Quick Voice Check and voice fits, Spanish and ELL supports, Sound Rule cards, the walkthrough, waves and balance numbers, difficulty choice, Runner Basic Training, save data (do not rename any localStorage keys), and Copy Teacher Note.

4. Housekeeping: run npm run lint and npm run build and fix any errors. Add a docs/SESSION-LOG.md entry. Add this rule to BUILD.md section 3: "Student screens show no test or setup tools. Every new test, preview or unlock tool goes behind Teacher Mode." Also add this rule to BUILD.md: "Cutscene pause: do not create or regenerate any cutscene images, narration or scripts until Mr. Scott says the rest of the build is finished. Cutscenes will be redone as static files as the last step." Keep the repo under 150 files; this task needs no new files.

Done when:
- A fresh page load shows no Playtest panel, no scene preview links, no Clear buttons, no Unlock All Levels, no Reset Placement and no Load MP4.
- Settings, Teacher Tools, code rift2026 shows all of them again plus the amber "Teacher Mode on" badge.
- Reloading the page turns Teacher Mode off.
- A wrong code shows "That code did not work."
- Level 1 still plays start to finish in both SAY IT and Listen and Pick.
```

CLAUDE TESTS AFTER:
- Fresh load at 1366 x 768 and 1093 x 614: none of the listed buttons in the page (search all visible buttons, including inside Settings and the cut scene player).
- Wrong code, right code, reload: Teacher Mode turns on and off as described.
- Scripted run of Level 1 still forges words, builds defenders and launches waves. No new console errors.
- Diff check: only the files named above changed, and no localStorage key was renamed.
- Repo still under 150 files and its size did not grow.

## S-42: Bot crystal estimate and wave length estimate use countScale

Status: tested (0e4519f, Dec 2, Test 29)
Goes with: Test 28 problem 1

```
Task S-42: make two estimates respect countScale. Do only this task.

Files to change: src/balance/bot.ts, src/components/RuneForgePanel.tsx, docs/SESSION-LOG.md.
Leave alone: all level data and balance numbers, CanvasBattleEngine.ts, sim.ts, words, speech, audio, the tutorial, save data.

1. In computeWaveShardsEstimate in src/balance/bot.ts, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult and countPct.
2. In estimateAverageWaveSeconds in src/components/RuneForgePanel.tsx, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-42: bot crystal estimate and wave length estimate now use countScale."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, shows about: W1-L4 Hard random wins 45%, best plan 90% wins / 74% Anchor; W2-L5 Normal 47%, 100% / 97%.
```

CLAUDE TESTS AFTER: diff touches only those files; those two Lab cells match; W2-L4 Normal rechecked on eight rolls.

---

---

## S-59: Stonewatch Pass waves and balance (Crag Troll and Granite Shellback join the fight)

Status: tested (passed Dec 3, Test 38)
Goes with: CHECKLIST "Stonewatch Pass rebuild", Test 37, docs/WORLD3-PLAN.md

Why: the new map made Stonewatch Pass harder (Expert went from about 20% of random plans winning to 0% with the old waves). This gives the level its own waves with the two new creatures and sets new health numbers. Claude tested this exact list on the Lab robot over 8 rolls.

PASTE INTO AI STUDIO:

```
Task S-59: give World 3 Level 2 (Stonewatch Pass) its own wave list and new balance numbers. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL2 only: waves, balance, enemiesSummary), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1 (including W3_LEVEL1.waves, which W3_LEVEL2 copies today), every other level, countScale, startCrystals, waveEvery, words, runes, the map, every creature and defender number, the Balance Lab code, EXPERT_CEILING, speech, audio, the tutorial, the victory finish, save data.

1. In W3_LEVEL2 replace "waves: W3_LEVEL1.waves" with its own list. Exactly these 7 waves (gap and delay in seconds; a group with no delay starts at 0):
   Wave 1, hp 1.12: shieldbearer 4 gap 2.7; galewraith 4 gap 2.1 delay 3.5; cragtroll 1 gap 1 delay 8; cinderimp 4 gap 0.72 delay 11.
   Wave 2, hp 1.3: galewraith 6 gap 1.75; shrieker 4 gap 1.85 delay 3; shieldbearer 5 gap 2.4 delay 6.5; shellback 1 gap 1 delay 10; cinderimp 8 gap 0.6 delay 13.
   Wave 3, hp 1.5: galewraith 8 gap 1.5; weaver 4 gap 3 delay 2.5; shrieker 6 gap 1.55 delay 5.5; cragtroll 2 gap 3 delay 8; splitter 5 gap 2.2 delay 10.
   Wave 4, hp 1.74: shieldbearer 6 gap 1.95; shellback 3 gap 2.6 delay 2.5; galewraith 9 gap 1.35 delay 4.5; weaver 4 gap 2.7 delay 7; shrieker 7 gap 1.4 delay 9; cinderimp 10 gap 0.5 delay 12.
   Wave 5, hp 2.0: galewraith 10 gap 1.2; shellback 4 gap 2.4 delay 2.2; cragtroll 3 gap 2.6 delay 5; weaver 5 gap 2.5 delay 7.5; shrieker 8 gap 1.3 delay 9.5; brute 3 gap 2.8 delay 12; splitter 5 gap 2 delay 14.
   Wave 6, hp 2.28: galewraith 12 gap 1.1; shieldbearer 8 gap 1.7 delay 2; shellback 5 gap 2.2 delay 4.5; weaver 6 gap 2.3 delay 7; shrieker 9 gap 1.2 delay 9; cragtroll 4 gap 2.2 delay 11.5; cinderimp 12 gap 0.44 delay 14.5.
   Wave 7, hp 2.55: galewraith 12 gap 1; shellback 6 gap 2 delay 2; shieldbearer 8 gap 1.6 delay 4; weaver 6 gap 2.1 delay 6.5; shrieker 10 gap 1.12 delay 8.5; brute 4 gap 2.35 delay 11; cinderimp 12 gap 0.4 delay 14; cragtroll 6 gap 1.1 delay 20.
   Write them in the same format as the other levels' waves ({ hp, groups: [{ type, count, gap, delay }] }), in this order.
2. Set W3_LEVEL2.balance to { easy: 0.20, normal: 0.44, hard: 0.28, expert: 0.30 }. countScale stays { normal: 0.77 }.
3. Set W3_LEVEL2.enemiesSummary to: "Crag Trolls, Granite Shellbacks, Gale Wraiths, Shieldbearers, Rift Shriekers, Forge Weavers, Cinder Imps, Rift Splitters, and Ironbark Brutes"
4. In BUILD.md, Mr. Scott's decisions, add: "Stonewatch Pass (W3-L2) has its own waves (S-59): a Crag Troll scouts alone in Wave 1, a Granite Shellback in Wave 2, and Wave 7 closes with a Crag Troll rush. Balance easy 0.20, normal 0.44, hard 0.28, expert 0.30 (Claude, Dec 2). The new Expert lands in the EXPERT_CEILING range. Do not change them without Claude."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-59: Stonewatch Pass waves with Crag Trolls and Granite Shellbacks; balance 0.20, 0.44, 0.28, 0.30."

Done when:
- Lint and build pass.
- World 3 Level 1 waves and numbers are unchanged.
- Stonewatch Pass Wave 1 sends one Crag Troll by itself after the first creatures, and Wave 2 sends one Granite Shellback by itself.
- Balance Lab, seed 101, Plays like Mr. Scott, W3-L2: Easy random plans about 93% (that seed is an unlucky roll for the Lab's own plan, about 80W / 75A); Normal about 58%, 100W / 92A; Hard about 43%, 100W / 100A; Expert about 23%, 100W / 83A. Within 5 points is fine.
```

CLAUDE TESTS AFTER: diff touches only W3_LEVEL2 fields, BUILD.md and the log; dump W3_LEVEL2 and compare to this list; W3_LEVEL1 waves byte-for-byte the same; allcells on w3-l2 seed 101 and 8 rolls on Hard and Expert; headless play to Wave 2 on Normal to see the two scouts walk the switchbacks.

---

## S-60: Acid Sprayer picture on its button (build bar and Loadout)

Status: tested (passed Dec 3, Test 38)
Goes with: Test 37 problem 1

Why: every defender button shows its picture except the Acid Sprayer, which shows an empty purple square. The picture list in App.tsx names each defender by hand and S-57 did not touch that file.

PASTE INTO AI STUDIO:

```
Task S-60: the Acid Sprayer button shows an empty square instead of its picture. Do only this task.

File to change: src/App.tsx (the setDefenderThumbs call inside loadGameSprites().then, about line 532), docs/SESSION-LOG.md.
Leave alone: everything else, including the sprites, the engine and the Balance Lab.

1. Today setDefenderThumbs lists archer, spike, golem, frost, ember, tesla, rail and gravity by hand. Build the object from ALL_DEFENDER_ORDER instead: for each defender id, if bank.sprites[id] exists, use bank.sprites[id].dataUrl. That way every future defender gets its picture without another change here. Import ALL_DEFENDER_ORDER from src/data/level1.ts if App.tsx does not already.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-60: defender button pictures come from ALL_DEFENDER_ORDER (Acid Sprayer picture fixed)."

Done when:
- Lint and build pass.
- On Stonewatch Pass the Acid Sprayer button in the build bar and in the Loadout shows the green tank picture.
- Every other defender button looks the same as before.
```

CLAUDE TESTS AFTER: screenshot of the build bar and Loadout on W3-L2 at both sizes; every button has a picture.

---

## S-61: Rift label moves below the Rift when it is near the top edge

Status: tested (passed Dec 3, Test 38)
Goes with: Test 37 problem 2

Why: on Stonewatch Pass the Rift sits near the top of the map. Its label ("The Rift · wave incoming") is drawn above it, so on a Chromebook (1093 x 614) it slides under the Pause and Stop buttons.

PASTE INTO AI STUDIO:

```
Task S-61: keep the Rift label clear of the top buttons. Do only this task.

File to change: src/game/CanvasBattleEngine.ts (drawLandmarkBadges only), docs/SESSION-LOG.md.
Leave alone: everything else, including the Rift Anchor label, the map data and the Balance Lab.

1. In drawLandmarkBadges the Rift pill is drawn at (riftPos.x + 28, riftPos.y - 62). If riftPos.y - 62 is less than 130 (world pixels), draw it at (riftPos.x + 28, riftPos.y + 74) instead, below the Rift. Every level whose Rift is lower on the map keeps the label where it is now.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-61: Rift label moves below the Rift when the Rift is near the top edge."
3. Remind Mr. Scott to sync now (end of the S-59 to S-61 batch).

Done when:
- Lint and build pass.
- On Stonewatch Pass the Rift label sits just below the Rift gate and does not touch the top buttons at 1366 x 768 or 1093 x 614.
- On World 3 Level 1 and World 1 Level 1 the Rift label is where it was.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: screenshots of W3-L2, W3-L1 and W1-L1 at both sizes.

---

## S-56b: Balance Lab robot spots for the new Stonewatch map

Status: tested (passed Dec 2, Test 37)
Goes with: S-56. Mr. Scott ran S-56 before step 5 (the robot spots) was added to it.

PASTE INTO AI STUDIO:

```
Task S-56b: one small Balance Lab fix that goes with S-56. Do only this task.

File to change: src/balance/bot.ts (one condition), docs/SESSION-LOG.md.
Leave alone: everything else, including the new Stonewatch Pass map from S-56 and EXPERT_CEILING.

1. In src/balance/bot.ts, augmentSpotsForMrScott uses MR_SCOTT_W3_EXACT_SPOTS when level.id is 'w3-l1' or 'w3-l2'. Those are Mr. Scott's tower spots on the Dawnbreak Terrace map, and Stonewatch Pass now has its own map. Change the condition to 'w3-l1' only.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-56b: Lab robot uses the Dawnbreak tower spots on W3-L1 only."
3. Remind Mr. Scott to sync now (this sync also carries S-56).

Done when:
- Lint and build pass.
- The Balance Lab runs W3-L1 and W3-L2 with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: tested together with S-56.

---

## S-57: Acid Sprayer (new defender for Stonewatch Pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass), Mr. Scott approved the plan (Dec 2)

Why: Stonewatch Pass gets one new defender. The Acid Sprayer does little damage but strips armor for a few seconds, so other towers hit at full power. In S-58 its acid also stops the Crag Troll from healing.

PASTE INTO AI STUDIO:

```
Task S-57: add a new defender, the Acid Sprayer, unlocked in World 3 Level 2 (Stonewatch Pass). Do only this task.

Files to change: src/data/level1.ts (DefenderType, DEFENDERS, ALL_DEFENDER_ORDER, W3_LEVEL2.defenders), src/game/CanvasBattleEngine.ts (firing, the new damage type, drawing), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), src/game/sprites.ts (new sprite), one new sprite image in src/assets/images, src/data/ellSpanish.ts (Spanish name and descriptions), BattleHUD.tsx only if a defender list there needs the new type, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other defender and creature, every level's waves and balance numbers, W3_LEVEL1 and every level before Stonewatch Pass, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add DefenderType 'acid', named "Acid Sprayer", shortName "Acid", kind 'tower'. Add it to the end of ALL_DEFENDER_ORDER.
   desc: "Sprays acid that melts armor for a few seconds, so your other towers hit at full power. Ground creatures only."
2. Numbers (these are starting numbers; Claude retunes them after testing):
   - cost 115, up [80, 120]
   - Level 1: dmg 6, range 5.0, rate 1.2, splash 1.6, armorShred 2.5
   - Level 2: dmg 8, range 5.4, rate 1.3, splash 1.8, armorShred 3.0
   - Level 3: dmg 11, range 5.8, rate 1.4, splash 2.0, armorShred 3.5
   - Specialty a, "Caustic Cloud", cost 175: dmg 12, range 6.2, rate 1.4, splash 2.8, armorShred 4.0. desc: "A wide burst of acid that melts the armor of a whole pack."
   - Specialty b, "Melt Jet", cost 175: dmg 34, range 6.4, rate 1.1, no splash (one target), armorShred 6.0. desc: "A focused stream that melts one big creature's armor for a long time."
3. How it fires: like the Ember Cannon's lobbed shell (copy that code path), with these differences:
   - It never targets flying creatures.
   - A new damage type 'acid'. Acid damage ignores armor and has no resist.
   - Every creature in the splash gets armorShred for the listed seconds (use the existing armorShredTimer, the same one Rail Shatter Coil uses).
   - Also set a new creature timer, corrodeTimer, to the same seconds (in CreatureRuntime in the engine and in sim.ts). Count it down like armorShredTimer. Nothing reads it yet; S-58 uses it to stop healing.
   - Look: a bright green glob and a green splash. A corroded creature gets a faint green drip or tint while corrodeTimer is above 0. No effect in Focus Mode or Reduced Motion beyond the tint.
4. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a squat stone and brass tank with a nozzle on a swivel, green glowing liquid in glass panels. Under 120 KB. Use the same sprite for all levels of the tower, the way the other towers do.
5. Unlock: add 'acid' to the end of W3_LEVEL2.defenders. No other level gets it yet.
6. Spanish (ellSpanish.ts): nameEs "Rociador de Ácido", descEs "Rocía ácido que derrite la armadura por unos segundos, para que tus otras torres hagan daño completo. Solo criaturas de tierra." Specialty a: "Nube Cáustica", "Una ráfaga amplia de ácido que derrite la armadura de todo un grupo." Specialty b: "Chorro Derretidor", "Un chorro concentrado que derrite la armadura de una criatura grande por mucho tiempo."
7. Balance Lab: sim.ts plays the Acid Sprayer exactly like the game (same targeting, splash, shred, corrodeTimer, no fliers). In bot.ts, random plans may pick it whenever the level offers it. The counter-aware buyer treats it as a counter for armored creatures (armor 0.3 or more), the same way it treats the Rail Turret.
8. In BUILD.md, Mr. Scott's decisions, add: "Acid Sprayer (S-57): World 3 Level 2's new defender. Acid damage ignores armor, never hits fliers, strips armor (armorShredTimer) and sets corrodeTimer. Starting numbers; Claude tunes them. One new defender and two new creatures in every new level (Mr. Scott, Dec 2)."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-57: Acid Sprayer added to Stonewatch Pass."
10. This prompt adds art: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Stonewatch Pass shows the Acid Sprayer in the Loadout; World 3 Level 1 and earlier levels do not.
- It fires green globs at ground creatures only and never at fliers.
- Creatures it hits show the green tint, and an Archer then hits a Shieldbearer for clearly more damage while the tint lasts.
- Both specialties can be bought and work.
- Spanish captions show the Spanish name and description.
- The Balance Lab runs W3-L2 on all four difficulties with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless: place an Acid Sprayer, force-spawn Shieldbearers and Shriekers, check no shots at fliers, armorShredTimer and corrodeTimer set, damage with and without shred; compare the game and the Lab sim on one fixed wave; sprite size and white keying; Spanish text.

---

## S-58: Crag Troll and Granite Shellback (new creatures for Stonewatch Pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass)

Why: Stonewatch Pass gets two new creatures that need the right defenders. The Crag Troll heals unless fire or acid stops it. The Granite Shellback has a thick stone shell that acid or the Rail Turret breaks. This prompt adds them to the game and the Lab with Intel cards. They do not go into any wave yet; S-59 does that after Claude tests the waves on the Lab robot.

PASTE INTO AI STUDIO:

```
Task S-58: add two new creatures, the Crag Troll and the Granite Shellback. Do only this task. Do not put them in any wave yet.

Files to change: src/data/level1.ts (CreatureType, CreatureDef, CREATURES), src/game/CanvasBattleEngine.ts (regen and burn timer, drawing), src/balance/sim.ts and src/balance/bot.ts (same rules), src/game/sprites.ts (two new sprites), two new sprite images in src/assets/images, src/data/intel.ts (two cards), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every existing creature and defender, every level's waves and balance numbers, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add to CreatureDef an optional field regen (share of max health healed per second).
2. Add to CreatureRuntime (engine and sim.ts) a burnTimer. Any hit with damageType 'fire' sets burnTimer to 2.0 seconds. Count it down every frame.
3. Regen rule (engine and sim.ts, same code): a creature with regen heals regen x maxHp x dt each frame, never above maxHp, unless corrodeTimer > 0 (acid, from S-57) or burnTimer > 0. While it is healing, show small green plus sparks rising from it (none in Focus Mode or Reduced Motion). While corroded or burning, no sparks.
4. Crag Troll: id 'cragtroll', name "Crag Troll", hp 210, speed 1.0, anchor 3, shards 6, hit 16, size 1.22, armor 0.15, slowResist 0.2, regen 0.06.
   Sprite: a hulking mossy mountain troll with gray stone skin and a club made of rock, hand-inked, 1:1 on pure white, facing the same way as the other walking creatures. Under 120 KB.
5. Granite Shellback: id 'shellback', name "Granite Shellback", hp 240, speed 0.85, anchor 3, shards 7, hit 18, size 1.2, armor 0.6, fireResist 0.4, electricResist 0.3, slowResist 0.3, gravityResist 0.6.
   Sprite: a low, wide beast like a giant armadillo or tortoise whose shell is cracked gray granite with glowing purple rift veins, hand-inked, 1:1 on pure white, same facing. Under 120 KB.
6. Intel cards in src/data/intel.ts (exact text):
   cragtroll:
     does: "The Crag Troll heals itself very fast. If you only hit it a little, it will be fine again in a few seconds."
     beats: "Fire and acid stop the healing, so spray it with an Acid Sprayer or burn it with an Ember Cannon first."
     esDoes: "El Crag Troll se cura muy rápido. Si solo lo golpeas un poco, en unos segundos estará bien otra vez."
     esBeats: "El fuego y el ácido detienen la curación, así que rocíalo con un Acid Sprayer o quémalo con un Ember Cannon primero."
   shellback:
     does: "This creature wears a thick stone shell. Arrows, fire and lightning barely scratch it."
     beats: "Acid melts the shell, so every tower hits it at full power. A Rail Turret can also punch right through it."
     esDoes: "Esta criatura lleva un caparazón grueso de piedra. Las flechas, el fuego y los rayos casi no le hacen daño."
     esBeats: "El ácido derrite el caparazón, así que todas las torres le hacen daño completo. Una Rail Turret también lo atraviesa."
   World 3 cards use tap-a-word audio. Every word on these cards must play in Leda's voice when tapped. If a word has no clip yet, record it in Leda's voice and run npm run check:audio (0 problem clips).
7. Balance Lab: sim.ts heals and burns exactly like the game. In bot.ts the counter-aware buyer treats a level with regen creatures as needing fire or acid, and a level with armor 0.5 or more as needing acid or rail.
8. In BUILD.md, Mr. Scott's decisions, add: "Crag Troll (regen 6% a second, stopped by fire or acid for 2 seconds after a hit) and Granite Shellback (armor 0.6, resists fire, shock and gravity) are Stonewatch Pass's new creatures (S-58). Starting numbers; Claude tunes them and places them in waves (S-59)."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-58: Crag Troll and Granite Shellback added (not in waves yet)."
10. This prompt adds art and audio: remind Mr. Scott to sync now.

Done when:
- Lint and build pass, and npm run check:audio shows 0 problem clips.
- No level's waves changed: every level plays exactly as before.
- In Teacher Mode, the Intel card text is correct for both creatures, and every word on the cards plays in Leda's voice when tapped.
- Both sprites show on a clean background (no white box).
- The Balance Lab runs W3-L2 with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless: force-spawn each creature on Stonewatch Pass, check troll healing on and off with Ember and Acid hits, sparks off in Reduced Motion, Shellback damage from Archer, Rail and Acid-then-Archer; game and Lab sim heal the same on one fixed setup; word clips on the cards; then design the S-59 waves on the Lab robot over 8 rolls.

---

## S-56: Stonewatch Pass gets its own map (switchbacks down the pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass), Mr. Scott (Dec 2: "I don't like the repeat map")

Why: World 3 Level 2 reuses the Dawnbreak Terrace map from Level 1. This prompt gives it its own map only. Waves, creatures, words and balance stay as they are for now; new creatures, a new defender and new waves come in later prompts.

PASTE INTO AI STUDIO:

```
Task S-56: give World 3 Level 2 (Stonewatch Pass) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL2 map fields only), src/game/sprites.ts (the 'w3-l2' map entry only), src/balance/bot.ts (one condition, step 5), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1 and its map, every other level, W3_LEVEL2 waves, balance, countScale, words, runes, cutscenes, creatures, defenders, speech, audio, the tutorial, the victory finish, save data, and the Balance Lab code. Do not change EXPERT_CEILING in src/balance/labTypes.ts: it keeps the old Stonewatch Pass numbers (100% win, 78% Anchor) as the Expert reference.

1. Make a new battlefield image: src/assets/images/map_w3_l2_stonewatch_pass_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Style: the same World 3 look as map_w3_l1_dawnbreak_terrace (2.5D top-down hand-inked illustration, sunlit alpine terraces, pale cobblestone road the same width as Dawnbreak, clouds past the cliff edges). Open buildable grass, no painted tower pads.
   Layout (positions are fractions of width and height, measured from the top left):
   - The purple rift swirls inside the arch of a ruined stone watchtower gate at the upper right (about 0.84, 0.15).
   - The road leaves the gate heading left along a cliff ledge (about y 0.20), to a tight hairpin turn on the left side (about x 0.21, y 0.33).
   - It runs back right across a wide grassy terrace (about y 0.43), to a second tight hairpin on the right side (about x 0.77, y 0.56).
   - It turns left and down through a narrow rocky gorge between two tall carved stone watchtowers (about x 0.56 to 0.66, y 0.62 to 0.67).
   - It crosses a short stone arch bridge over a misty chasm (about x 0.48, y 0.72 to 0.78).
   - It ends at the Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) at the lower center (about 0.47, 0.85).
   - The grass inside both hairpins is open and wide enough for several towers.
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) plain grass or cliff with no road, so the Rift Locks bar stays clear.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l2' at the new image. 'w3-l1' stays on the Dawnbreak image.
3. In W3_LEVEL2 (src/data/level1.ts) give the level its own map fields instead of copying W3_LEVEL1:
   - pathUv: trace the center line of the painted road from the rift gate to the Anchor platform, 18 to 26 points, so creatures walk on the road.
   - riftUv at the gate arch, campUv on the Anchor platform, wardenUv on open ground just right of the Anchor.
   - riverUv: [].
   - noBuildPolys: the cliff drops and cloud edges, the watchtower gate, both gorge walls and the two watchtowers, and the chasm under the bridge. Label each one. Towers may still go on all open grass, including inside both hairpins.
   - backdropImage: the new image.
   - description: "Wind-carved watchtowers guard the switchbacks of Stonewatch Pass. Build inside the hairpin turns to cover two roads at once while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp."
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must still snap to the road, including on the bridge and in the gorge. The existing rule stays: no trail defenders in the first quarter of the trail.
5. In src/balance/bot.ts, augmentSpotsForMrScott uses MR_SCOTT_W3_EXACT_SPOTS for both 'w3-l1' and 'w3-l2'. Those spots are Mr. Scott's tower spots on the Dawnbreak map. Change the condition so they apply to 'w3-l1' only. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Every level has its own map; no reused maps (Mr. Scott, Dec 2). Stonewatch Pass (W3-L2) map: switchbacks down the pass, two hairpins, a gorge and a bridge (S-56). EXPERT_CEILING keeps the old Stonewatch Pass numbers (100% win, 78% Anchor) as the Expert reference."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-56: Stonewatch Pass has its own switchback map; waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- World 3 Level 2 shows the new switchback map; World 3 Level 1 still shows Dawnbreak Terrace.
- Creatures walk on the painted road the whole way, from the gate to the Anchor.
- Towers cannot be placed on cliffs, the gorge walls, the watchtowers or the chasm; they can be placed inside both hairpins.
- Spike Pits snap onto the bridge and the gorge road.
- Nothing important sits under the Rift Locks bar in the bottom-left corner.
- The image is under 300 KB.
- Balance Lab: Expert ceiling still reads W3-L2, 100% win, 78% Anchor. The Lab runs W3-L2 without errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; overlay pathUv and noBuildPolys on the image at 1366 x 768 and 1093 x 614 and check the road match; force-spawn creatures and watch them walk it; try tower and trail placement on every no-build area and both hairpins; full Lab run on W3-L2 (all four difficulties, 8 rolls) to see how far the new map moves balance before S-59. Mr. Scott checks by hand: does the map look good and feel different from Level 1.

---

---

## S-62: Loadout and Intel always on screen (Chromebook at 125% zoom)

Status: tested (passed Dec 3, Test 40)
Goes with: Test 38 problem 1

Why: at 1093 x 614 the bottom bar is too wide. Loadout and Intel sit off the right edge until a student swipes the bar sideways, so most students will never find them.

PASTE INTO AI STUDIO:

```
Task S-62: keep the Loadout and Intel buttons on screen at 1093 x 614. Do only this task.

Files to change: src/App.tsx (the bottom defender bar footer only), docs/SESSION-LOG.md.
Leave alone: what every button does, the tutorial steps and data-tut names, the Loadout and Intel pop-ups, the engine, the top bar, the Rune Forge, save data.

1. Move the Loadout button out of the scrolling area. Only the defender cards scroll sideways (give that area min-w-0 and overflow-x-auto, and keep data-tut="defender-bar" on it). Loadout and Intel sit right after it with shrink-0, so they never scroll away. Give the left group min-w-0.
2. The placement hint on the right ("Tap a defender to place") shows only at xl width and up (hidden xl:flex instead of hidden lg:flex).
3. Below xl width, make the defender cards a little tighter: px-1.5 instead of px-2.5, gap-1 inside each card, gap-1.5 between cards. At xl and up they look as they do now.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-62: Loadout and Intel stay on screen on small Chromebook windows."

Done when:
- Lint and build pass.
- At 1093 x 614 on Stonewatch Pass, all six defender cards, Loadout and Intel are fully visible with Spanish captions off.
- With Spanish captions on, Loadout and Intel are still fully visible; only the defender cards scroll.
- At 1366 x 768 the bar looks as before, with the hint on the right.
- The Level 1 tutorial still spotlights the defender buttons and Intel correctly.
```

CLAUDE TESTS AFTER: tools/studio-tests/bar_check.py at both sizes, Spanish on and off; tutorial_end_check.py.

---

## S-63: Rift Anchor count stays on screen

Status: tested (passed Dec 3, Test 40)
Goes with: Test 38 problem 2

Why: at 1093 x 614 on World 2 Levels 3 to 5 the "Rift Anchor 20/20" label runs under the Rune Forge panel, so students cannot read how many lives are left.

PASTE INTO AI STUDIO:

```
Task S-63: keep the battlefield labels fully on screen. Do only this task.

File to change: src/game/CanvasBattleEngine.ts (drawWorldPill only), docs/SESSION-LOG.md.
Leave alone: everything else, including the camera, handleResize, the map data and the S-61 rule for the Rift label.

1. In drawWorldPill, after the pill width w is measured, keep the pill's center x inside the visible battlefield: no less than this.screenToWorld(0, 0).x + w / 2 + 8 and no more than this.screenToWorld(this.viewW, 0).x - w / 2 - 8. Use that x for both the pill and its text. A label that already fits does not move.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-63: battlefield labels stay inside the visible map."
3. Remind Mr. Scott to sync now (end of the S-62 and S-63 batch).

Done when:
- Lint and build pass.
- At 1093 x 614 on World 2 Levels 3, 4 and 5, the whole "Rift Anchor 20/20" label and the whole Rift label are readable.
- On World 3 Level 1 at 1366 x 768 the labels are where they were.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: screenshots of W2-L3, W2-L4, W2-L5 and W3-L1 at both sizes.

---

## S-67: Win badges for each difficulty on the level cards

Status: tested (passed, Test 41)
Goes with: Mr. Scott's choice Dec 3 (badges on today's title page instead of a world map for now; mockup Level-cards-with-wins.png)

Why: students can't see which difficulties they have beaten. A lit badge per difficulty gives a reason to replay a level on Hard or Expert. The game saves only one star score per level today, so it first needs to save wins by difficulty. This is also the first step if a painted world map is added later.

PASTE INTO AI STUDIO:

```
Task S-67: save wins by difficulty and show them on the title page level cards and difficulty buttons. Do only this task.

Files to change: src/lib/metrics.ts (StoredProgress, defaultProgress, loadProgress), src/App.tsx (the battle-finished progress update only), src/components/TitleScreen.tsx (level cards and the difficulty selector only), docs/SESSION-LOG.md, BUILD.md.
Leave alone: levelStars, levelWins, wins, losses, battles, unlock rules, the battle engine, the Balance Lab, words, Teacher Mode tools, and every other screen.

1. Save data (metrics.ts). Add to StoredProgress:
   levelDifficultyStars: Record<string, Partial<Record<DifficultyId, number>>>
   It holds the best stars for each level and difficulty the student has WON. Default {}.
   loadProgress: read it if present (keep only easy, normal, hard, expert with numbers 1 to 3). If it is missing (older saves), build it once: for every level with levelWins above 0 (or levelStars above 0), set { easy: that level's levelStars, at least 1 }. Older wins did not record a difficulty, so they count as Easy wins and nothing claims more than we know.

2. Saving a win (App.tsx, where levelStars and levelWins are updated after a battle). When res.win is true and the level is not the placement level, set levelDifficultyStars[lv.id][difficulty] to the higher of its old value and res.stars, using the difficulty the battle was played on (settings.difficulty, default 'normal'). A loss changes nothing.

3. Level cards (TitleScreen.tsx). Under the sounds line of every unlocked level card, add a row of four small badges in DIFFICULTY_ORDER, labeled E, N, H, EX. Size about 26 x 16 px, rounded, text 10 px extra bold.
   Won on that difficulty: filled in the difficulty's own color from the selector (easy emerald-400, normal cyan-400, hard amber-400, expert rose-400), dark text, a soft glow.
   Not won yet: dark fill (#151a2e), border slate-700, text slate-500.
   Each badge has a title and aria-label, for example "Hard: won, 2 stars" or "Expert: not won yet".
   Locked and Coming Soon cards show no badges. The stars at the top right stay as they are.

4. Difficulty selector (TitleScreen.tsx). Under each difficulty name, add a second small line (10 px, semibold) for the selected level: "✓ won" when levelDifficultyStars has that difficulty for the selected level, "not yet" otherwise. "✓ won" uses the difficulty's color when the button is not selected and dark text when it is selected; "not yet" is slate-500 (dark text when selected). Button sizes may grow to fit the second line; keep them in one row at 1093 x 614.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-67: wins saved by difficulty; E N H EX badges on level cards and won/not yet under the difficulty buttons." Add to the Mr. Scott's decisions list in BUILD.md: "The title page shows which difficulties each level has been won on (E N H EX badges, won/not yet on the difficulty buttons). Wins from before Dec 3 count as Easy wins. A painted world map may replace the level cards later; it would read the same save data. (Mr. Scott, Dec 3, S-67)"
```

Done when (Mr. Scott checks):
1. On the title page, levels you already beat show a green E badge; the other badges are dark.
2. Pick a level, choose Hard, win it. Back on the title page that level's H badge is lit orange and the Hard button says "✓ won".
3. Lose a level on Expert: nothing new lights.
4. Reload the page: the badges are still there.
5. Sync (end of the S-64 to S-67 batch).

CLAUDE TESTS AFTER:
- Load an older save (no levelDifficultyStars) in headless Chrome: beaten levels show only E lit; nothing else in the save changes.
- Force a win on Hard through the engine: H lights, stars saved, reload keeps it; a forced loss lights nothing.
- Screenshots at 1366 x 768 and 1093 x 614: badges fit on every card in Worlds 1 to 3, difficulty buttons stay in one row.

---

## S-66: Free Placement is in every level now: remove the leftover "unlock" wording

Status: tested (passed, Test 41)
Goes with: Mr. Scott's report Dec 3 (World 3 Level 1 results screen says "Free Placement unlocked for World 3"); Test 40 problem 1 and 2

Why: Free Placement now works in every level, but World 3 Level 1 still tells students they just earned it (results screen, level card, opening scene, defeat tip), and World 2 Level 5 promises it as a reward. Students who placed towers freely since World 1 will be confused. Also, at 1366 x 768 with Spanish captions on, the placement hint pushes the newest defender card partly off the bar.

PASTE INTO AI STUDIO:

```
Task S-66: Free Placement is in every level now. Remove the leftover wording that calls it a World 3 unlock, and fix one bottom bar spacing case. Do only this task.

Files to change: src/data/level1.ts (the lines below only), src/data/ellSpanish.ts (the w3-l01-open-v1-2 captions only), src/App.tsx (the placement hint class only), docs/SESSION-LOG.md.
Leave alone: freePlacement flags and placement code, every word list, waves, balance, cutscene images, audio files, and everything else.

1. src/data/level1.ts:
   a. W2_LEVEL5.rewardSummary: change 'World 3: The Silver Spires + Free Placement unlock' to 'World 3: The Silver Spires Unlocked'.
   b. W3_LEVEL1.headline: change 'Free Placement at Dawnbreak Terrace' to 'Hold Dawnbreak Terrace'.
   c. W3_LEVEL1.rewardSummary: change 'Free Placement unlocked for World 3' to 'Stonewatch Pass road opens ahead'.
   d. W3-L1 opening cutscene, beat 'w3-l01-open-v1-2':
      voiceText becomes 'Watch for silent e in the Rune Forge. It makes the vowel say its long name. Lock in long a and long i to seal Dawnbreak Terrace.'
      captions become ['Watch for silent e in the Rune Forge.', 'Master silent-e long vowels (a_e and i_e) to seal Dawnbreak Terrace.']
      voiceStyle becomes 'Encouraging, energetic mentor.'
   e. W3-L1 defeat cutscene: in its voiceText, change 'With Free Placement, cluster a Frost Totem' to 'Cluster a Frost Totem'. Captions stay.
   f. WORLDS.w3.subtitle: remove ' · Free Placement' from the end, so it reads 'Silent-E Long Vowels (a_e, i_e, o_e, u_e, e_e)'.
   If any of these lines has a cached voice clip, delete only that clip's manifest entry so the new text is read instead. This is a correction of wrong text; it does not lift the cutscene pause.

2. src/data/ellSpanish.ts, key 'w3-l01-open-v1-2': the captions become
   ['Busca la e muda en la Forja de Runas.', 'Domina las vocales largas con e muda ("a_e" e "i_e") para sellar la Terraza del Alba.']

3. src/App.tsx, the placement hint at the right of the bottom bar ("Tap a defender to place"): when Spanish captions are on, show it only at 2xl width and up ('hidden 2xl:flex'); when they are off, keep 'hidden xl:flex' as now.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-66: removed leftover Free Placement unlock wording; Spanish bar fits at 1366."
```

Done when (Mr. Scott checks):
1. Win World 3 Level 1 (or check the level card on the World 3 map): no line says Free Placement was unlocked; the results screen says "Stonewatch Pass road opens ahead".
2. The World 2 Level 5 results screen says "World 3: The Silver Spires Unlocked".
3. At a normal laptop size with Spanish captions on, every defender card in Stonewatch Pass shows in full beside Loadout and Intel.

CLAUDE TESTS AFTER:
- grep the Studio data for "Free Placement unlock" and "You earned Free Placement": none left.
- tools/studio-tests (Test 40 script s62_63.py): at 1366 x 768 Spanish, the defender bar no longer scrolls.

---

## S-64: Teach the game two new silent e sounds (u_e and e_e)

Status: tested (passed, Test 41; Azure ju gap fixed in S-68)
Goes with: CHECKLIST "W3-L3 Skyreach Bridge"; DESIGN.md "World 3 Level 3"

Why: Skyreach Bridge teaches long u (cube, rule) and long e (these, theme) with silent e. The game only knows silent e for a, i and o. Today a long e word like "theme" would be checked as if any vowel were fine, "them" would not be caught as the dropped-e mistake, and "use" would be blended letter by letter. Long u also has two sounds: /yoo/ in cube and /oo/ in rule, so each word needs to play its own vowel sound. This prompt changes code only. The words, clips and level come in S-65.

PASTE INTO AI STUDIO:

```
Task S-64: teach the game silent e long u (u_e, two sounds) and silent e long e (e_e). Code only. Do only this task.

Files to change: src/lib/speech.ts, src/lib/audio.ts, src/data/level1.ts (the WordEntry and PatternRule types and PATTERN_RULES only), src/components/RuneForgePanel.tsx, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, the engine, the Balance Lab, src/data/placement.ts, audio files, save data, every existing pattern rule and Spanish tip.

1. New optional field on WordEntry: vowelSound?: string. It names the sound clip the word's vowel tile plays. When it is missing, the vowel tile plays the word's pattern, exactly as today. Only long u words that say /oo/ will set it, to 'u_e_oo'.

2. New optional field on PatternRule: sound?: string, the sound clip the rule card plays for "/sound/ as in key word". When it is missing, use shortLabel as today.

3. PATTERN_RULES: add three entries.
   u_e:    label 'Long u (u_e)', shortLabel 'u_e', show '/ū/', word 'cube', ruleAudioId 'rule.magice.v1', ruleLine 'When a silent e sits at the end, it makes the vowel say its long name.'
   u_e_oo: label 'Long u (u_e)', shortLabel 'u_e', sound 'u_e_oo', show '/oo/', word 'rule', ruleAudioId 'rule.magice.uoo.v1', ruleLine 'With a silent e at the end, u can also say oo, like in rule.'
   e_e:    label 'Long e (e_e)', shortLabel 'e_e', show '/ē/', word 'these', ruleAudioId 'rule.magice.v1', ruleLine 'When a silent e sits at the end, it makes the vowel say its long name.'
   (The clips snd:u_e, snd:u_e_oo, snd:e_e, the key words and rule.magice.uoo.v1 arrive in S-65. Until then the game falls back to the computer voice for them. That is expected.)

4. Silent e now includes e. Change /^[aiou]_e$/ to /^[aeiou]_e$/ in all three places in SoundRuleModal.tsx and in RuneForgePanel.tsx.

5. Rule card and tiles use the word's own vowel sound.
   a. RuneForgePanel.tsx: add vowelSound?: string to the ruleModal state, set it from cur.vowelSound in openRuleForCurrent, and pass it to SoundRuleModal as a new prop.
   b. SoundRuleModal.tsx: rule = getPatternRule(vowelSound || pattern). The Spanish tip still uses pattern. The "/sound/ as in" step plays rule.sound || patternDisplay. In the sound-by-sound blend and on the tiles, the target tile plays vowelSound || pattern.
   c. RuneForgePanel.tsx word tiles: the target tile and the silent e tile play cur.vowelSound || curPat.

6. Slow blend (src/lib/audio.ts speakWordSlow):
   a. Add an optional fourth argument vowelSound?: string. RuneForgePanel passes cur.vowelSound.
   b. Treat a word as silent e when it has 3 or more parts (today 4 or more, so "use" was missed), the last part is e, the part two from the end is a, e, i, o or u (today a, i, o or u), and the part before the e is a consonant.
   c. The vowel tile plays vowelSound when given, otherwise `${vowel}_e` as today.
   d. In phonemeFallbackText add e_e: 'ee', u_e_oo: 'oo', and change u_e to 'you'.

7. Speech checking (src/lib/speech.ts). Use this pattern for a silent e word in all three places (inferWordPatterns, shortVowel, isVceTarget):
   /^[bcdfghjklmnpqrstvwxyz]*([aeiou])[bcdfghjklmnpqstvxz]e$/
   Changes from today: zero starting consonants are allowed (use), e counts as a silent e vowel (theme, these), and r, w and y never count as the consonant right before the final e (here and were are not silent e words). r, w and y still count as starting consonants (ride, rope, rule). In isVceTarget the vowel group can stay without parentheses.
   a. LONG_VCE: add e: 'i'. Keep u: 'u' (both /yoo/ and /oo/ have the vowel u).
   b. DEFAULT_PATTERN_FLOOR (the table with u_e): add e_e: { base: 52, min: 28, forbiddenSwaps: ['ɛ', 'ɪ', 'æ', 'eɪ', 'aɪ', 'ɑ', 'ʌ', 'oʊ'] }.
   c. Add 'e_e' to the vowel pattern list ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e'] in scoreAzureWord.
   d. acceptsWord (pin and pen support): skip a vowel that is part of a silent e word, so theme never also accepts "thime".
   e. The dropped silent e catch now also covers e: "them" heard for "theme" is a miss unless the long e scores 84 or more (74 with grace), the same numbers as a, i, o and u.

8. Lock color: in BattleHUD.tsx VOWEL_LOCK_STYLES add e_e: LOCK_STYLE_PALETTE[0].

9. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as o_e:
   u_e: label 'Long u (u_e)', soundTile 'u_e', anchor 'cube', contrast 'cub', contrastPattern 'u', tip 'Let the silent e make the u say its long name, "you", or "oo" like in rule. Round your lips.', swapHint 'Say "you" or "oo" instead of the short "u" in cub.'
   e_e: label 'Long e (e_e)', soundTile 'e_e', anchor 'theme', contrast 'them', contrastPattern 'e', tip 'Let the silent e make the e say its long name, "ee". Smile as you say it.', swapHint 'Stretch the vowel into "ee" instead of the short "e" in them.'

10. Spanish (ellSpanish.ts), same shape as o_e:
   u_e: labelEs 'Vocal larga "u_e" (e muda)'
        tipEs 'La "e" al final es muda. La "u" dice su nombre en inglés, "iu", como en "cube", o dice "u", como en "rule".'
        bridgeEs 'Compara "cub" (u corta) con "cube" (u larga). Practica con "cute", "tube" y "rule".'
   e_e: labelEs 'Vocal larga "e_e" (e muda)'
        tipEs 'La "e" al final es muda y hace que la primera "e" diga su nombre en inglés: "i", como la "i" de "sí".'
        bridgeEs 'Compara "them" (e corta) con "theme" (e larga). Practica con "these" y "theme".'

11. Must keep working: every a_e, i_e and o_e word in World 3 Levels 1 and 2 plays, blends and is checked exactly as before; short vowel words in Worlds 1 and 2 are checked exactly as before; tap mode, Spanish supports, voice fits, rift locks and saved progress.

12. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-64: silent e long u (two sounds) and long e added to speech checking, rule cards and blends." In BUILD.md section 4 C, change the Silent-E line to cover a_e, i_e, o_e, u_e and e_e (long e is IPA i), and say that long u may be /ju/ or /u/ and each word names its sound with vowelSound. Add to the Mr. Scott's decisions list: "Silent e long u has two sounds, /yoo/ (cube) and /oo/ (rule); each u_e word that says /oo/ sets vowelSound 'u_e_oo' so its tiles, blend and rule card play /oo/. Silent e long e (e_e) is checked like the other silent e vowels. (Claude, Dec 3, S-64)"
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play World 3 Level 1 for a minute: tap a word's tiles and the Slow button; a_e and i_e words sound and blend the same as before.
3. Miss an a_e word on purpose: the rule card looks and sounds the same as before.

CLAUDE TESTS AFTER:
- Diff touches only the listed files.
- A small script feeds scoreAzureWord made-up Azure results: "theme" read with i passes, "theme" heard as "them" with a weak long e misses, "cube" with j then u passes, "tube" with u passes, "cub" for "cube" misses; World 1 and World 3 Level 1 words score exactly as on the old build (same results on a fixed set of saved Azure results in tools/studio-tests/mic-fixtures).
- shortVowel and inferWordPatterns give e_e for these, theme, zede; u_e for use; nothing new for here, were, the.
- Slow blend splits "use" as u, s with the e silent.

---

## S-65: Skyreach Bridge words and clips (World 3 Level 3, u_e and e_e)

Status: tested (passed, Test 41; cub for cube gap fixed in S-68)
Goes with: CHECKLIST "W3-L3 Skyreach Bridge"; DESIGN.md "World 3 Level 3"

Why: the word list for World 3 Level 3. Claude chose and checked it (word_check.py: 0 flags). This prompt adds the words, 47 new clips and the level. The level borrows the Stonewatch Pass map, waves and creatures for now so the words can be heard and played; its own map (S-68), the Fire Foam Tower, the Rime Hound and the Spire Wyvern come in the next prompts, before any student reaches it.

PASTE INTO AI STUDIO:

```
Task S-65: add World 3 Level 3, "Skyreach Bridge", with the silent e long u (u_e) and long e (e_e) words below. Do only this task. S-64 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (one rule clip), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L3_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). vowelSound is set only where shown. Mark cognate: true on cube, mule, fuse, use, tube, dune and theme.
   cube  u_e [c,u,b,e]  1 [cub, cab]    cubo
   cute  u_e [c,u,t,e]  1 [cut, cat]    lindo
   mule  u_e [m,u,l,e]  1 [mull, made]  mula
   mute  u_e [m,u,t,e]  1 [mutt, mat]   silenciar
   fuse  u_e [f,u,s,e]  1 [fuzz, fan]   fusible
   fume  u_e [f,u,m,e]  1 [fum, fin]    humo
   use   u_e [u,s,e]    0 [up, yes]     usar
   tube  u_e [t,u,b,e]  1 [tub, tab]    tubo      vowelSound 'u_e_oo'
   tune  u_e [t,u,n,e]  1 [tone, tan]   melodía   vowelSound 'u_e_oo'
   dune  u_e [d,u,n,e]  1 [den, dime]   duna      vowelSound 'u_e_oo'
   rude  u_e [r,u,d,e]  1 [rod, ride]   grosero   vowelSound 'u_e_oo'
   rule  u_e [r,u,l,e]  1 [role, rail]  regla     vowelSound 'u_e_oo'
   dude  u_e [d,u,d,e]  1 [dud, dig]    tipo      vowelSound 'u_e_oo'
   these e_e [th,e,s,e] 1 [those, this] estos
   theme e_e [th,e,m,e] 1 [them, thin]  tema
   Then add these six review words by copying their entries exactly from W3_L1_REAL_WORDS and W3_L2_REAL_WORDS (same options and Spanish): cake, bike, gate, time (a_e and i_e), hope, stone (o_e).
   Add W3_L3_RUNES (kind rune, azureRef = the rune itself):
   pume u_e [p,u,m,e] 1 [pum, pime]
   vune u_e [v,u,n,e] 1 [vun, vane]
   hube u_e [h,u,b,e] 1 [hub, hike]
   rupe u_e [r,u,p,e] 1 [rup, ripe]  vowelSound 'u_e_oo'
   zede e_e [z,e,d,e] 1 [zed, zade]
   kete e_e [k,e,t,e] 1 [ket, kite]
   vede e_e [v,e,d,e] 1 [ved, vade]
   zeme e_e [z,e,m,e] 1 [zem, zome]
   tepe e_e [t,e,p,e] 1 [tep, tape]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all 47 there). The list:
   Words: cube, cute, mule, mute, fuse, fume, tube, tune, dune, rude, rule, dude, these, theme.
   Choices: mull, mutt, fuzz, yes, tone, role, dud, those.
   Runes: pume, vune, hube, rupe, zede, kete, vede, zeme, tepe.
   Rune choices: pum, pime, vun, vane, hub, ripe, zed, zade, ket, ved, vade, zome, tep.
   Sounds: snd:u_e (/ju/ as in cube), snd:u_e_oo (/u/ as in rule), snd:e_e (/i/ as in these). Pure sounds with no schwa, made the same way as snd:o_e (BUILD.md section 5).
   "use" already has a clip; keep it. Keep every existing clip exactly as it is.
   Watch these: cube, cute, mule, mute, fuse, fume and use start the vowel with a y sound (/kjub/); tube, tune, dune, rude, rule, dude and rupe do not (/tub/, not /tjub/). "these" starts with the buzzing th (/ð/); "theme" with the quiet th (/θ/).

3. One rule clip in the ui manifest, same voice and style as rule.magice.v1: rule.magice.uoo.v1, saying "With a silent e at the end, u can also say oo, like in rule."

4. Level. Add W3_LEVEL3 by copying W3_LEVEL2, then change only these:
   id 'w3-l3', num 3, name 'Skyreach Bridge'
   headline 'Cross Skyreach Bridge'
   description 'Rope bridges swing between three stone spires above the clouds. Hold the crossing while you master silent-e long u (u_e) and long e (e_e).'
   wordsSummary 'silent-e long u (u_e) and long e (e_e), with a_e, i_e and o_e review, plus runes'
   rewardSummary 'Long u and long e sealed'
   vowels ['u_e', 'e_e'] (the six review words have no lock)
   runeRate 0.30
   realWords W3_L3_REAL_WORDS, runes W3_L3_RUNES
   Keep the W3-L2 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them.
   Cutscenes: reuse W3-L2's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Skyreach Bridge. Master silent-e long u (u_e) and long e (e_e) to cross the spires."
     victory: "Skyreach Bridge is sealed. Long u and long e mastered."
     defeat: "The rift creatures took the bridge. Regroup and try again."
   Spanish for those three lines:
     "Puente del Alcance Celeste. Domina la u larga ("u_e") y la e larga ("e_e") con e muda para cruzar las agujas."
     "El Puente del Alcance Celeste está sellado. Dominaste la u larga y la e larga."
     "Las criaturas del rift tomaron el puente. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL2.nextLevelId = 'w3-l3'. Add 'w3-l3' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e, u_e, e_e) · Free Placement'. In MAP_URLS set 'w3-l3' to the W3-L2 map image for now.
   W3-L3 opens on the world map only after W3-L2 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 and 2 play exactly as before.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the 15 u_e and e_e words and the 9 runes, plus these swaps that must miss: cub for cube, cut for cute, tub for tube, them for theme, zed for zede. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-65: World 3 Level 3, Skyreach Bridge words (u_e, e_e)". Update docs/DESIGN.md with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 3 (Skyreach Bridge) teaches silent-e long u (u_e, both /yoo/ and /oo/) and long e (e_e) as its two locks, with a_e, i_e and o_e review words that have no lock. Its word list is Claude's and must not change without Claude. It borrows the Stonewatch Pass map until its own map is built. (Dec 3)"

8. Sync now (this prompt adds audio).
```

Done when (Mr. Scott checks):
1. Teacher Mode, Unlock All Levels. Skyreach Bridge shows on the World 3 map after Stonewatch Pass.
2. In the level, the Forge shows two locks: u_e and e_e.
3. Tap the speaker on cube, tube, rule, these and the rune zede. cube says "kyoob", tube says "toob" (no y), these says "theez", zede says "zeed".
4. Tap the tiles of rule: the u tile says "oo". Tap the tiles of cube: the u tile says "you". Try the Slow button on use.
5. Miss "rule" on purpose: the card says the oo rule with key word rule. Miss "cube" on purpose: the card says long u, as in cube.
6. Spanish on: a word shows its Spanish meaning.
7. Synced to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L3 matches this list word for word (tools/studio-tests/w3l3_list.py).
- Every W3-L3 word and choice has a clip; snd:u_e, snd:u_e_oo, snd:e_e and rule.magice.uoo.v1 exist; check:audio passes.
- Play the level headless at both sizes; tiles and the rule card call the right sound keys.
- Read the Azure benchmark results in the Studio session log.
- Next prompts: Skyreach Bridge map (S-69, Sync now), Fire Foam Tower, Rime Hound and Spire Wyvern, then waves and balance on the robot.

---

---

## S-106: Teach the game soft c, soft g, three-letter blends, long vowels with no e and the other start blends

Status: tested (Test 56, Studio 11e7dcc: patterns, speech and Spanish match; follow-ups S-115, S-116, S-117)
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; S-107 comes right after

Why: The Silver Crown (World 3 Level 5) locks four patterns the game has never taught: soft c (ice, fence), soft g (page, edge), three-letter blends (strike, scrape, throne) and long vowels with no silent e (kind, old, most). The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught with no lock. The game has rule cards, sounds and speech checks for none of them. Today a student who says "ike" for "ice" or "tring" for "string" would pass. This prompt changes code only. The words, clips and level come in S-107. Nothing a student sees in an existing level changes.

PASTE INTO AI STUDIO:

```
Task S-106: teach the game soft c, soft g, three-letter blends, long vowels with no silent e, and the other start blends. Code only. Do only this task. S-101 and S-103 must already be built.

Files to change: src/data/level1.ts (PATTERN_RULES only), src/lib/speech.ts, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/audio.ts, the battle engine, src/balance/, src/data/placement.ts, audio files, save data, every existing pattern rule, Spanish tip and speech rule.

1. PATTERN_RULES: add these entries with exactly this text. (The four rule clips named here arrive in S-107. Until then the game falls back to the computer voice for them. That is expected.)
   soft_c: label 'Soft c', shortLabel 'c', sound 's', show '/s/', word 'ice', ruleAudioId 'rule.softc.v1', ruleLine 'When c comes before e, i or y, it says s, like in ice and fence.'
   soft_g: label 'Soft g and dge', shortLabel 'g', sound 'j', show '/j/', word 'page', ruleAudioId 'rule.softg.v1', ruleLine 'When g comes before e, it often says j, like in page. After a short vowel, dge says j, like in edge.'
   blend3: label 'Three-letter blend', shortLabel 'str', show '/str/', word 'strike', ruleAudioId 'rule.blend3.v1', ruleLine 'Three consonants slide together at the start, and you hear all three sounds.'
   long_closed: label 'Long vowel, no silent e', shortLabel 'i o', show '/ī/ /ō/', word 'kind', ruleAudioId 'rule.longclosed.v1', ruleLine 'Before ld, nd, st and lt, the vowels i and o often say their names, like in kind and old.'
   Start blends, one entry each, same shape and same ruleAudioId ('rule.blend.v2') and ruleLine as the existing bl entry: br (word 'brave', show '/br/'), cr ('crab', '/kr/'), dr ('drip', '/dr/'), tr ('trip', '/tr/'), pr ('print', '/pr/'), gl ('glad', '/gl/'), pl ('plan', '/pl/'), sl ('slip', '/sl/'), sm ('smell', '/sm/'), sn ('snap', '/sn/'), sw ('swim', '/sw/'), sk ('skip', '/sk/'), sc ('scan', '/sk/'), fl ('flag', '/fl/'), tw ('twin', '/tw/'). label is 'xx blend' and shortLabel is the two letters, as for bl. The key sk means the start blend, as it does in inferWordPatterns today. Do not touch sk_end.
   A word whose soft c or soft g sits in a tile sets vowelSound to s or j (S-64 sends vowelSound to the rule card and to the target tile). A long vowel word with no silent e sets vowelSound to i_e (long i) or o_e (long o). Nothing else is needed for that.

2. Speech checking (src/lib/speech.ts). Change nothing that exists today.
   a. inferWordPatterns, for the target word t: soft_c when t has c followed by e, i or y. soft_g when t ends in dge, or in ge after a vowel or n. blend3 when t starts with str, spr, scr, spl, thr, shr or squ. Add tw to the start blend list. Do not infer long_closed (it comes only from a word's own pattern), because lost and cost are short.
   b. DEFAULT_PATTERN_FLOOR: add
      soft_c: { base: 50, min: 28, forbiddenSwaps: ['k'] },
      soft_g: { base: 50, min: 28, forbiddenSwaps: ['g'] },
      blend3: { base: 42, min: 24, forbiddenSwaps: [] },
      long_closed: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'ɑ', 'ɔ', 'ʌ', 'ɛ', 'æ'] },
      br, cr, dr, tr and pr: { base: 42, min: 26, forbiddenSwaps: ['w'] }, and gl, pl, sl, sm, sn, sw, sk, sc, fl and tw: { base: 42, min: 26, forbiddenSwaps: [] }.
   c. Soft c and soft g check. In scoreAzureWord, in the consonant loop that holds the sh, ch, th, wh, ck and final ng or nk branches, add one more branch right after them, modeled on the ck branch (same getDigraphProfile lookup, same grace handling, same observedDigraph and digraphDetail fields).
      It runs for the c in ce, ci and cy (expected /s/) and for the g in ge and the dg in dge (expected /dʒ/). swapped = the top heard phoneme for a soft c is k, or for a soft g is g, and it is not in the profile's allowedHeard.
      baseFloor = the profile's targetFloor, or 40 with grace, or 52. swapFloor = 66 with grace, or 70. A miss (digraphSwapMiss true) when the score is under baseFloor, or when swapped and under swapFloor.
      Result: "ike" for "ice", "kake" for "cake"-style hard swaps and "gage" for "page" now miss.
      If Azure does not give you the phoneme you need for a soft c or soft g, say so in the session log and leave the branch in place.
   d. Three-letter blends and the other start blends use the ordinary per-sound scoring plus the S-103 start-blend rules. A reading that drops the first letter of a three-letter blend (trike for strike, sing for string) must miss. Do not change the S-103 numbers; check this in step 5.
   e. long_closed uses the ordinary vowel check with its floor. "kin" for "kind" and "cot" for "cold" are caught by the final consonant and the vowel.

3. Lock colors: in BattleHUD.tsx VOWEL_LOCK_STYLES add soft_c: LOCK_STYLE_PALETTE[1], soft_g: LOCK_STYLE_PALETTE[3], blend3: LOCK_STYLE_PALETTE[0], long_closed: LOCK_STYLE_PALETTE[2].

4. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as nd:
   soft_c: label 'Soft c Sound', soundTile 'ce', anchor 'face', contrast 'fake', contrastPattern 'k', tip 'Say the s sound. A c before e, i or y does not say k.', swapHint 'Hiss the s of sun, so face does not turn into fake.'
   soft_g: label 'Soft g Sound', soundTile 'ge', anchor 'huge', contrast 'hug', contrastPattern 'g', tip 'Say the j sound of jump. A g before e does not say g.', swapHint 'Finish with the j of jump, so huge does not turn into hug.'
   blend3: label 'Three-Letter Blend', soundTile 'str', anchor 'string', contrast 'sting', contrastPattern 'r', tip 'Say all three sounds with no vowel between them: s, t, r.', swapHint 'Keep the r in there, so string does not turn into sting.'
   long_closed: label 'Long Vowel, No e', soundTile 'i', anchor 'kind', contrast 'kin', contrastPattern 'd', tip 'The vowel says its name. Finish with the n and the d.', swapHint 'Say the name of the vowel and finish the d, so kind does not turn into kin.'

5. Spanish (ellSpanish.ts), same shape as nd:
   soft_c: labelEs 'Sonido de la "c" suave'
        tipEs 'Cuando la "c" está antes de "e", "i" o "y", suena como "s". No suena como "k".'
        bridgeEs 'Es la misma "c" de "cena" y "cine" en Latinoamérica: suena como "s". En "ice" y "face" suena igual.'
   soft_g: labelEs 'Sonido de la "g" suave y "dge"'
        tipEs 'Cuando la "g" está antes de "e", suena como la "j" de "jump". Las letras "dge" también suenan así.'
        bridgeEs 'Cuidado: en español "ge" suena como en "gente". En inglés "ge" suena como la "ch" con voz, como en "page" y "edge".'
   blend3: labelEs 'Combinación inicial de tres letras'
        tipEs 'Junta las tres consonantes sin vocales entre ellas. No agregues una "e" al principio.'
        bridgeEs 'Di "strike", no "estrike". Lo mismo con "spring", "scratch" y "throne".'
   long_closed: labelEs 'Vocal larga sin "e" final'
        tipEs 'A veces la vocal dice su nombre aunque no haya una "e" al final, como en "kind", "old" y "most".'
        bridgeEs 'Pasa con "i" antes de "nd" y "ld", y con "o" antes de "ld", "st" y "lt".'
   Each new start blend (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw): labelEs 'Combinación inicial "xx"' (xx is the two letters), tipEs 'Di las dos consonantes juntas, sin una vocal entre ellas.', bridgeEs 'No agregues una "e" antes de la palabra: di "sm", no "esm".' (Use the word from step 1 in the bridgeEs, for example "smell".)

6. Must keep working: speech checking for every sh, ch, th, wh, ck, blend, short vowel, silent e, ng, nk and tch word that exists today (same scores as before on the saved Azure results in tools/studio-tests/mic-fixtures), tap mode, Spanish supports, voice fits, rift locks, saved progress, the Balance Lab and Builder Mode. World 1, World 2 and World 3 Levels 1 to 4 play exactly as before.

7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-106: soft c, soft g, three-letter blends, long vowels with no e and the other start blends added to rule cards, speech checking, voice checks and Spanish tips." In BUILD.md section 4 C add a line for the new patterns (soft c and soft g are checked for the k and g swap; three-letter blends use ordinary scoring plus the S-103 start-blend rules; long_closed is never inferred, only set by a word's own pattern). Add to Mr. Scott's decisions list: "Soft c, soft g, three-letter blends and long vowels with no silent e are taught in World 3 Level 5 (The Silver Crown). A soft c word sets vowelSound to s and a soft g word sets it to j; a long vowel with no e sets it to i_e or o_e. The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught there with no lock. (Claude, Dec 6, S-106)"
```

CLAUDE TESTS AFTER:
- Lint and build pass; the saved mic fixtures score the same as before (tools/studio-tests/mic-fixtures, s101_speech.mts style replay).
- The new keys exist in PATTERN_RULES, VOWEL_LOCK_STYLES, DEFAULT_PATTERN_FLOOR and the Spanish file; inferWordPatterns gives soft_c for face and ice, soft_g for page and edge, blend3 for strike, and nothing new for lost, cost, cube or cape.
- Every existing level plays as before (golden plans and word_check unchanged).

---

## S-107: The Silver Crown words and clips (World 3 Level 5, soft c and g, three-letter blends, long vowels with no e)

Status: tested (Test 56, Studio e34f25e: list and clips match; follow-ups S-115, S-116, S-117)
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; DESIGN.md "World 3 Level 5". Sync now.

Why: the word list for World 3 Level 5. Claude chose and checked it (tools/studio-tests/w3l5_list.py: 0 flags in word_check.py, planned-level mode, choices included). Locks: soft c, soft g, three-letter blends and long vowels with no silent e. The other start blends (br dr gl sm fl and the rest) show up with no lock: five review words carry them, and place, price, space, twice, slice, bridge, plunge, troll and stage use them inside the locked words. Each tap choice is a near miss: the hard sound for a soft one (face: fake), the word without its first blend letter (strong: song), or the short vowel for a long one (kind: kin). The level borrows the Skyreach Bridge map, waves and creatures for now so the words can be heard and played. Its own map, the Flak Cannon, the Storm Hawk and the Ice Gargoyle come in later prompts, before any student reaches it. Battle orders start in this level, but they wait for the Lab rule that counts them as reads; this prompt adds none. The 199 new clips make this a big sync.

PASTE INTO AI STUDIO:

```
Task S-107: add World 3 Level 5, "The Silver Crown", with soft c, soft g, three-letter blends and long vowels with no silent e. Do only this task. S-106 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (four rule clips), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L5_REAL_WORDS and W3_L5_RUNES exactly as listed, one entry each: word, pattern, tiles, targetTileIdx, options, es. Each row reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish, and vowelSound 'xx' where shown (set vowelSound to that value). Mark cognate: true on chance, space, dance, prince, page and globe. The pattern keys br, dr, gl, sm and fl on the last five rows are review only: they are not locks.
   since    soft_c       [s,i,n,ce]             3 [sink, sing]  desde que o puesto que   vowelSound 's'
   place    soft_c       [pl,a,c,e]             2 [plate, plan]  lugar   vowelSound 's'
   face     soft_c       [f,a,c,e]              2 [fake, fate]  cara   vowelSound 's'
   nice     soft_c       [n,i,c,e]              2 [nick, nine]  agradable   vowelSound 's'
   chance   soft_c       [ch,a,n,ce]            3 [chant, chin]  oportunidad   vowelSound 's'
   price    soft_c       [pr,i,c,e]             2 [prim, prize]  precio   vowelSound 's'
   space    soft_c       [sp,a,c,e]             2 [spade, spat]  espacio   vowelSound 's'
   race     soft_c       [r,a,c,e]              2 [rack, rate]  carrera   vowelSound 's'
   ice      soft_c       [i,c,e]                1 [it, ill]  hielo   vowelSound 's'
   dance    soft_c       [d,a,n,ce]             3 [dank, dash]  bailar   vowelSound 's'
   twice    soft_c       [tw,i,c,e]             2 [twig, twine]  dos veces   vowelSound 's'
   prince   soft_c       [pr,i,n,ce]            3 [prink, print]  príncipe   vowelSound 's'
   slice    soft_c       [sl,i,c,e]             2 [slick, slide]  rebanada   vowelSound 's'
   fence    soft_c       [f,e,n,ce]             3 [fend, fell]  cerca   vowelSound 's'
   age      soft_g       [a,g,e]                1 [ag, ate]  edad   vowelSound 'j'
   page     soft_g       [p,a,g,e]              2 [pag, pale]  página   vowelSound 'j'
   stage    soft_g       [st,a,g,e]             2 [stag, state]  escenario   vowelSound 'j'
   huge     soft_g       [h,u,g,e]              2 [hug, hut]  enorme   vowelSound 'j'
   judge    soft_g       [j,u,dge]              2 [jug, jut]  juez o juzgar   vowelSound 'j'
   bridge   soft_g       [br,i,dge]             2 [brig, brick]  puente   vowelSound 'j'
   edge     soft_g       [e,dge]                1 [egg, end]  borde   vowelSound 'j'
   cage     soft_g       [c,a,g,e]              2 [cag, cake]  jaula   vowelSound 'j'
   ridge    soft_g       [r,i,dge]              2 [rig, rim]  cresta   vowelSound 'j'
   badge    soft_g       [b,a,dge]              2 [bag, bat]  insignia   vowelSound 'j'
   ledge    soft_g       [l,e,dge]              2 [leg, led]  saliente o repisa   vowelSound 'j'
   wedge    soft_g       [w,e,dge]              2 [web, wet]  cuña   vowelSound 'j'
   plunge   soft_g       [pl,u,n,ge]            3 [plug, plum]  zambullirse   vowelSound 'j'
   strong   blend3       [str,o,ng]             0 [strung, song]  fuerte
   spring   blend3       [spr,i,ng]             0 [sprang, sing]  primavera o resorte
   strike   blend3       [str,i,k,e]            0 [stick, stride]  golpear o huelga
   split    blend3       [spl,i,t]              0 [spit, slit]  dividir o partir
   string   blend3       [str,i,ng]             0 [sting, strung]  cuerda o hilo
   strap    blend3       [str,a,p]              0 [trap, strip]  correa
   stretch  blend3       [str,e,tch]            0 [sketch, stitch]  estirar
   stroke   blend3       [str,o,k,e]            0 [stoke, stock]  caricia o trazo
   scratch  blend3       [scr,a,tch]            0 [scrap, catch]  rasguñar o rascar
   throne   blend3       [thr,o,n,e]            0 [thorn, throw]  trono
   splash   blend3       [spl,a,sh]             0 [slash, spat]  salpicar o chapoteo
   shrink   blend3       [shr,i,nk]             0 [shrunk, sink]  encoger
   stripe   blend3       [str,i,p,e]            0 [strip, stride]  raya
   scrape   blend3       [scr,a,p,e]            0 [scrap, strap]  raspar
   most     long_closed  [m,o,st]               1 [mist, must]  la mayoría   vowelSound 'o_e'
   find     long_closed  [f,i,nd]               1 [fin, fund]  encontrar   vowelSound 'i_e'
   old      long_closed  [o,ld]                 0 [odd, ill]  viejo   vowelSound 'o_e'
   told     long_closed  [t,o,ld]               1 [tell, toll]  dijo o contó   vowelSound 'o_e'
   kind     long_closed  [k,i,nd]               1 [kin, kid]  amable   vowelSound 'i_e'
   post     long_closed  [p,o,st]               1 [pot, past]  poste o publicar   vowelSound 'o_e'
   mind     long_closed  [m,i,nd]               1 [mint, mild]  mente   vowelSound 'i_e'
   child    long_closed  [ch,i,ld]              1 [chill, chip]  niño o niña   vowelSound 'i_e'
   hold     long_closed  [h,o,ld]               1 [hole, held]  sostener   vowelSound 'o_e'
   gold     long_closed  [g,o,ld]               1 [goat, golf]  oro   vowelSound 'o_e'
   cold     long_closed  [c,o,ld]               1 [cot, coal]  frío   vowelSound 'o_e'
   wild     long_closed  [w,i,ld]               1 [will, wind]  salvaje   vowelSound 'i_e'
   bolt     long_closed  [b,o,lt]               1 [belt, boat]  perno o rayo   vowelSound 'o_e'
   troll    long_closed  [tr,o,ll]              1 [trill, drill]  trol   vowelSound 'o_e'
   brave    br           [br,a,v,e]             0 [brag, crave]  valiente
   drive    dr           [dr,i,v,e]             0 [drip, dive]  conducir
   globe    gl           [gl,o,b,e]             0 [glob, glove]  globo terráqueo
   smile    sm           [sm,i,l,e]             0 [smell, mile]  sonreír o sonrisa
   flame    fl           [fl,a,m,e]             0 [flap, blame]  llama
   Runes (kind rune, azureRef = the rune itself), same row shape without Spanish:
   drence   soft_c       [dr,e,n,ce]            3 [drent, drend]   vowelSound 's'
   rence    soft_c       [r,e,n,ce]             3 [renk, rend]   vowelSound 's'
   brence   soft_c       [br,e,n,ce]            3 [brenk, brend]   vowelSound 's'
   prace    soft_c       [pr,a,c,e]             2 [prack, prake]   vowelSound 's'
   thace    soft_c       [th,a,c,e]             2 [thack, thate]   vowelSound 's'
   plince   soft_c       [pl,i,n,ce]            3 [plink, plind]   vowelSound 's'
   slince   soft_c       [sl,i,n,ce]            3 [slink, slind]   vowelSound 's'
   dadge    soft_g       [d,a,dge]              2 [dag, dab]   vowelSound 'j'
   clidge   soft_g       [cl,i,dge]             2 [clig, clib]   vowelSound 'j'
   tradge   soft_g       [tr,a,dge]             2 [trag, trat]   vowelSound 'j'
   smodge   soft_g       [sm,o,dge]             2 [smog, smod]   vowelSound 'j'
   spedge   soft_g       [sp,e,dge]             2 [speg, sped]   vowelSound 'j'
   thodge   soft_g       [th,o,dge]             2 [thog, thod]   vowelSound 'j'
   studge   soft_g       [st,u,dge]             2 [stug, stud]   vowelSound 'j'
   ludge    soft_g       [l,u,dge]              2 [lug, lud]   vowelSound 'j'
   vodge    soft_g       [v,o,dge]              2 [vog, vod]   vowelSound 'j'
   thramp   blend3       [thr,a,mp]             0 [thram, thrap]
   splud    blend3       [spl,u,d]              0 [spud, splug]
   sprid    blend3       [spr,i,d]              0 [spid, sprig]
   shrud    blend3       [shr,u,d]              0 [shud, shrug]
   shrab    blend3       [shr,a,b]              0 [shab, shrag]
   sprod    blend3       [spr,o,d]              0 [spod, sprog]
   thrip    blend3       [thr,i,p]              0 [thip, thrim]
   strup    blend3       [str,u,p]              0 [stup, strub]
   thrag    blend3       [thr,a,g]              0 [thag, thrab]
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   Add a Spanish meaning and an English definition line to src/data/ellSpanish.ts for every new real word that is not already in it, same shape as the other entries. Use the Spanish in the rows above.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all of them there). Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (57): since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, age, page, stage, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge, strong, spring, strike, split, string, strap, stretch, stroke, scratch, throne, splash, shrink, stripe, scrape, find, old, told, kind, post, mind, child, hold, gold, wild, bolt, troll, brave, drive, globe, smile, flame.
   Choices (75): plate, plan, fake, fate, nick, chant, prim, prize, spade, spat, rate, ill, dank, twig, twine, prink, print, slick, slide, fend, fell, ag, ate, pag, pale, state, brig, brick, egg, end, cag, rig, led, wet, plug, plum, strung, sprang, stride, slit, trap, strip, sketch, stoke, stock, scrap, thorn, throw, slash, shrunk, must, fund, odd, toll, past, mint, mild, hole, goat, golf, coal, belt, boat, trill, drill, brag, crave, drip, dive, glob, glove, smell, mile, flap, blame.
   Runes (25): drence, rence, brence, prace, thace, plince, slince, dadge, clidge, tradge, smodge, spedge, thodge, studge, ludge, vodge, thramp, splud, sprid, shrud, shrab, sprod, thrip, strup, thrag.
   Rune choices (42): drent, drend, renk, rend, brenk, brend, prack, prake, thack, thate, plink, plind, slink, slind, dab, clig, clib, trag, trat, smog, smod, speg, thod, stud, lud, vog, vod, thram, thrap, splug, spid, sprig, shud, shrug, shrag, spod, sprog, thrim, stup, strub, thag, thrab.
   Sounds, new pure sounds with no schwa, made the same way as snd:bl and snd:nd (BUILD.md section 5): snd:br, snd:cr, snd:dr, snd:tr, snd:pr, snd:gl, snd:pl, snd:sl, snd:sm, snd:sn, snd:sw, snd:sc (same sound as snd:sk), snd:fl, snd:tw, snd:str, snd:spr, snd:scr, snd:spl, snd:thr, snd:shr, snd:ld (/ld/ as in old), snd:lt (/lt/ as in bolt). Docs/word-ipa.json has each one.
   Sound aliases, no new audio: register snd:ce as a copy of snd:s, and snd:ge and snd:dge as copies of snd:j. A soft c tile that sits alone (the c in place) plays /s/ because the word sets vowelSound to s; the same goes for a lone soft g (vowelSound j).
   Keep every existing clip exactly as it is (huge, most and cold already have clips).
   Watch these:
   - Soft c says /s/ in since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, drence, rence, brence, prace, thace, plince and slince. Soft g and dge say /dʒ/ in age, page, stage, huge, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge and the dge runes. The hard choices (prack, thack, renk, ag, pag, cag, stag, hug, jug, brig, rig, bag, leg, web, plug, clig, trag, smog, speg, thog, stug, lug, vog and the like) say a plain k or g.
   - Three-letter blends have all three sounds and no vowel between them: strike is /straɪk/, never "estrike". split, spring, scratch, throne, shrink, splash and the thr, shr, spr and spl runes the same.
   - Long vowels with no e: kind, find, mind, child and wild say the i of ice (/aɪ/). old, told, hold, gold, cold, bolt, most, post and troll say the o of go (/oʊ/). Their choices that look like near misses say the short sound: odd and ill, kin and kid, mint, will, fin, fund, cot, must and mist, pot and past, belt, tell, trill, drill. The long ones are mild (/maɪld/), hole, goat, coal, boat and toll (/oʊl/).
   - wind is /wɪnd/, the word for air that moves. Say dive, drive, crave and blame with the long vowel, and glob, brag, flap, smell and drip with the short one.
   - Every short o word, choice and rune says the short o of top (/ɑ/), including odd, stock, smog, smod, thog, thod, vog, vod, spod and sprog.
   - Every th in throne, thorn, throw, thramp, thrip, thrag, thram, thrap, thrim, thag, thrab, thace, thack, thate, thog, thod and thodge is the quiet th (/θ/).

3. Four rule clips in the ui manifest, same voice and style as rule.endblend.v2:
   rule.softc.v1: "When c comes before e, i or y, it says s, like in ice and fence."
   rule.softg.v1: "When g comes before e, it often says j, like in page. After a short vowel, d g e says j, like in edge."
   rule.blend3.v1: "Three consonants slide together at the start, and you hear all three sounds, like in strike."
   rule.longclosed.v1: "Before l d, n d, s t and l t, the vowels i and o often say their names, like in kind and old."

4. Level. Add W3_LEVEL5 by copying W3_LEVEL4, then change only these:
   id 'w3-l5', num 5, name 'The Silver Crown'
   headline 'Hold The Silver Crown'
   description 'A road climbs to a fortress of silver towers at the top of the world. Hold the summit while you master soft c and g, three-letter blends and long vowels with no silent e.'
   wordsSummary 'soft c and g, three-letter blends and long vowels with no silent e, with more start blends, plus runes'
   rewardSummary 'Silver Crown sealed'
   nextLevelId undefined
   vowels ['soft_c', 'soft_g', 'blend3', 'long_closed'] (the five review words have no lock)
   runeRate 0.33
   realWords W3_L5_REAL_WORDS, runes W3_L5_RUNES
   Keep the W3-L4 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes: add W3_L5_CUTSCENES by reusing W3-L4's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "The Silver Crown. Master soft c and g, three-letter blends and long vowels to hold the summit."
     victory: "The Silver Crown is sealed. The summit is yours."
     defeat: "The rift creatures swarmed the summit. Regroup and try again."
   Spanish for those three lines:
     "La Corona de Plata. Domina la c y la g suaves, las combinaciones de tres letras y las vocales largas para defender la cima."
     "La Corona de Plata está sellada. La cima es tuya."
     "Las criaturas del rift invadieron la cima. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL4.nextLevelId = 'w3-l5'. Add 'w3-l5' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E, Long Vowels, Blends and Endings · Free Placement'. In MAP_URLS set 'w3-l5' to the W3-L4 map image for now.
   W3-L5 opens on the world map only after W3-L4 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 to 4 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the new real words and runes, plus these swaps that must miss: nick for nice, rack for race, plate for place, hug for huge, jug for judge, brig for bridge, egg for edge, bag for badge, strung for strong, spit for split, sting for string, scrap for scratch, kin for kind, mint for mind, hole for hold, cot for cold, will for wild, odd for old, mist for most. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-107: The Silver Crown (W3-L5) added: 60 real words, 25 runes, 199 clips, 22 sounds." In BUILD.md, Mr. Scott's decisions, add one line: "The Silver Crown (W3-L5) locks soft c, soft g, three-letter blends and long vowels with no silent e. It borrows the W3-L4 map for now. Battle orders wait for the Lab rule. (Claude, Dec 6, S-107)" In docs/DESIGN.md add W3-L5 with the same locks and the review start blends.

Sync now (new clips and many files).
```

CLAUDE TESTS AFTER:
- The built level matches docs/word-plan.json and tools/studio-tests/w3l5_list.py word for word (dump the level, run word_check.py: 0 flags).
- Clip check: every word, choice, rune and sound resolves in the manifest; the 22 new sounds and 3 aliases play in Slow blend; a soft c word (place) plays /s/ for its c tile; dge plays /j/; rule cards for the four locks show the new lines and play the new clips.
- Play W3-L5 at 1366 x 768 and 1093 x 614: lock bar shows four locks, words and runes are tappable, Spanish supports show the new tips, console clean. W3-L1 to W3-L4 unchanged.
- Read the benchmark table from the session log; write follow-up fix prompts for any correct reading that fails or swap that passes.

---

---

## S-114: Clean up the background music buzz

Status: built (Studio e5f5c41) but the hum got worse on a laptop (Mr. Scott, Dec 6). Replaced by S-118. Do not run again.
Goes with: Test 55 problem 1 (buzz in the background music, reported by Mr. Scott Dec 6)

Run this on its own, before or after any batch. It touches one function in one file.

PASTE INTO AI STUDIO:

```
Task S-114: Remove the buzz from the background music. Touch only src/lib/audio.ts, and inside it only the functions setMusic and applyMusicGain. Do not touch sound effects (the sfx function, the noise buffer, the effects compressor), voice playback, phonics clips, speech checking, Spanish supports, the Settings sliders or save data. Do not change where setMusic is called from.

Why: the music is a drone built from very low tones (73 Hz triangle wave, plus 110, 147 and 175 Hz). A low triangle wave sounds buzzy by itself, and laptop and Chromebook speakers cannot play tones that low, so they rattle. The tones are also detuned against each other, which adds a wobble. Turning the music down hides it; we want it clean at every volume.

Make these exact changes in setMusic:
1. Every music oscillator is type 'sine'. No triangle, square or sawtooth.
2. Raise the notes one octave. Calm: [146.83, 220.00, 293.66]. Battle: [146.83, 220.00, 293.66, 349.23].
3. Remove the detune. Every oscillator has detune 0.
4. Give each oscillator its own gain node before the filter, at these levels: first note 1.0, second 0.7, third 0.5, fourth 0.35.
5. Add a highpass filter at 110 Hz (Q 0.7) in front of the existing lowpass filter. Change the lowpass to 900 Hz for calm and 1200 Hz for battle, Q 0.7. Chain: oscillators, their gain nodes, highpass, lowpass, music gain, ctx.destination.
6. Stopping old music must not click. When setMusic switches mood or turns music off, fade the old music gain to 0 with setTargetAtTime(0, now, 0.08), stop its oscillators at now + 0.4 seconds, and disconnect its nodes after they stop (use the oscillator onended event). The new music starts at gain 0.0001 and fades up through applyMusicGain as it does today.

In applyMusicGain:
7. Change the music ceiling from 0.085 to 0.06 (higher notes sound louder at the same level). Keep the ducking rules exactly as they are (duck level 1 = 30 percent, level 2 = silent).

Keep: music volume 0 means silent; the Music slider in Settings changes the music right away; ducking during voice lines still works; calm and battle music still switch at the same moments.

Housekeeping: run npm run lint and npm run build, and add an entry to docs/SESSION-LOG.md in your repo. No BUILD.md change is needed.

Done when:
- Background music plays on the title screen and in battle with no buzz or rattle, with Music at 10 and device volume high.
- Every music oscillator is a sine wave and the lowest music note is 146.83 Hz.
- No click or pop when a battle starts, when a battle ends, or when you leave to the map.
- Music slider at 0 is silent; at 10 it is clearly audible but softer than voice.
- Voice lines still lower the music while they play.
- Sound effects sound the same as before.
- npm run lint and npm run build pass.
```

CLAUDE TESTS AFTER:
- Read setMusic and applyMusicGain: all sines, notes and gains as listed, highpass 110 Hz, lowpass 900/1200, ceiling 0.06, fade-out then stop.
- Render the calm and battle music offline (OfflineAudioContext in headless Chrome) and check that nothing below 120 Hz carries real energy and nothing above 1.5 kHz either.
- Check no other function in audio.ts changed (diff).
- Mr. Scott checks by ear on a Chromebook: Music at 10, no buzz, no clicks between screens.

---

## Lab speed prompts S-108 to S-113 (from Fable review 2)

Source: `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md` (Fable, Dec 6) and Claude's repeat of its checks (Test 54 in `docs/STUDIO-TESTS.md`). Exact scratch edits are in `tools/lab-speed/fast_patch.py` and `tools/lab-speed/par_patch.py`.

The one rule for all six: **same inputs, same numbers.** These prompts make the Balance Lab faster. They must not move a single number the Lab prints. Claude checks every result field against the old code after each sync.

Order: run these after the W3-L5 prompts S-106 and S-107 are synced (they touch different files, so they cannot collide). **Batch A** is S-108, S-109, S-110 (all in `src/balance/sim.ts`). Sync once after S-110. Claude checks numbers. **Batch B** is S-111, S-112, S-113 (the Power Plan uses every processor core, and the tab stays awake). Run Batch B after Claude passes Batch A. Run both before fix round 3, so fix round 3's 8-seed runs are fast.

Not included (Claude's call, Dec 6): speedup F (trail search starts at the last piece; gain was within noise on Power Plan runs), the early stop for break-even health (prints the same label but plays fewer battles, so it breaks "same number of rolls"), exact-repeat battle lookup (1 to 2%), and splitting one robot search across workers (large change to bot.ts, little gain once S-112 is in). The main Lab tab (built levels) gets its own worker pool later if Mr. Scott wants it.

---


## S-115: Fix the Sound Rule card and the miss hint for soft c, soft g and long vowels

Status: tested (Test 58, Studio 0a93ae9)
Goes with: Test 56 problem 1

Why: when a student misses a soft c, soft g or long vowel word in The Silver Crown, the Sound Rule card shows the wrong rule. Soft c shows only the letter s with "Key word: s" and the generic line "Listen to each sound tile and blend the word together." Soft g shows only j. The long vowel card (kind) shows the silent e rule: "When a silent e sits at the end, it makes the vowel say its long name" with the key word bike, and kind has no silent e. The cause is that the card looks up the rule by the word's vowelSound (s, j, i_e, o_e), which was made for silent e words, instead of by the word's own pattern. The hint under the Forge also shows the game's inside names: 'Look at the "soft_c" sound, then try again.' and the same for soft_g, blend3 and long_closed. The three-letter blend card (strike) already works.

PASTE INTO AI STUDIO:

```
Task S-115: fix the Sound Rule card and the Forge miss hint for soft c, soft g and long vowels with no silent e. Do only this task.

Files to change: src/components/SoundRuleModal.tsx, src/components/RuneForgePanel.tsx (hintSoundName and the line that builds the hint text only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/data/level1.ts (the rules and words are right), speech checking, audio files, every existing pattern's card, the silent e cards, save data.

1. Rule lookup in SoundRuleModal.tsx. Today: const rule = getPatternRule(vowelSound || pattern). Change it so the rule comes from the word's own pattern when the pattern is soft_c, soft_g or long_closed, and stays exactly as it is for every other pattern:
   const useOwnPattern = pattern === 'soft_c' || pattern === 'soft_g' || pattern === 'long_closed';
   const rule = getPatternRule(useOwnPattern ? pattern : vowelSound || pattern);
   (The Spanish tip already uses the pattern.)

2. What each card shows:
   soft_c: the rule line "When c comes before e, i or y, it says s, like in ice and fence." plays its clip (rule.softc.v1). Top row: a c tile, then /s/, then Key word: ice with the c lit. Pressing the c tile or /s/ plays snd:s. Then the key word, then the student's word tiles, then the word.
   soft_g: the rule line plays rule.softg.v1. Top row: a g tile, then /j/, then Key word: page with the g lit. Pressing the g tile or /j/ plays snd:j.
   long_closed: the rule line plays rule.longclosed.v1. Top row: use the vowel in the student's word. For an i word (kind, find, mind, child, wild): an i tile, then /ī/, then Key word: kind with the i lit, and the tile plays snd:i_e. For an o word (old, told, hold, gold, cold, bolt, most, post, troll): an o tile, then /ō/, then Key word: old with the o lit, and the tile plays snd:o_e.
   blend3 already works; do not change it.
   Do this with the smallest change: for long_closed build the row from a small local object (letter, show, sound clip key, key word) chosen by the word's vowelSound (i_e or o_e); do not change PATTERN_RULES.
   In the play sequence, the sound step uses the same clip key as the tile in the top row (snd:s, snd:j, snd:i_e or snd:o_e), never the text "i o".

3. Forge miss hint in RuneForgePanel.tsx. Today it says: Look at the "soft_c" sound, then try again. Replace the text for these four patterns only:
   soft_c: Look at the soft c, then try again.
   soft_g: Look at the soft g, then try again.
   long_closed: Look at the long vowel, then try again.
   blend3: Look at the "str" sound, then try again. (use the word's target tile in the quotes, as the code does for floss and the end blends: spr, scr, spl, thr, shr or str)
   Every other pattern's hint stays exactly as it is.

4. Must keep working: the cards for every other pattern (a_e and the other silent e patterns, floss, ng, nk, tch, end blends, start blends, digraphs, short vowels), tap mode, speak mode, Spanish supports (the Spanish tip still shows under the card), every word can be tapped to hear it, save data. World 1, World 2 and World 3 Levels 1 to 4 show exactly the same cards as before.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-115: Sound Rule card and miss hint fixed for soft c, soft g and long vowels." In BUILD.md Mr. Scott's decisions list, add: "The Sound Rule card for soft c, soft g and long vowels with no silent e looks up its rule by the word's pattern, not its vowelSound. (Claude, Dec 6, S-115)"
```

CLAUDE TESTS AFTER:
- Browser run at 1366 x 768 and 1093 x 614 (tools/studio-tests/s102_soundkeys.py 5 place judge kind old strike): after a miss, the card shows the new rule line, the c, g, i or o tile and the right key word with the right letter lit; the rule clip plays (rule.softc.v1, rule.softg.v1, rule.longclosed.v1); the hint text has no inside names. W3-L3 and W3-L4 cards unchanged.

---


## S-116: Say the right sounds for soft c, soft g and long vowels when a student taps a tile or plays Slow blend

Status: tested (Test 58, Studio 0a93ae9)
Goes with: Test 56 problem 2

Why: S-106 expected the game to play /s/ for the c in place and the long vowel in kind. It does not. In The Silver Crown today: Slow blend for place plays "pl, s, c, place" (the vowel tile says s, the c says k). Tapping the c in place plays the hard c. Tapping the i in kind plays short i, and Slow blend for kind plays short i too. This is the opposite of what the level teaches. Words with a silent e and a soft letter (place, face, nice, race, ice, price, space, twice, slice, age, page, stage, huge, cage, and the runes prace and thace) are hit hardest. The other silent e words in this level (strike, stroke, stripe, scrape, throne, brave, drive, globe, smile, flame) play the long vowel in Slow blend but a short vowel when the vowel tile is tapped.

PASTE INTO AI STUDIO:

```
Task S-116: fix the sounds that play for tiles in the Rune Forge and the Sound Rule card for soft c, soft g, long vowels with no silent e, and silent e words that are not in a silent e level. Do only this task. S-115 must already be built.

Files to change: src/lib/audio.ts (speakWordSlow only), src/components/RuneForgePanel.tsx (the tile button and the call to speakWordSlow only), src/components/SoundRuleModal.tsx (the tile sounds only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: speech checking, word lists, levels, audio files, every existing silent e pattern (a_e, i_e, o_e, u_e, e_e), every other pattern, save data, the Balance Lab.

The problem: the code that picks which clip a tile plays only uses a word's vowelSound when the word's pattern is a_e, i_e, o_e, u_e or e_e. In the new level the vowelSound of a soft c or soft g word is s or j (the sound of the c or g tile), and the vowelSound of a long vowel word is i_e or o_e (the sound of the vowel tile). Slow blend also treats any word shaped like consonant, vowel, consonant, e as a silent e word and puts the vowelSound on the vowel tile.

Add one helper, tileSoundKey, that returns the clip key for tile number idx of a word, and use it for all three places that play a tile (Slow blend in speakWordSlow, the tile buttons in the Rune Forge, and the tile buttons and the play sequence in the Sound Rule card). Rules, in this order:
1. If the word's pattern is a_e, i_e, o_e, u_e or e_e: exactly what the code does today.
2. Otherwise, a silent e shape is a word whose last tile is e, whose tile before it is one consonant tile (a tile that is not a vowel letter), and whose tile before that is one vowel letter (a, e, i, o or u). Examples: place (pl a c e), ice (i c e), age (a g e), huge (h u g e), strike (str i k e), brave (br a v e).
3. If the word's pattern is soft_c or soft_g: the tile at targetTileIdx plays the word's vowelSound (s for soft c, j for soft g). In a silent e shape word, the vowel tile plays the long vowel (a_e, i_e, o_e, u_e, e_e, by its letter) and the final e is silent (Slow blend skips it; tapping it plays the same long vowel, as for silent e words today). Every other tile plays its own sound.
4. If the word's pattern is long_closed: the tile at targetTileIdx plays the word's vowelSound (i_e for i words, o_e for o words). Every other tile plays its own sound.
5. If the word's pattern is blend3 or any start blend (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) and the word is a silent e shape: the vowel tile plays the long vowel by its letter, and the final e is silent.
6. Everything else: the tile plays its own sound, as today (ll plays l, ss plays s, ff plays f, zz plays z).

Expected clip keys, which the tests will check:
   place: snd:pl, snd:a_e, snd:s (the final e is silent)
   ice: snd:i_e, snd:s
   age: snd:a_e, snd:j
   huge: snd:h, snd:u_e, snd:j
   judge: snd:j, snd:u, snd:dge (unchanged)
   since: snd:s, snd:i, snd:n, snd:ce (unchanged)
   plunge: snd:pl, snd:u, snd:n, snd:ge (unchanged)
   kind: snd:k, snd:i_e, snd:nd
   old: snd:o_e, snd:ld
   most: snd:m, snd:o_e, snd:st
   troll: snd:tr, snd:o_e, snd:l
   strike: snd:str, snd:i_e, snd:k
   brave: snd:br, snd:a_e, snd:v
   Tapping a tile plays that tile's key from the same list. Tapping the silent e of place plays snd:a_e. After the tiles, Slow blend plays the whole word, as today.

Must keep working: Slow blend, tile taps and the Sound Rule card for every word in World 1, World 2 and World 3 Levels 1 to 4 sound exactly as before; tap mode; speak mode; Spanish supports; every word can be tapped to hear it; save data.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-116: tile sounds for soft c, soft g, long vowels with no silent e, and silent e words in blend levels." In BUILD.md section 5 add one line: "Tile sounds come from tileSoundKey; vowelSound is the sound of the target tile (c or g for soft c and soft g, the vowel for long_closed). (Claude, Dec 6, S-116)"
```

CLAUDE TESTS AFTER:
- Browser run (tools/studio-tests/s102_soundkeys.py 5 with the 13 words above) at 1366 x 768 and 1093 x 614: the clip keys for Slow blend, Forge tiles and the rule card tiles match the expected list; W3-L1 to W3-L4 and W1-L1 words play the same keys as before.

---
