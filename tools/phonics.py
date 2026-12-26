"""Shared phonics analyzer for the word plan (Worlds 3 to 8).

Used by check_decodable.py (--plan) and studio-tests/word_check.py for planned levels.
It splits a word into syllables (given in the plan), each syllable into onset, vowel
and ending, and returns the pattern keys the word needs. A word is decodable at a
level when every key it needs has been taught by then (or it is a heart word).

The pronunciation check uses the CMU Pronouncing Dictionary (pip package cmudict):
the vowel sound each spelling should make has to match the dictionary, so a word
like "head" cannot slip into a long ea list, and "gov" in "government" is caught.

Pattern keys (where taught is set by the plan, docs/word-plan.json):
  a e i o u            short vowels (World 1)
  sh ch th wh ck       digraphs (World 2)
  bl cl fr gr sp st    start blends taught in World 2; nd mp st endings (World 2)
  a_e i_e o_e u_e e_e  silent e (World 3)
  ng nk tch floss      welded endings, tch, ff ll ss zz after a short vowel
  blendF               other end blends (nt ft lt lk lp lf ld pt ct sk sp xt nch lch nth)
  blend2               other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu)
  blend3               three-letter blends (str spr scr spl thr shr squ)
  soft_c soft_g        c and g before e, i or y (ice, page, edge)
  emark                e at the end after another sound (voice, cheese, large, serve)
  long_closed          kind, wild, old, bolt, most, roll
  ee ea ai ay igh oa ow ou oi oy aw au oo ew ue   vowel teams (ow and oo have two sounds)
  ea_short             ea says short e (head)
  kn_wr ph             silent k and w, ph says f
  ch_k                 ch says k in Greek words (tech, chem, chronometer), World 8 Level 2
  ar or ore oar er ir ur air are ear eer w_rule   r-controlled (w_rule: want, war, word)
  compound vccv open vcv_flex y_i y_e cle vcccv syl_team multi3   syllables (World 6)
  s_es ed ing dbl drop_e er_est ly ful_less ness_ment y_to_i un re pre dis_mis
  tion_sion ture able roots     word parts (World 7)
"""
import re

VOWEL_LETTERS = set("aeiouy")

ONSET_KEY = {}
for c in "bcdfghjklmnprstvwyz":
    ONSET_KEY[c] = None
for d in ("sh", "ch", "th", "wh"):
    ONSET_KEY[d] = d
for b in ("bl", "cl", "fr", "gr", "sp", "st"):
    ONSET_KEY[b] = b
for b in ("br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn", "sw", "sk", "sc", "fl", "tw", "qu"):
    ONSET_KEY[b] = "blend2"
for b in ("str", "spr", "scr", "spl", "thr", "shr", "squ"):
    ONSET_KEY[b] = "blend3"
ONSET_KEY["kn"] = "kn_wr"
ONSET_KEY["wr"] = "kn_wr"
ONSET_KEY["ph"] = "ph"
ONSET_KEY["chr"] = "ch_k"
ONSET_KEY["phr"] = "ph"

# vowel spellings, longest first: key, expected CMU vowels, r follows in CMU
NUCLEI = [
    ("igh", [("igh", {"AY"}, False)]),
    ("ear", [("ear", {"IH"}, True), ("ear_air", {"EH"}, True), ("ear_er", {"ER"}, False)]),
    ("eer", [("eer", {"IH"}, True)]),
    ("air", [("air", {"EH"}, True)]),
    ("are", [("are", {"EH"}, True)]),
    ("ore", [("ore", {"AO"}, True)]),
    ("oar", [("oar", {"AO"}, True)]),
    ("ar", [("ar", {"AA"}, True)]),
    ("or", [("or", {"AO"}, True)]),
    ("er", [("er", {"ER"}, False)]),
    ("ir", [("ir", {"ER"}, False)]),
    ("ur", [("ur", {"ER"}, False)]),
    ("ee", [("ee", {"IY"}, False)]),
    ("ea", [("ea", {"IY"}, False), ("ea_short", {"EH"}, False)]),
    ("ai", [("ai", {"EY"}, False)]),
    ("ay", [("ay", {"EY"}, False)]),
    ("oa", [("oa", {"OW"}, False)]),
    ("ow", [("ow", {"OW", "AW"}, False)]),
    ("ou", [("ou", {"AW"}, False)]),
    ("oi", [("oi", {"OY"}, False)]),
    ("oy", [("oy", {"OY"}, False)]),
    ("oo", [("oo", {"UW", "UH"}, False)]),
    ("ew", [("ew", {"UW"}, False)]),
    ("ue", [("ue", {"UW"}, False)]),
    ("aw", [("aw", {"AO", "AA"}, False)]),
    ("au", [("au", {"AO", "AA"}, False)]),
]
SHORT = {"a": {"AE"}, "e": {"EH"}, "i": {"IH"}, "o": {"AA", "AO"}, "u": {"AH"}}
LONG = {"a": {"EY"}, "e": {"IY"}, "i": {"AY"}, "o": {"OW"}, "u": {"UW"}}

