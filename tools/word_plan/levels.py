"""Word plan level design (Claude, Dec 6, 2026). Source for docs/word-plan.json and docs/WORD-PLAN.md.

Each level: id, name, map (stand-in from plannedLevels.ts, or the planned map), locks (new and review
locks; lock progress is kept per level in the Studio build), teaches (patterns taught in the level
without a lock), runeShare, and a note. Pools live in pools.py.
"""

# Everything the built game teaches through W3-L3 (Studio level1.ts).
BASE = {"a", "e", "i", "o", "u", "sh", "ch", "th", "wh", "ck", "bl", "cl", "fr", "gr", "sp", "st",
        "nd", "mp", "a_e", "i_e", "o_e", "u_e", "e_e"}

WAVE_EVERY = 7   # every stand-in map uses 7 words a wave
MIN_WAVES = 7    # plannedLevels.ts: minWaves 7
SPARE = 1.4      # 40 percent spare for replays

LEVELS = [
    dict(id="w3-l4", world=3, name="Mistveil Gorge",
         map="Own map planned (WORLD3-PLAN.md): a misty gorge, road along the bottom past a waterfall. No Lab stand-in yet.",
         locks=["ng", "nk", "tch", "floss"], teaches=["blendF"], rune=0.32,
         note="Short or long? The leftover World 2 endings (ng, nk, tch, floss ff ll ss zz) and the other end blends "
              "(nt, ft, lt, lk, lp, sk, pt, ct, xt) live on short-vowel words. Silent e words come back as review "
              "with no lock, and their tap choice is always the short partner (hope: hop), so the contrast is heard. "
              "The locks are short-vowel endings, so silent e review words cannot jam a lock."),
    dict(id="w3-l5", world=3, name="The Silver Crown",
         map="Own map planned (WORLD3-PLAN.md): summit fortress, longest road in World 3. No Lab stand-in yet.",
         locks=["soft_c", "soft_g", "blend3", "long_closed"], teaches=["blend2", "emark"], rune=0.33,
         note="Soft c and g (ice, page, edge, fence), three-letter blends (strike, scrape, throne), long vowels "
              "without an e (kind, wild, old, most, troll), and the rest of the start blends with no lock "
              "(br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu). Battle orders start here."),
    dict(id="w3-boss", world=3, name="World 3 boss level (name and map after Level 5)",
         map="Planned after W3-L5 (WORLD3-PLAN.md). Flamethrower defender.",
         locks=["a_e", "i_e", "o_e", "u_e"], teaches=[], rune=0.30,
         note="All silent e words with every World 2 and 3 consonant pattern. The first Rift Seal."),
    dict(id="w4-l1", world=4, name="Saltglass Shore", map="Stand-in: Dawnbreak Terrace (w3-l1)",
         locks=["ee", "ea", "ai", "ay"], teaches=[], rune=0.25,
         note="Long e and long a teams. Long e against short i is the main Spanish contrast (sheep, ship)."),
    dict(id="w4-l2", world=4, name="The Mirror Shoals", map="Stand-in: Stonewatch Pass (w3-l2)",
         locks=["igh", "oa", "ow", "ou"], teaches=[], rune=0.28,
         note="Long i and long o teams, and the two sounds of ow (snow, cow) next to ou (cloud). "
              "Words with ow set vowelSound 'ow_cow' when they say /ow/, like u_e_oo."),
    dict(id="w4-l3", world=4, name="Siren Reef", map="Stand-in: Skyreach Bridge (w3-l3)",
         locks=["oi", "oy", "aw", "au"], teaches=["kn_wr"], rune=0.30,
         note="oi and oy, aw and au. Silent k and w (know, wrap) with no lock. "
              "No aw or au choice is ever paired with short o (cot and caught sound alike for many students)."),
    dict(id="w4-l4", world=4, name="Barnacle Wreck", map="Stand-in: Crucible Bastion (w2-l4)",
         locks=["oo", "ew", "ue"], teaches=["ea_short"], rune=0.32,
         note="oo with both sounds (moon, book; vowelSound 'oo_book'), ew and ue. The second sound of ea "
              "(head) as review with no lock: try the other sound."),
    dict(id="w4-boss", world=4, name="The Leviathan Deep (boss)", map="Stand-in: The Furnace Core (w2-l5)",
         locks=["ea", "ow", "oo"], teaches=[], rune=0.30,
         note="All vowel teams mixed. The locks are the three teams with two sounds."),
    dict(id="w5-l1", world=5, name="Cinder Gate", map="Stand-in: Stonewatch Pass (w3-l2)",
         locks=["ar", "or"], teaches=[], rune=0.25,
         note="ar and or. Short a against short o is a Spanish contrast, and ar against or carries it (farm, form)."),
    dict(id="w5-l2", world=5, name="Lava Steps", map="Stand-in: Skyreach Bridge (w3-l3)",
         locks=["er", "ir", "ur"], teaches=[], rune=0.28,
         note="Three spellings of one sound. Scout reports start here."),
    dict(id="w5-l3", world=5, name="Obsidian Hall", map="Stand-in: The Furnace Core (w2-l5)",
         locks=["ore", "oar", "w_rule"], teaches=[], rune=0.30,
         note="ore and oar, and the w rule: w changes the vowel after it (want, war, word, work)."),
    dict(id="w5-l4", world=5, name="Charger Ridge", map="Stand-in: Dawnbreak Terrace (w3-l1)",
         locks=["air", "are", "ear", "eer"], teaches=[], rune=0.32,
         note="air and are (one sound), ear and eer (one sound). ear words here all say /ir/ (near); "
              "bear, wear and earth are heart words."),
    dict(id="w5-boss", world=5, name="Titan Forge (boss)", map="Stand-in: Crucible Bastion (w2-l4)",
         locks=["ar", "or", "er", "air"], teaches=[], rune=0.30,
         note="All r-controlled patterns mixed."),
    dict(id="w6-l1", world=6, name="Skyport Docks", map="Stand-in: Skyreach Bridge (w3-l3)",
         locks=["compound", "vccv"], teaches=["multi"], rune=0.25,
         note="First two-syllable words: compound words, then two consonants in the middle split between "
              "them (bas-ket). Needs syllable tiles and syllable Slow blend in the Studio build first."),
    dict(id="w6-l2", world=6, name="Hangar Nine", map="Stand-in: Crucible Bastion (w2-l4)",
         locks=["open", "vcv_flex", "y_i", "y_e"], teaches=[], rune=0.28,
         note="Open syllables (ro-bot) and flexing to a closed first syllable when the long sound is not a "
              "word (cam-el). y as a vowel: long i (my, fly) and long e at the end of a longer word (happy)."),
    dict(id="w6-l3", world=6, name="Cloud Deck", map="Stand-in: Dawnbreak Terrace (w3-l1)",
         locks=["cle", "vcccv"], teaches=[], rune=0.30,
         note="Consonant-le (can-dle, ta-ble) and three consonants in the middle (hun-dred, mon-ster)."),
    dict(id="w6-l4", world=6, name="Storm Gantry", map="Stand-in: The Furnace Core (w2-l5)",
         locks=["multi3", "v_v"], teaches=[], rune=0.32,
         note="Three-syllable words with teams and r-control, and two vowels split between them (li-on, cre-ate)."),
    dict(id="w6-boss", world=6, name="Overlord Spire (boss)", map="Stand-in: Stonewatch Pass (w3-l2)",
         locks=["vccv", "open", "cle", "multi3"], teaches=[], rune=0.30,
         note="All syllable types mixed. Story passage with questions."),
    dict(id="w7-l1", world=7, name="Vault Gate", map="Stand-in: The Furnace Core (w2-l5)",
         locks=["s_es", "ed", "ing"], teaches=["dbl", "drop_e"], rune=0.25,
         note="-s, -es, -ed (three sounds) and -ing, with doubling (stopping) and drop e (hoping)."),
    dict(id="w7-l2", world=7, name="Rune Hall", map="Stand-in: Dawnbreak Terrace (w3-l1)",
         locks=["er_est", "ly", "ful_less", "ness_ment"], teaches=["y_to_i"], rune=0.28,
         note="-er, -est, -ly, -ful, -less, -ness, -ment. Change y to i (happiness) with no lock."),
    dict(id="w7-l3", world=7, name="Gilded Crypt", map="Stand-in: Stonewatch Pass (w3-l2)",
         locks=["un", "re", "pre", "dis_mis"], teaches=[], rune=0.30,
         note="Prefixes un-, re-, pre-, dis-, mis-."),
    dict(id="w7-l4", world=7, name="Shifting Sands", map="Stand-in: Crucible Bastion (w2-l4)",
         locks=["tion_sion", "ture", "able", "roots"], teaches=["ph"], rune=0.32,
         note="-tion, -sion, -ture, -able and -ible, and roots (port, struct, ject, rupt, spect, dict, tract, form) "
              "with their common prefixes. ph says f (photo, graph) with no lock."),
    dict(id="w7-boss", world=7, name="Keeper Throne (boss)", map="Stand-in: Skyreach Bridge (w3-l3)",
         locks=["ed", "tion_sion", "re", "roots"], teaches=[], rune=0.30,
         note="All word parts mixed. Passage with vocabulary questions."),
    dict(id="w8-l1", world=8, name="Rift Edge", map="Stand-in: Dawnbreak Terrace (w3-l1)",
         locks=["phrase"], teaches=[], rune=0.15,
         note="Phrase reading. Forge cards are short phrases built from this pool (written later with the Seal texts)."),
    dict(id="w8-l2", world=8, name="Null Field", map="Stand-in: Stonewatch Pass (w3-l2)",
         locks=["punct"], teaches=["ch_k"], rune=0.15,
         note="Punctuation: commas, periods, question marks change how a sentence sounds."),
    dict(id="w8-l3", world=8, name="Hydra Pools", map="Stand-in: Skyreach Bridge (w3-l3)",
         locks=["dialogue"], teaches=[], rune=0.15,
         note="Dialogue and expression."),
    dict(id="w8-l4", world=8, name="Leech Hollow", map="Stand-in: Crucible Bastion (w2-l4)",
         locks=["passage"], teaches=[], rune=0.15,
         note="Repeated reading of short passages with questions. DESIGN.md said 'short timed passages'; there is "
              "no timer (hard rule). Words correct per minute is shown, never a countdown."),
    dict(id="w8-boss", world=8, name="Heart of the Rift (final boss)", map="Stand-in: The Furnace Core (w2-l5)",
         locks=["beats", "ends", "latin", "greek"], teaches=[], rune=0.10,
         note="Final boss. Every way to read a long word (Worlds 6 to 8). Story cards and the last Rift Seal."),
]

