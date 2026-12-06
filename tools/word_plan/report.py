"""Writes docs/WORD-PLAN.md from the plan data (part of the word plan builder)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

KEY_NAMES = {
    "ng": "ng (sing)", "nk": "nk (think)", "tch": "tch (match)", "floss": "ff ll ss zz after a short vowel (still)",
    "blendF": "end blends (nt ft lt lk lp sk pt ct xt)", "blend2": "start blends br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu",
    "blend3": "three-letter blends (str spr scr spl thr shr squ)", "soft_c": "soft c (ice, fence)",
    "soft_g": "soft g (page, edge)", "emark": "e after another sound (voice, large)",
    "long_closed": "long vowel with no e (kind, wild, old, most)", "a_e": "a_e", "i_e": "i_e", "o_e": "o_e",
    "u_e": "u_e", "e_e": "e_e", "ee": "ee", "ea": "ea", "ai": "ai", "ay": "ay", "igh": "igh", "oa": "oa",
    "ow": "ow (snow and cow)", "ou": "ou", "oi": "oi", "oy": "oy", "aw": "aw", "au": "au",
    "oo": "oo (moon and book)", "ew": "ew", "ue": "ue", "ea_short": "ea says short e (head)",
    "kn_wr": "silent k and w (know, wrap)", "ar": "ar", "or": "or", "er": "er", "ir": "ir", "ur": "ur",
    "ore": "ore", "oar": "oar", "w_rule": "w rule (want, war, word)", "air": "air", "are": "are",
    "ear": "ear (near)", "eer": "eer", "compound": "compound words", "vccv": "VC/CV (bas-ket)",
    "multi": "two-syllable words", "open": "open syllable V/CV (ro-bot)", "vcv_flex": "flex VC/V (cam-el)",
    "y_i": "y says long i (fly)", "y_e": "y says long e (happy)", "cle": "consonant-le (can-dle)",
    "vcccv": "VCC/CV and VC/CCV (hun-dred)", "multi3": "three or more syllables", "v_v": "V/V (li-on)",
    "s_es": "-s and -es", "ed": "-ed (three sounds)", "ing": "-ing", "dbl": "doubling (stopping)",
    "drop_e": "drop e (hoping)", "er_est": "-er and -est", "ly": "-ly", "ful_less": "-ful and -less",
    "ness_ment": "-ness and -ment", "y_to_i": "change y to i (happiness)", "un": "un-", "re": "re-",
    "pre": "pre-", "dis_mis": "dis- and mis-", "tion_sion": "-tion and -sion", "ture": "-ture",
    "able": "-able and -ible", "roots": "roots (port, struct, ject, rupt, spect, dict, tract, form, graph)",
    "ph": "ph says f", "phrase": "phrase reading", "punct": "punctuation", "dialogue": "dialogue and expression",
    "passage": "short passages, read again", "story": "story cards and the final Seal",
}


def word_str(e):
    s = e["w"]
    if e.get("syl"):
        s = e["syl"]
    if e.get("morph") and "+" in e["morph"] and not e.get("syl"):
        s = e["w"]
    if e.get("cognate"):
        s += "*"
    if e.get("heart"):
        s += " (h)"
    if e.get("vowelSound"):
        s += f" [{e['vowelSound']}]"
    return s


def write_md(plan, path):
    res_path = os.path.join(HERE, "check_results.json")
    res = json.load(open(res_path)) if os.path.exists(res_path) else {}
    L = []
    a = L.append
    a("# Word Plan: W3-L4 to W8-L5")
    a("")
    a("Written December 6, 2026 (Claude, Opus). Planning only: no Studio prompts yet. Data: `docs/word-plan.json`. "
      "Built by `tools/word_plan/build.py` from `tools/word_plan/levels.py` (design) and `tools/word_plan/pools.py` "
      "(hand-picked words); runes are generated and checked by the same script.")
    a("")
    a("## How to read this")
    a("")
    a("- **Locks** are the patterns a level fills (9 of the last 10). Lock progress is kept per level in the Studio "
      "build, so a review lock starts at 0 again. **Taught, no lock** patterns appear in words and get a rule card "
      "but do not gate the win.")
    a("- **Pool size.** Every stand-in map uses 7 words a wave and at least 7 waves, so a level is at least 49 reads. "
      "Real words needed = 49 x (1 - rune share) x 1.4; runes needed = 49 x rune share x 1.4 (40 percent spare, "
      "so a replay shows fresh words). The math asks for about 20 runes a level, more than the 15 first planned, "
      "so each level lists at least that many.")
    a("- **Marks:** `*` Spanish cognate. `(h)` heart word. `[ow_cow]`, `[oo_book]`, `[u_e_oo]`, `[ea_short]` set the "
      "word's vowelSound (like u_e_oo today). `[ed_t]`, `[ed_d]`, `[ed_id]` give the sound of -ed. Words with "
      "hyphens show the syllable tiles.")
    a("- **Review** rows carry a pattern from an earlier level (or one taught in this level with no lock) and fill no lock.")
    a("- Every real word is in the CMU Pronouncing Dictionary and its vowel and consonant sounds match the "
      "spelling rule being taught, so irregular words cannot slip in. Runes are not real words, do not sound like "
      "a common real word (team for teme), and never end in v.")
    a("- **Tap choices** for every word come with each level's word-list prompt (Sonnet). The Spanish swap sets "
      "below are the required ones; the tap rules stay the same (no sound-alike choice, no crude or hurtful "
      "sound-alike, no short i and short e pair before m or n, and now no aw or au paired with short o).")
    a("")
    a("## Check results")
    a("")
    if res:
        a(f"- `tools/check_decodable.py --plan docs/word-plan.json`: **{res.get('check_decodable', '?')} flags** "
          f"({res.get('cd_words', '?')} words and runes checked).")
        a(f"- `tools/studio-tests/word_check.py` on the Studio dump plus the plan: **{res.get('word_check', '?')} flags** "
          f"({res.get('wc_words', '?')} words in {res.get('wc_levels', '?')} levels, built levels included).")
        a(f"- Ready: {res.get('ready', '')}")
    else:
        a("- Not run yet.")
    a("")
    a("## Where the leftover World 2 patterns went (CHECKLIST Step 8)")
    a("")
    a("- **W3-L4 Mistveil Gorge:** ng, nk, tch and floss (ff ll ss zz) as the four locks; the other end blends "
      "(nt ft lt lk lp lf ld pt ct sk xt) taught with no lock. These all sit on short-vowel words, which makes the "
      "level a short-versus-long contrast with silent e review words.")
    a("- **W3-L5 The Silver Crown:** three-letter blends (str spr scr spl thr shr squ) as a lock; the rest of the start "
      "blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu) taught with no lock, alongside soft c and g.")
    a("- Also placed: long vowels with no e (kind, old) in W3-L5; igh in W4-L2; kn and wr in W4-L3; y as a vowel "
      "in W6-L2; ph in W7-L4. None of these were in the DESIGN.md table.")
    a("")
    a("## Studio work this plan needs before its levels (prompts come later)")
    a("")
    a("- New rule cards and Slow blend sounds for every new pattern key, and speech checking for vowel teams, "
      "r-control and longer words (cleanup item C-1, the rule table, should come first).")
    a("- New vowelSound keys: ow_cow, oo_book, ea_short, ew_yoo where needed, and ed_t, ed_d, ed_id.")
    a("- Syllable tiles from World 6 (each tile a syllable, Slow blend reads syllable by syllable) and word-part tiles "
      "in World 7.")
    a("- World 8 Forge cards are phrases and sentences built from these pools; they are written with the Seal texts.")
    a("- Word lists out of level1.ts into one file per world (cleanup item C-2) makes each level's list easy to check.")
    a("")
    a("## Changes from the DESIGN.md section 5 table")
    a("")
    a("- Worlds 4 to 8 have 4 levels plus a boss in the Power Plan (plannedLevels.ts), not 7 plus a boss. "
      "World 4 and World 7 patterns are packed into 4 levels; nothing is dropped.")
    a("- W3-L4 and W3-L5 locks changed from the WORLD3-PLAN.md draft (all silent e locks) to the patterns above. "
      "Silent e stays as review in both and gets its own locks again at the World 3 boss.")
    a("- W8-L4 was \"short timed passages\". No timers on reading is a hard rule, so it is repeated reading of short "
      "passages with words correct per minute shown, never a countdown.")
    a("")
    by_world = {}
    for lv in plan["levels"]:
        by_world.setdefault(lv["world"], []).append(lv)
    for world, lvs in by_world.items():
        a(f"## World {world}")
        a("")
        for lv in lvs:
            a(f"### {lv['id'].upper()} {lv['name']}")
            a("")
            a(f"- **Map:** {lv['map']}")
            new = [k for k in lv["locks"]]
            a(f"- **Locks:** {', '.join(KEY_NAMES.get(k, k) for k in new)}")
            if lv["teaches"]:
                a(f"- **Taught, no lock:** {', '.join(KEY_NAMES.get(k, k) for k in lv['teaches'])}")
            n = lv["need"]
            a(f"- **Rune share {lv['runeShare']:.2f}.** At least {n['reads']} reads: needs {n['real']} real words "
              f"and {n['runes']} runes. Pool: {len(lv['realWords'])} real words, {len(lv['runes'])} runes.")
            a(f"- {lv['note']}")
            a("")
            groups = {}
            for e in lv["realWords"]:
                k = e.get("pattern", "?")
                k = ("r " + k) if e.get("review") else k
                groups.setdefault(k, []).append(e)
            a("| Pattern | Real words |")
            a("|---|---|")
            for k in [x for x in lv["locks"] if x in groups] + sorted(x for x in groups if x not in lv["locks"]):
                label = KEY_NAMES.get(k.replace("r ", ""), k.replace("r ", ""))
                if k.startswith("r "):
                    label = "review: " + label
                a(f"| {label} | {', '.join(word_str(e) for e in groups[k])} |")
            a("")
            rg = {}
            for e in lv["runes"]:
                rg.setdefault(e["pattern"], []).append(e)
            a("Runes: " + "; ".join(f"{KEY_NAMES.get(k, k)}: " + ", ".join(word_str(e) for e in v) for k, v in rg.items()))
            a("")
            if lv["swapSets"]:
                a("Spanish swap tap sets (word: choice that shows the swap, far choice):")
                a("")
                cur = None
                for s in lv["swapSets"]:
                    if s["type"] != cur:
                        cur = s["type"]
                        items = [x for x in lv["swapSets"] if x["type"] == cur]
                        a(f"- {cur}: " + "; ".join(f"{x['w']}: {x['options'][0]}, {x['options'][1]}" for x in items))
                a("")
        hw = [w for k, v in plan["heart"].items() if int(k) == world for w in v]
        a(f"### World {world} heart words")
        a("")
        a(", ".join(hw) if hw else "None new; earlier heart words carry forward.")
        a("")
        b = plan["banks"].get(str(world))
        if b:
            a(f"### World {world} verbs and nouns (for battle orders, scout reports, Rift Seals)")
            a("")
            for kind in ("verbs", "nouns"):
                ok = [f"{x['w']} ({x['first']})" for x in b[kind] if not x["first"].startswith("not")]
                a(f"- **{kind.capitalize()}** (first level where it is decodable): " + ", ".join(ok))
                bad = [x["w"] for x in b[kind] if x["first"].startswith("not")]
                if bad:
                    a(f"  - Not decodable by rule, use only as a heart word or avoid: {', '.join(bad)}")
            a("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