CODA_UNITS = ["tch", "dge", "ng", "nk", "ck", "sh", "ch", "th", "ff", "ll", "ss", "zz", "ph"]
BASE_CLUSTERS = {"nd": "nd", "mp": "mp", "st": "st"}
BLENDF = {"nt", "ft", "lt", "lk", "lp", "lf", "ld", "lm", "pt", "ct", "sk", "sp", "xt", "nch", "lch", "nth",
          "ngth", "lth", "mpt", "nct", "lsh", "sts", "ns", "nce", "nse", "lse", "lve", "rse"}
SHORT_END_SINGLE = set("bdfglmnpstxz")
LONG_END_SINGLE = set("bdfgklmnpstxz")
EMARK = {"ce": "soft_c", "ge": "soft_g", "se": None, "ze": None, "ve": None}

PREFIXES = {"un": "un", "re": "re", "pre": "pre", "dis": "dis_mis", "mis": "dis_mis",
            "trans": "roots", "con": "roots", "ex": "roots", "in": "roots", "inter": "roots",
            "sub": "roots", "de": "roots", "im": "roots", "com": "roots"}
SUFFIXES = {"s": "s_es", "es": "s_es", "ed": "ed", "ing": "ing", "er": "er_est", "est": "er_est",
            "ly": "ly", "ful": "ful_less", "less": "ful_less", "ness": "ness_ment", "ment": "ness_ment",
            "able": "able", "ible": "able", "tion": "tion_sion", "sion": "tion_sion", "ture": "ture",
            "y": "y_e"}
ROOTS = {"port", "struct", "ject", "rupt", "spect", "dict", "tract", "form", "graph", "phone", "photo",
         "scribe", "script", "vis", "vid", "mit", "duct", "press", "pose", "fer", "sist", "cept"}
# special final syllables (World 7) and what vowel CMU gives them
SPECIAL_SYL = {"tion": ("tion_sion", {"AH"}), "sion": ("tion_sion", {"AH"}), "ture": ("ture", {"ER"})}


class Alt:
    def __init__(self):
        self.keys = set()
        self.exp = []  # per syllable: (set of vowels, r_follows, nucleus key)
        self.probs = []
        self.tiles = []
        self.target = None

    def copy(self):
        a = Alt()
        a.segs = list(getattr(self, "segs", []))
        a.keys = set(self.keys)
        a.exp = list(self.exp)
        a.probs = list(self.probs)
        a.ch_k = getattr(self, "ch_k", False)
        a.tiles = list(self.tiles)
        a.target = self.target
        return a


def split_onset(s):
    for n in (3, 2, 1):
        if len(s) >= n and s[:n] in ONSET_KEY:
            rest = s[n:]
            if n == 1 and s[0] == "q":
                continue
            if rest and (rest[0] in "aeiou" or (rest[0] == "y" and n >= 1)):
                return s[:n], rest
            if not rest:
                return s[:n], rest
    if s and s[0] in "aeiou":
        return "", s
    return None, s