# World 8 teaches no new pattern: every key is taught by then.
ALL_KEYS = {"ng", "nk", "tch", "floss", "blendF", "blend2", "blend3", "soft_c", "soft_g", "emark", "long_closed",
            "ee", "ea", "ai", "ay", "igh", "oa", "ow", "ou", "oi", "oy", "aw", "au", "oo", "ew", "ue", "ea_short",
            "kn_wr", "ar", "or", "er", "ir", "ur", "ore", "oar", "w_rule", "air", "are", "ear", "eer",
            "compound", "vccv", "multi", "open", "vcv_flex", "y_i", "y_e", "cle", "vcccv", "multi3", "v_v",
            "s_es", "ed", "ing", "dbl", "drop_e", "er_est", "ly", "ful_less", "ness_ment", "y_to_i",
            "un", "re", "pre", "dis_mis", "tion_sion", "ture", "able", "roots", "ph"}

# Heart words: irregular words taught as whole words, allowed from their world on.
HEART = {
    1: ["a", "I", "the", "to", "of", "is", "was", "you", "said", "they", "were", "his", "has", "as"],
    3: ["do", "does", "one", "two", "who", "what", "where", "there", "here", "come", "some", "from", "your",
        "are", "have", "give", "he", "she", "we", "me", "be", "go", "no", "so", "my", "by", "all",
        "for", "or", "put", "push", "pull", "full", "into", "onto", "want"],
    4: ["because", "school", "again", "very", "many", "any", "could", "would", "should", "other", "mother",
        "brother", "once", "people", "water", "great", "break", "change", "strange", "laugh", "eye", "buy",
        "friend", "toward", "move", "prove"],
    5: ["four", "pour", "door", "floor", "poor", "earth", "learn", "early", "heard", "search", "bear", "pear",
        "wear", "heart", "sure"],
    6: ["busy", "build", "built", "listen", "island", "answer", "through", "though", "thought",
        "enough", "touch", "young", "country", "cousin", "trouble", "double", "ocean", "lose", "whose"],
    7: ["special", "ancient", "women", "question", "machine", "science", "government",
        "colonel", "measure", "treasure", "soldier"],
    8: ["iron", "sword", "foreign", "rhythm", "victory", "legend", "journey", "territory", "region", "guardian",
        "warrior", "although"],
}