def coda_keys(coda, short_vowel, final, multi):
    """Keys and problems for an ending (letters after the vowel spelling)."""
    keys, probs = set(), []
    if coda == "":
        return keys, probs
    if re.search(r"[aeiouy]", coda.replace("dge", "")):
        return keys, [f"vowel letter in the ending '{coda}'"]
    units, i = [], 0
    while i < len(coda):
        for u in CODA_UNITS:
            if coda.startswith(u, i):
                units.append(u)
                i += len(u)
                break
        else:
            units.append(coda[i])
            i += 1
    if len(units) == 1:
        u = units[0]
        if u in ("ng", "nk"):
            keys.add(u)
        elif u == "tch":
            keys.add("tch")
            if not short_vowel:
                probs.append("tch comes after a short vowel")
        elif u == "dge":
            keys.add("soft_g")
            if not short_vowel:
                probs.append("dge comes after a short vowel")
        elif u in ("ff", "ll", "ss", "zz"):
            if short_vowel and final:
                keys.add("floss")
            elif multi and not final:
                pass
            else:
                keys.add("floss")
        elif u == "ck":
            keys.add("ck")
        elif u in ("sh", "ch", "th"):
            keys.add(u)
        elif u == "ph":
            keys.add("ph")
        else:
            allowed = SHORT_END_SINGLE if short_vowel else LONG_END_SINGLE
            if multi and not final:
                allowed = set("bcdfgklmnpstvxz")
            if multi and final and short_vowel:
                allowed = SHORT_END_SINGLE | {"c"}
            if u not in allowed:
                probs.append(f"'{u}' does not end a syllable here")
        return keys, probs
    letters = "".join(units)
    for u in units:
        if u in ("ng", "nk", "tch"):
            keys.add(u)
        elif u in ("sh", "ch", "th", "ck"):
            keys.add(u)
    if letters in BASE_CLUSTERS:
        keys.add(BASE_CLUSTERS[letters])
    elif letters in BLENDF or (multi and not final and len(units) == 2):
        if not (multi and not final):
            keys.add("blendF")
    elif units[0] in ("ng", "nk") and len(units) == 2 and units[1] in ("th",):
        keys.add("blendF")
    else:
        probs.append(f"ending '{coda}' not in the sequence")
    return keys, probs


def analyze_syllable(syl, final, multi, word_final_e_ok=True):
    """Return a list of Alt for one syllable."""
    s = syl.lower()
    out = []
    if final and multi and s in SPECIAL_SYL:
        a = Alt()
        k, exp = SPECIAL_SYL[s]
        a.keys.add(k)
        a.exp.append((exp, False, k))
        a.tiles = [s]
        return [a]
    if multi and s == "le":
        a = Alt()
        a.keys.add("cle")
        a.exp.append(({"AH"}, False, "cle"))
        a.tiles = [s]
        return [a]
    # consonant-le
    m = re.fullmatch(r"([b-df-hj-np-tv-z]+)le", s)
    if multi and m and m.group(1) in ("b", "t", "d", "p", "g", "f", "z", "k", "ck", "c", "st"):
        a = Alt()
        a.keys.add("cle")
        if m.group(1) == "ck":
            a.keys.add("ck")
        if m.group(1) == "st":
            a.probs.append("stle has a silent t")
        a.exp.append(({"AH"}, False, "cle"))
        a.tiles = [s]
        return [a]
    if multi and s == "y":
        out = []
        for k, v in (("y_e", {"IY"}), ("y_i", {"AY"})):
            a = Alt()
            a.keys.add(k)
            a.exp.append((v, False, k))
            a.tiles = ["y"]
            a.target = 0
            out.append(a)
        return out
    onset, rest = split_onset(s)
    if onset is None:
        a = Alt()
        a.probs.append(f"start '{s}' not in the sequence")
        a.exp.append((set(), False, "?"))
        return [a]
    okey = ONSET_KEY.get(onset) if onset else None
    # y as a vowel
    if rest in ("y",) or (rest.startswith("y") and onset and len(rest) == 1):
        for k, v in (("y_i", {"AY"}), ("y_e", {"IY"})):
            a = Alt()
            if okey:
                a.keys.add(okey)
            a.keys.add(k)
            a.exp.append((v, False, k))
            a.tiles = [onset, "y"]
            a.target = 1
            out.append(a)
        return out
    # vowel team or r-controlled
    for spell, alts in NUCLEI:
        if rest.startswith(spell):
            coda = rest[len(spell):]
            for key, vow, rfol in alts:
                a = Alt()
                if okey:
                    a.keys.add(okey)
                a.keys.add(key)
                # w rule: war says or
                if key == "ar" and onset and onset.endswith("w"):
                    a.keys.discard("ar")
                    a.keys.add("w_rule")
                    vow = {"AO"}
                if key == "or" and onset and onset.endswith("w") and onset != "wh":
                    alt2 = a.copy()
                    alt2.keys.discard("or")
                    alt2.keys.add("w_rule")
                    k2, p2, tl = _team_coda(coda, final, multi)
                    alt2.keys |= k2
                    alt2.probs += p2
                    alt2.exp.append(({"ER"}, False, "w_rule"))
                    alt2.tiles = [onset, spell] + tl
                    alt2.target = 1 if onset else 0
                    out.append(alt2)
                k2, p2, tl = _team_coda(coda, final, multi)
                a.keys |= k2
                a.probs += p2
                a.exp.append((vow, rfol, key))
                a.tiles = ([onset] if onset else []) + [spell] + tl
                a.target = 1 if onset else 0
                out.append(a)
            return out
    # single vowel
    if not rest or rest[0] not in "aeiou":
        a = Alt()
        a.probs.append(f"no vowel spelling found in '{s}'")
        a.exp.append((set(), False, "?"))
        return [a]
    v, after = rest[0], rest[1:]
    # silent e: one consonant then e at the end
    m = re.fullmatch(r"([b-df-hj-np-tv-z]|th|ch|sh)e", after)
    if m and (final or multi) and after not in ("re", "we", "ye"):
        c = m.group(1)
        a = Alt()
        if okey:
            a.keys.add(okey)
        a.keys.add(f"{v}_e")
        if c == "c":
            a.keys.add("soft_c")
        if c == "g":
            a.keys.add("soft_g")
        if c in ("x", "q", "h", "j"):
            a.probs.append(f"silent e after '{c}' is not regular")
        exp = LONG[v] | ({"UW"} if v == "u" else set())
        a.exp.append((exp, False, f"{v}_e"))
        a.tiles = ([onset] if onset else []) + [v, c, "e"]
        a.target = 1 if onset else 0
        out.append(a)
        return out
    # open syllable
    if after == "":
        a = Alt()
        if okey:
            a.keys.add(okey)
        a.keys.add("open")
        a.exp.append((LONG[v] | ({"UW"} if v == "u" else set()), False, "open"))
        a.tiles = ([onset] if onset else []) + [v]
        a.target = 1 if onset else 0
        out.append(a)
        return out
    # e marker after a consonant cluster (fence, else, dance)
    core, mark = after, None
    if after.endswith("dge"):
        pass
    elif final and len(after) >= 3 and after[-2:] in EMARK and after[-3] not in "aeiouy":
        core, mark = after[:-2], after[-2:]
    # long vowel in a closed syllable: kind, wild, old, bolt, most, roll
    lc = None
    if mark is None:
        if v == "i" and core in ("nd", "ld"):
            lc = LONG["i"]
        if v == "o" and core in ("ld", "lt", "st", "ll"):
            lc = LONG["o"]
    a = Alt()
    if okey:
        a.keys.add(okey)
    a.keys.add(v)
    k2, p2 = coda_keys(core, True, final, multi)
    a.keys |= k2
    a.probs += p2
    if mark:
        a.keys.add("emark")
        if EMARK[mark]:
            a.keys.add(EMARK[mark])
    a.exp.append((SHORT[v], False, v))
    a.tiles = ([onset] if onset else []) + [v] + ([core] if core else []) + ([mark] if mark else [])
    a.target = 1 if onset else 0
    out.append(a)
    if v == "a" and onset and (onset.endswith("w") or onset.endswith("qu")) and onset != "wh":
        b = a.copy()
        b.keys.discard("a")
        b.keys.add("w_rule")
        b.exp[-1] = ({"AA", "AO"}, False, "w_rule")
        out.append(b)
    if lc:
        b = Alt()
        if okey:
            b.keys.add(okey)
        b.keys.add("long_closed")
        b.exp.append((lc, False, "long_closed"))
        b.tiles = list(a.tiles)
        b.target = a.target
        out.append(b)
    return out


def _team_coda(coda, final, multi):
    keys, probs = set(), []
    core, mark = coda, None
    if final and len(coda) >= 2 and coda[-2:] in EMARK:
        core, mark = coda[:-2], coda[-2:]
        keys.add("emark")
        if EMARK[mark]:
            keys.add(EMARK[mark])
    if final and coda == "e":
        probs.append("e after a vowel team")
    k, p = coda_keys(core, False, final, multi)
    keys |= k
    probs += p
    tiles = ([core] if core else []) + ([mark] if mark else [])
    return keys, probs, tiles


def common_prefix(a, b):
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def morph_keys(word, morph):
    """Keys for word parts and spelling changes. morph like 'un+lock' or 'hope+ing'."""
    keys, probs = set(), []
    if not morph:
        return keys, probs, None
    if morph.startswith("C:"):
        parts = morph[2:].split("+")
        if "".join(parts) != word:
            probs.append(f"compound '{morph}' does not spell '{word}'")
        return {"compound"}, probs, None
    parts = morph.split("+")
    base_i = None
    for i, p in enumerate(parts):
        if p in ROOTS:
            keys.add("roots")
            base_i = i if base_i is None else base_i
    pre = []
    i = 0
    while i < len(parts) - 1 and parts[i] in PREFIXES and parts[i] not in ROOTS:
        keys.add(PREFIXES[parts[i]])
        pre.append(parts[i])
        i += 1
    suf = []
    j = len(parts) - 1
    while j > i and parts[j] in SUFFIXES:
        suf.insert(0, parts[j])
        j -= 1
    stem = "".join(parts[i:j + 1])
    for sfx in suf:
        keys.add(SUFFIXES[sfx])
    # rebuild the spelling
    built = "".join(pre) + stem
    for sfx in suf:
        cands = [(built + sfx, None)]
        if built.endswith("e") and not built.endswith("ee") and sfx[0] == "e":
            cands.append((built + sfx[1:], None))
        if built.endswith("e") and not built.endswith("ee") and sfx[0] in "aiouy":
            cands.append((built[:-1] + sfx, "drop_e"))
        if len(built) >= 3 and built[-1] not in "aeiouwxy" and sfx[0] in "aeiouy":
            cands.append((built + built[-1] + sfx, "dbl"))
        if built.endswith("y") and len(built) > 2 and built[-2] not in "aeiou" and not sfx.startswith("i"):
            cands.append((built[:-1] + "i" + sfx, "y_to_i"))
        for cand, k in cands:
            if word.startswith(cand):
                built = cand
                if k:
                    keys.add(k)
                break
        else:
            built = built + sfx
    if built != word:
        probs.append(f"word parts '{morph}' do not spell '{word}' (got '{built}')")
    return keys, probs, (pre, stem, suf)


def analyze(word, syl=None, morph=None):
    """All readings of a word as Alt objects (keys needed, expected vowel per syllable)."""
    w = word.lower()
    sylls = syl.split("-") if syl else [w]
    probs = []
    if "".join(sylls) != w:
        return [_bad(f"syllables '{syl}' do not spell '{w}'")]
    mk, mp, mparts = morph_keys(w, morph)
    probs += mp
    multi = len(sylls) > 1
    # -s or -ed that adds no syllable: read the last syllable without it
    if mparts and mparts[2] and mparts[2][-1] in ("s", "es", "ed"):
        stem_text = "".join(mparts[0]) + mparts[1]
        if not multi:
            sylls = [stem_text]
        else:
            added = len(w) - len(stem_text) if w.startswith(stem_text[:-1]) else 0
            last = sylls[-1]
            cut = last[:-added] if 0 < added < len(last) else last
            if re.search(r"[aeiouy]", cut) and cut != last and not re.fullmatch(r"[b-df-hj-np-tv-z]*e[ds]", last):
                if stem_text.endswith("e") and not cut.endswith("e"):
                    cut = cut + "e"
                sylls = sylls[:-1] + [cut]
                mparts = (mparts[0], mparts[1], mparts[2], "tail")
    alts = [Alt()]
    for i, s in enumerate(sylls):
        nxt = []
        for a in alts:
            for b in analyze_syllable(s, i == len(sylls) - 1, multi):
                c = a.copy()
                c.segs = list(getattr(a, "segs", [])) + [(b.tiles, b.exp[-1][2] if b.exp else "?", s, b.exp[-1][1] if b.exp else False)]
                c.keys |= b.keys
                c.probs += b.probs
                c.exp += b.exp
                if multi:
                    c.tiles.append(s)
                else:
                    c.tiles = b.tiles
                    c.target = b.target
                nxt.append(c)
        alts = nxt[:32]
    bk = boundary_keys(sylls) if multi and not (morph or "").startswith("C:") else set()
    for a in alts:
        a.keys |= mk | bk
        a.probs += probs
        if multi:
            a.keys.add("multi")
        if len(sylls) >= 3:
            a.keys.add("multi3")
        a.tail = []
        if mparts and (not multi or len(mparts) > 3) and mparts[2]:
            last = mparts[2][-1]
            a.tail = [{"S", "Z"}] if last == "s" else [{"T", "D"}] if last == "ed" else []
            if last == "es":
                a.tail = [{"S", "Z"}]
    # W8-L2 (Dec 26): every word with ch has a second reading where ch says k. It needs the key ch_k in place of ch, and
    # sound_matches() then asks the dictionary for a K there (technology), so chip can not pass as a ch_k word.
    if "ch" in w.replace("tch", ""):
        hard = []
        for a in alts:
            b = a.copy()
            b.tail = a.tail
            b.ch_k = True
            b.keys = (a.keys - {"ch"}) | {"ch_k"}
            hard.append(b)
        alts = [a for a in alts if "ch_k" not in a.keys] + hard
    return alts


UNITS2 = ("sh", "ch", "th", "ck", "ng", "wh", "ph", "qu")


def _cons_units(text, from_end):
    """Count consonant sounds at the start or end of a syllable (digraphs count once)."""
    if text == "y":
        return 0
    t = text[::-1] if from_end else text
    n, i = 0, 0
    while i < len(t):
        ch = t[i]
        if ch in "aeiou" or (ch == "y" and (from_end and i == 0 or not from_end and i > 0)):
            break
        two = t[i:i + 2][::-1] if from_end else t[i:i + 2]
        if two in UNITS2:
            i += 2
        else:
            i += 1
        n += 1
    return n


def boundary_keys(sylls):
    keys = set()
    total_mid = []
    for left, right in zip(sylls, sylls[1:]):
        lc = _cons_units(left, True)
        rc = _cons_units(right, False)
        if re.fullmatch(r"(ck|[b-df-hj-np-tv-z])le", right):
            rc = 1
        if left[-1] == "e" and lc == 0 and len(left) > 2 and left[-2] not in "aeiouy":
            lc = 1
        if lc == 0 and rc == 0:
            keys.add("v_v")
        elif lc == 0:
            pass
        elif rc == 0:
            keys.add("vcv_flex")
        elif lc + rc >= 3:
            keys.add("vcccv")
        else:
            keys.add("vccv")
    return keys


def _bad(msg):
    a = Alt()
    a.probs.append(msg)
    return a


_CMU = None


def cmu():
    global _CMU
    if _CMU is None:
        import cmudict
        _CMU = cmudict.dict()
    return _CMU


def vowels_of(pron):
    out = []
    for i, ph in enumerate(pron):
        if ph[-1].isdigit():
            nxt = pron[i + 1] if i + 1 < len(pron) else ""
            prev = pron[i - 1] if i > 0 else ""
            out.append((ph[:-1], int(ph[-1]), nxt, prev))
    return out


REDUCED = {"AH", "IH", "ER", "IY", "UH", "EH"}


def sound_matches(alt, word):
    """True when some CMU pronunciation fits this reading: vowels syllable by syllable, then consonants."""
    prons = cmu().get(word.lower(), [])
    for pron in prons:
        if not cons_match(alt, pron):
            continue
        vs = vowels_of(pron)
        if len(vs) != len(alt.exp):
            continue
        ok = True
        for (vow, stress, nxt, prev), (exp, rfol, key) in zip(vs, alt.exp):
            good = set(exp)
            if key in ("u_e", "open", "ew", "ue") and vow == "UW":
                good.add("UW")
            if stress == 0 and len(alt.exp) > 1 and key not in ("y_i", "y_e"):
                good |= REDUCED
            if vow not in good:
                ok = False
                break
            if rfol and vow != "ER" and nxt != "R":
                ok = False
                break
        if ok:
            return True
    return False


def cmu_has(word):
    return word.lower() in cmu()


def pron_of(word):
    p = cmu().get(word.lower())
    return " ".join(p[0]) if p else ""


def _splits(word, k):
    """Every way to cut a word into k pieces that each hold a vowel letter."""
    n = len(word)
    if k == 1:
        yield [word]
        return
    for i in range(1, n):
        head = word[:i]
        if not re.search(r"[aeiouy]", head):
            continue
        for rest in _splits(word[i:], k - 1):
            yield [head] + rest


def syllabify(word, morph=None, taught=None):
    """Best syllable split that the analyzer can read and the CMU sound check accepts."""
    prons = cmu().get(word.lower(), [])
    counts = sorted({len(vowels_of(p)) for p in prons}) or [1]
    best = None
    for k in counts:
        if k == 1:
            return word
        for parts in _splits(word.lower(), k):
            if any(not re.search(r"[aeiou]", p) and not p.endswith("y") for p in parts):
                continue
            syl = "-".join(parts)
            for a in analyze(word, syl, morph):
                if a.probs or not sound_matches(a, word):
                    continue
                miss = len(a.keys - taught) if taught is not None else 0
                score = (miss, _rule_cost(parts))
                if best is None or score < best[0]:
                    best = (score, syl)
        if best:
            return best[1]
    return None


def _rule_cost(parts):
    """Prefer usual teaching splits: blends and digraphs stay together, two middle consonants split."""
    cost = 0
    for left, right in zip(parts, parts[1:]):
        lc = _cons_units(left, True)
        rc = _cons_units(right, False)
        if lc + rc == 2 and (lc != 1 or rc != 1):
            cost += 2
        if lc + rc >= 3 and rc < 2 and right[:2] in ONSET_KEY and len(right) > 2:
            cost += 1
        if left.endswith("c") and right.startswith("k"):
            cost += 3
        if lc + rc == 1 and lc == 1:
            cost += 1  # VC/V only when the vowel is short; V/CV is tried first
    return cost


SINGLE_PH = {"b": ["B"], "c": ["K"], "d": ["D"], "f": ["F"], "g": ["G"], "h": ["HH"], "j": ["JH"], "k": ["K"],
             "l": ["L"], "m": ["M"], "n": ["N", "NG"], "p": ["P"], "r": ["R"], "s": ["S", "Z"], "t": ["T"],
             "v": ["V"], "w": ["W"], "y": ["Y"], "z": ["Z"]}
UNIT_PH = {"sh": [["SH"]], "ch": [["CH"]], "th": [["TH", "DH"]], "wh": [["W", "HH"]], "ph": [["F"]], "chr": [["K"], ["R"]],
           "qu": [["K"], ["W"]], "kn": [["N"]], "wr": [["R"]], "ck": [["K"]], "ng": [["NG"]],
           "nk": [["NG", "N"], ["K"]], "tch": [["CH"]], "dge": [["JH"]], "ff": [["F"]], "ll": [["L"]],
           "ss": [["S", "Z"]], "zz": [["Z"]], "x": [["K", "G"], ["S", "Z"]]}
UNIT_ORDER = ["tch", "chr", "dge", "sh", "ch", "th", "wh", "ph", "qu", "kn", "wr", "ck", "ng", "nk", "ff", "ll", "ss", "zz"]
MARK_PH = {"ce": [["S"]], "ge": [["JH"]], "se": [["S", "Z"]], "ze": [["Z"]], "ve": [["V"]], "e": []}


def _letters_ph(text, next_vowel=""):
    out, i = [], 0
    while i < len(text):
        for u in UNIT_ORDER:
            if text.startswith(u, i):
                if u == "nk" and i + 2 < len(text):
                    pass
                out += UNIT_PH[u]
                i += len(u)
                break
        else:
            ch = text[i]
            nxt = text[i + 1] if i + 1 < len(text) else next_vowel[:1]
            if ch == "x":
                out += UNIT_PH["x"]
            elif ch == "c" and nxt in ("e", "i", "y"):
                out.append(["S"])
            elif ch == "g" and nxt in ("e", "i", "y"):
                out.append(["JH", "G"])
            elif ch in SINGLE_PH:
                out.append(SINGLE_PH[ch])
            else:
                out.append(["?"])
            i += 1
    return out


def expected_consonants(alt):
    out = []
    prev_syl, prev_key = None, None
    for seg in getattr(alt, "segs", []):
        e = _seg_consonants(seg)
        syl = seg[2]
        if prev_syl and e:
            if prev_syl[-1] == syl[0] and prev_syl[-1] not in "aeiouy" and out and set(out[-1]) & set(e[0]):
                e = e[1:]
            elif prev_key in ("er", "ir", "ur", "ear_er") and syl[0] == "r":
                e = e[1:]
        out += e
        prev_syl, prev_key = syl, seg[1]
    out += getattr(alt, "tail", [])
    if getattr(alt, "ch_k", False):
        out = [["K"] if e == ["CH"] else e for e in out]
    return out


def _seg_consonants(seg):
    exp = []
    for tiles, key, syl, rfol in [seg]:
        if key == "cle":
            exp += _letters_ph(syl[:-2]) + [["L"]]
            continue
        if key in ("tion_sion", "ture") and syl in SPECIAL_SYL:
            exp += {"tion": [["SH", "CH"], ["N"]], "sion": [["SH", "ZH"], ["N"]], "ture": [["CH"]]}[syl]
            continue
        if len(tiles) <= 1 and tiles and len(tiles[0]) > 2:
            tiles = [tiles[0]]
        ni = None
        for j, t in enumerate(tiles):
            if t[:1] in ("a", "e", "i", "o", "u") or (t == "y" and key in ("y_i", "y_e")):
                ni = j
                break
        if ni is None:
            exp += _letters_ph(syl)
            continue
        nuc = tiles[ni]
        exp += _letters_ph("".join(tiles[:ni]), nuc)
        if rfol and "r" in nuc:
            exp.append(["R"])
        rest = tiles[ni + 1:]
        for k, t in enumerate(rest):
            if k == len(rest) - 1 and t in MARK_PH:
                exp += MARK_PH[t]
            elif k == len(rest) - 2 and rest[-1] == "e" and len(t) <= 2:
                exp += _letters_ph(t, "e")
            else:
                exp += _letters_ph(t)
    return exp


def cons_match(alt, pron):
    if not getattr(alt, "segs", None):
        return True
    cons = []
    for i, ph in enumerate(pron):
        if ph[-1].isdigit():
            continue
        nxt = pron[i + 1] if i + 1 < len(pron) else ""
        if ph == "Y" and nxt[:2] in ("UW", "UH", "ER", "AH"):
            continue
        cons.append(ph)
    exp = [e for e in expected_consonants(alt) if e != ["Y"] or True]
    # a written y before u (you) is dropped like the CMU one
    if len(exp) != len(cons):
        return False
    return all(c in e for c, e in zip(cons, exp))


INFLECT = ("s", "es", "ed", "ing", "er", "est", "ly", "ness", "ful", "less", "ment")


def inflected_base(word, minz=3.2):
    """If the word looks like a common word plus an ending (jumped, cars, faster), return that word."""
    from wordfreq import zipf_frequency as z
    w = word.lower()
    for sfx in INFLECT:
        if not w.endswith(sfx) or len(w) - len(sfx) < 2:
            continue
        stem = w[:-len(sfx)]
        if len(stem) < 3 or (sfx == "s" and stem.endswith("s")):
            continue
        cands = [] if (sfx[0] == "e" and stem.endswith("e")) else [stem]
        if sfx[0] in "aeiouy":
            cands.append(stem + "e")
        if len(stem) > 3 and stem[-1] == stem[-2]:
            cands.append(stem[:-1])
        if stem.endswith("i"):
            cands.append(stem[:-1] + "y")
        for b in cands:
            if len(b) >= 2 and re.search(r"[aeiouy]", b) and b in cmu() and z(b, "en") >= minz and \
                    b not in ("hi", "be", "ne") and w not in ("news", "always", "plus", "bless", "dress", "spring"):
                return b + "+" + sfx
    return None


SOUND_CLASSES = [{"ee", "ea", "e_e"}, {"ai", "ay", "a_e"}, {"oa", "ow", "o_e"}, {"igh", "i_e", "y"},
                 {"oi", "oy"}, {"ou", "ow"}, {"oo", "ew", "ue", "u_e"}, {"aw", "au"}, {"er", "ir", "ur", "ear"},
                 {"or", "ore", "oar"}, {"air", "are"}, {"ear", "eer"}]
CONS_SWAPS = [("ck", "k"), ("k", "ck"), ("c", "k"), ("k", "c"), ("ph", "f"), ("f", "ph"), ("ce", "se"), ("se", "ce"),
              ("wh", "w"), ("w", "wh"), ("kn", "n"), ("wr", "r")]


def _spell(onset, team, coda):
    if team.endswith("_e"):
        if len(coda) == 1:
            return onset + team[0] + coda + "e"
        return None
    if team == "y":
        return onset + "y" if not coda else None
    if team in ("ore", "are") and coda:
        return None
    return onset + team + coda


def sound_alike_spellings(word, syl=None):
    """Other spellings that would sound the same (team for team, c for k). One-syllable words only."""
    w = word.lower()
    out = set()
    if syl and "-" in syl:
        return out
    for a in analyze(w):
        t = a.tiles
        if not t:
            continue
        ni = next((j for j, x in enumerate(t) if x[:1] in "aeiou" or x == "y"), None)
        if ni is None:
            continue
        onset = "".join(t[:ni])
        nuc = t[ni]
        rest = t[ni + 1:]
        coda = "".join(x for x in rest if x != "e")
        key = nuc + "_e" if rest and rest[-1] == "e" and len(nuc) == 1 else nuc
        if nuc in ("ore", "are"):
            key = nuc
        for cls in SOUND_CLASSES:
            if key in cls:
                for other in cls - {key}:
                    sp = _spell(onset, other, coda)
                    if sp:
                        out.add(sp)
    base = set(out) | {w}
    for v in list(base):
        if v.endswith("s"):
            out.add(v[:-1] + "z")
        if v.endswith("z"):
            out.add(v[:-1] + "s")
        for a_, b_ in CONS_SWAPS:
            i = v.find(a_)
            while i != -1:
                out.add(v[:i] + b_ + v[i + len(a_):])
                i = v.find(a_, i + 1)
    out.discard(w)
    return out


def sounds_like_real(word, syl=None, minz=2.5):
    from wordfreq import zipf_frequency as z
    hits = []
    for v in sound_alike_spellings(word, syl):
        if v in cmu() and z(v, "en") >= minz:
            hits.append(v)
    return sorted(hits)
