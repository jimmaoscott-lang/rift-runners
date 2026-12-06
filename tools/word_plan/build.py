"""Builds docs/word-plan.json and docs/WORD-PLAN.md from levels.py and pools.py, and writes a word_check
dump (Studio dump plus the planned levels). Runes are picked here from generated candidates; every rune
is checked the same way as the real words.

Run: python3 -I tools/word_plan/build.py [studio_dump.json]
Then: python3 -I tools/check_decodable.py --plan docs/word-plan.json
      python3 -I tools/studio-tests/word_check.py /home/claude/tests/studio_words_plan.json
Needs: pip install cmudict wordfreq
"""
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import phonics as P  # noqa: E402
from check_decodable import blocked, sounds_blocked  # noqa: E402
from levels import LEVELS, BASE, ALL_KEYS, HEART, WAVE_EVERY, MIN_WAVES, SPARE  # noqa: E402
import pools  # noqa: E402
import extras  # noqa: E402

PATTERN_TILES = {"ng": {"ng", "ngth"}, "nk": {"nk"}, "tch": {"tch"}, "floss": {"ff", "ll", "ss", "zz"},
                 "soft_c": {"c", "ce", "nce"}, "soft_g": {"g", "ge", "dge", "nge"},
                 "blend3": {"str", "spr", "scr", "spl", "thr", "shr", "squ"}, "long_closed": {"i", "o"},
                 "kn_wr": {"kn", "wr"}, "w_rule": {"a", "ar", "or"}, "ea_short": {"ea"}}


BASE_ORDER = ["a", "e", "i", "o", "u", "sh", "ch", "th", "wh", "ck", "bl", "cl", "fr", "gr", "sp", "st", "nd", "mp",
              "a_e", "i_e", "o_e", "u_e", "e_e"]
KEY_ORDER = list(BASE_ORDER)
_POS = []
for _lv in LEVELS:
    for _k in list(_lv["locks"]) + list(_lv["teaches"]):
        if _k not in KEY_ORDER:
            KEY_ORDER.append(_k)
    _POS.append(len(KEY_ORDER))


def key_pos(idx):
    return len(KEY_ORDER) if LEVELS[idx]["world"] == 8 else _POS[idx]


def taught_upto(idx):
    t = set(BASE)
    for lv in LEVELS[:idx + 1]:
        t |= set(lv["locks"]) | set(lv["teaches"])
        if lv["world"] == 8:
            t |= ALL_KEYS
    return t


def heart_upto(world):
    h = set()
    for w, words in HEART.items():
        if w <= world:
            h |= {x.lower() for x in words}
    return h


def parse_token(tok):
    parts = tok.split("=")
    head = parts[0]
    cognate = "*" in head
    heart = "!" in head
    word = head.replace("*", "").replace("!", "")
    syl = morph = None
    for p in parts[1:]:
        if "+" in p:
            morph = p
        else:
            syl = p
    if "+" in word:
        morph = "C:" + word
        word = word.replace("+", "")
    return dict(w=word, cognate=cognate, heart=heart, syl=syl, morph=morph)


def needs(rune):
    reads = WAVE_EVERY * MIN_WAVES
    real = math.ceil(round(reads * (1 - rune) * SPARE, 6))
    runes = math.ceil(round(reads * rune * SPARE, 6))
    return reads, real, runes


def pick_alt(w, syl, morph, taught, real=True):
    alts = P.analyze(w, syl, morph)
    good = [a for a in alts if not a.probs and a.keys <= taught and (not real or P.sound_matches(a, w))]
    if good:
        return good[0]
    return None


SUFFIX_KEYS = {"s_es", "ed", "ing", "er_est", "ly", "ful_less", "ness_ment", "dbl", "drop_e", "y_to_i", "tion_sion",
               "ture", "able"}
PREFIX_KEYS = {"un", "re", "pre", "dis_mis", "roots", "compound"}


def target_index(a, pattern, multi, ntiles=None):
    tiles = a.tiles
    if pattern in SUFFIX_KEYS:
        return (ntiles or len(tiles)) - 1
    if pattern in PREFIX_KEYS:
        return 0
    if not multi:
        spells = PATTERN_TILES.get(pattern, {pattern, pattern[:1] if pattern.endswith("_e") else pattern})
        for i, t in enumerate(tiles):
            if t in spells:
                return i
        return a.target if a.target is not None else 0
    for i, (tl, key, s, rf) in enumerate(getattr(a, "segs", [])):
        if key == pattern or pattern in ("cle",) and key == "cle":
            return i
    return 0


def vowel_sound(w, a, real):
    if not real:
        return None
    pron = P.cmu().get(w, [[]])[0]
    vs = [v for v, *_ in P.vowels_of(pron)]
    keys = [k for (_, _, k) in a.exp]
    for v, k in zip(vs, keys):
        if k == "ow" and v == "AW":
            return "ow_cow"
        if k == "oo" and v == "UH":
            return "oo_book"
        if k == "u_e" and "Y" not in pron:
            return "u_e_oo"
        if k == "ea_short":
            return "ea_short"
    if a.keys & {"ed"} and w.endswith("ed"):
        last = pron[-1] if pron else ""
        if len(pron) > 1 and pron[-2][:-1] in ("IH", "AH") and last == "D":
            return "ed_id"
        return "ed_t" if last == "T" else "ed_d"
    return None


def entry_for(tok, idx, lv, real=True):
    t = parse_token(tok) if isinstance(tok, str) else tok
    w = t["w"]
    taught = taught_upto(idx)
    syl, morph = t["syl"], t["morph"]
    multi_word = False
    if real:
        prons = P.cmu().get(w, [])
        nv = min((len(P.vowels_of(p)) for p in prons), default=1)
        multi_word = nv > 1
        if multi_word and not syl:
            syl = P.syllabify(w, morph, taught)
    a = pick_alt(w, syl, morph, taught, real)
    e = dict(w=w, kind="real" if real else "rune")
    if syl and "-" in syl:
        e["syl"] = syl
    if morph:
        e["morph"] = morph
    if t["cognate"]:
        e["cognate"] = True
    if t["heart"]:
        e["heart"] = True
    if a is None:
        e["pattern"] = "?"
        e["keys"] = []
        return e
    keys = a.keys
    lock = next((k for k in lv["locks"] if k in keys), None)
    if lock is None:
        ranked = [k for k in KEY_ORDER[:key_pos(idx)] if k in keys and k not in ("multi",)]
        lock = ranked[-1] if ranked else "review"
        e["review"] = True
    e["pattern"] = lock
    e["keys"] = sorted(keys)
    tiles = list(a.tiles) if a.tiles else [w]
    joined = "".join(tiles)
    if joined != w and w.startswith(joined):
        tiles.append(w[len(joined):])
    elif joined != w and joined.endswith("e") and w.startswith(joined[:-1]):
        tiles[-1] = tiles[-1][:-1] if len(tiles[-1]) > 1 else tiles[-1]
        if tiles[-1] == "e":
            tiles = tiles[:-1]
        rest = w[len("".join(tiles)):]
        if rest:
            tiles.append(rest)
    e["tiles"] = tiles
    e["targetTileIdx"] = target_index(a, lock, "syl" in e, len(tiles))
    vs = vowel_sound(w, a, real)
    if vs:
        e["vowelSound"] = vs
    return e


# ---------- runes ----------
VOW = "aeiou"


def onsets_for(taught):
    single = list("bdfhjklmnprstvz")
    out = single + ["sh", "ch", "th"]
    out += [b for b in ("bl", "cl", "fr", "gr", "sp", "st") if b in taught]
    if "blend2" in taught:
        out += ["br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn", "fl"]
    return out


def rune_shapes(lock, taught, rnd):
    """Make one rune candidate (word, syl, morph) for a lock key."""
    on = rnd.choice(onsets_for(taught))
    v = rnd.choice(VOW)
    sc = rnd.choice(["b", "d", "g", "m", "n", "p", "t", "x"])

    simple_on = list("bdfhjklmnprstvz") + ["sh", "ch", "th"]

    def closed():
        return rnd.choice(onsets_for(taught)) + rnd.choice(VOW) + rnd.choice(["b", "d", "g", "m", "n", "p", "t", "nd", "mp"])

    def simple_closed():
        return rnd.choice(simple_on) + rnd.choice(VOW) + rnd.choice(["b", "d", "g", "m", "n", "p", "t"])

    def openp():
        return rnd.choice(onsets_for(taught)) + rnd.choice("aeiou")
    if lock in ("ng", "nk", "tch"):
        return on + v + lock, None, None
    if lock == "floss":
        return on + v + rnd.choice(["ff", "ll", "ss"]), None, None
    if lock == "soft_c":
        return rnd.choice([on + rnd.choice("aiu") + "ce", on + rnd.choice("ei") + "nce"]), None, None
    if lock == "soft_g":
        return rnd.choice([on + rnd.choice("au") + "ge", on + rnd.choice(VOW) + "dge"]), None, None
    if lock == "blend3":
        return rnd.choice(["str", "spr", "scr", "spl", "thr", "shr"]) + v + rnd.choice(["b", "d", "g", "m", "n", "p", "t", "mp", "nd"]), None, None
    if lock == "long_closed":
        return rnd.choice([on + "i" + rnd.choice(["nd", "ld"]), on + "o" + rnd.choice(["ld", "lt", "st"])]), None, None
    if lock.endswith("_e") and len(lock) == 3:
        c = rnd.choice(["b", "d", "f", "k", "l", "m", "n", "p", "t", "z"])
        return on + lock[0] + c + "e", None, None
    teams_end = {"ay": "", "oy": "", "ew": "", "ue": "", "ore": "", "are": "", "igh": "t"}
    if lock in ("oo", "ee", "ea", "ai", "oa", "oi", "ou", "au", "igh", "aw", "ay", "oy", "ew", "ue", "ar", "or", "er", "ir",
                "ur", "ore", "oar", "air", "are", "eer"):
        if lock in teams_end:
            tail = rnd.choice(["", teams_end[lock]]) if lock == "igh" else ""
            return on + lock + tail, None, None
        cods = ["b", "d", "f", "k", "l", "m", "n", "p", "t", "ch", "sh", "th"]
        if lock == "aw":
            cods = ["n", "l", "k"]
        if lock in ("ou",):
            cods = ["d", "t", "nd", "ch", "n"]
        if lock in ("ai", "oi"):
            cods = ["d", "f", "k", "l", "m", "n", "p", "t", "st"]
        return on + lock + rnd.choice(cods), None, None
    if lock == "vccv":
        a_, b_ = simple_closed(), closed()
        return a_ + b_, a_ + "-" + b_, None
    if lock in ("open",):
        a_, b_ = openp(), closed()
        return a_ + b_, a_ + "-" + b_, None
    if lock == "y_e":
        a_ = closed()
        if a_[-1] in "aeiou" or a_[-2:] in ("sh", "ck", "st", "nd", "mp"):
            return None, None, None
        b_ = a_[-1] + "y"
        return a_ + b_, a_ + "-" + b_, None
    if lock == "y_i":
        return rnd.choice(["bl", "fr", "gr", "sp", "st", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sn", "fl"]) + "y", None, None
    if lock == "cle":
        a_ = closed()
        if a_[-1] in "aeiou" or len(a_) < 3 or a_[-2:] in ("sh", "ck", "st", "nd", "mp", "ng"):
            return None, None, None
        c = a_[-1] if a_[-1] in "bdgpt" else None
        if not c:
            return None, None, None
        b_ = c + "le"
        return a_ + b_, a_ + "-" + b_, None
    if lock == "vcccv":
        a_ = rnd.choice(onsets_for(taught)) + rnd.choice(VOW) + rnd.choice(["m", "n", "l", "s"])
        b_ = rnd.choice(["st", "tr", "pl", "dr", "br", "fr", "gr", "bl", "cl", "sp"]) + rnd.choice(VOW) + rnd.choice(["b", "d", "g", "m", "n", "p", "t"])
        return a_ + b_, a_ + "-" + b_, None
    if lock in ("multi3", "v_v"):
        if lock == "v_v":
            a_ = openp()
            b_ = rnd.choice(VOW) + rnd.choice(["b", "d", "g", "m", "n", "p", "t"])
            return a_ + b_, a_ + "-" + b_, None
        a_, b_, c_ = simple_closed(), rnd.choice(simple_on) + rnd.choice(VOW), simple_closed()
        return a_ + b_ + c_, a_ + "-" + b_ + "-" + c_, None
    if lock == "compound":
        return None, None, None
    sfx = {"s_es": "s", "ed": "ed", "ing": "ing", "er_est": rnd.choice(["er", "est"]), "ly": "ly",
           "ful_less": rnd.choice(["ful", "less"]), "ness_ment": rnd.choice(["ness", "ment"]),
           "tion_sion": "tion", "ture": "ture", "able": "able"}
    pre = {"un": "un", "re": "re", "pre": "pre", "dis_mis": rnd.choice(["dis", "mis"]), "roots": rnd.choice(["con", "in", "ex", "sub"])}
    base = rnd.choice(onsets_for(taught)) + rnd.choice(VOW) + rnd.choice(["b", "d", "g", "m", "n", "p", "t", "nd", "mp"])
    if lock in sfx:
        s_ = sfx[lock]
        if lock in ("tion_sion", "ture"):
            b2 = rnd.choice(onsets_for(taught)) + rnd.choice("aeiou")
            word = b2 + s_
            return word, b2 + "-" + s_, None
        if lock == "able":
            word = base + "able"
            return word, base + "-a-ble", base + "+able"
        if lock in ("s_es",):
            return base + "s", None, base + "+s"
        if lock == "ed":
            if base[-1] in "td":
                return base + "ed", base + "-ed", base + "+ed"
            return base + "ed", None, base + "+ed"
        if lock == "ing":
            return base + "ing", base + "-ing", base + "+ing"
        if lock == "ly":
            return base + "ly", base + "-ly", base + "+ly"
        return base + s_, base + "-" + s_, base + "+" + s_
    if lock in pre:
        p_ = pre[lock]
        if lock == "roots":
            r_ = rnd.choice(["port", "ject", "spect", "tract", "struct", "rupt", "dict"])
            b2 = rnd.choice(["con", "in", "ex", "sub", "de", "re"])
            return b2 + r_ if False else None, None, None
        return p_ + base, p_ + "-" + base, p_ + "+" + base
    return None, None, None


def rune_ok(w, syl, morph, idx, lv, used, realset):
    if not w or not re.fullmatch(r"[a-z]+", w):
        return None
    if w in used or w in realset or P.cmu_has(w) or zipf(w) >= 1.5 or w in RUNE_REJECT:
        return None
    if w.endswith("v") or blocked(w) or sounds_blocked(w):
        return None
    for s in (syl.split("-") if syl else [w]):
        if blocked(s) or sounds_blocked(s) or s in CRUDE_SYL:
            return None
    if P.sounds_like_real(w, syl):
        return None
    e = entry_for(dict(w=w, cognate=False, heart=False, syl=syl, morph=morph), idx, lv, real=False)
    if e["pattern"] == "?" or e.get("review"):
        return None
    return e


BADSYL = set()
# Made-up words Claude struck by hand: real but rare words, or ones that read badly aloud.
CRUDE_SYL = {"shat", "fuc", "fuk", "dik", "dic", "cum", "tit", "cok", "coc", "poo", "pis", "fag", "hor", "ass", "bum",
             "nig", "jiz", "jis", "pee", "sex", "tut"}
RUNE_REJECT = {"smew", "dight", "frore", "hiped", "kation", "lell", "foff", "snobe"}


def zipf(w):
    from wordfreq import zipf_frequency as z
    return z(w, "en")


def make_runes(idx, lv, n, used, realset, seed):
    rnd = random.Random(seed)
    taught = taught_upto(idx)
    locks = [k for k in lv["locks"]]
    if lv["world"] == 8:
        locks = ["vccv", "cle", "multi3", "ing", "tion_sion", "un", "re", "ly"]
    skip = {"ow", "oo", "ea", "ear", "w_rule", "compound", "vcv_flex", "phrase", "punct", "dialogue", "passage", "story",
            "roots", "v_v"}
    pool = [k for k in locks if k not in skip]
    if not pool:
        pool = ["ee", "ai", "oa", "ou", "oi", "igh"] if lv["world"] == 4 else ["vccv", "open"]
    if lv["id"] == "w4-l4":
        pool = ["ew", "ue", "oo", "oa", "ai", "oi"]
    if lv["id"] == "w4-boss":
        pool = ["ee", "ai", "oa", "oi", "igh", "ew", "aw", "ou", "ay"]
    out = []
    tries = 0
    while len(out) < n and tries < 20000:
        tries += 1
        lock = pool[len(out) % len(pool)] if tries < 15000 else rnd.choice(pool)
        w, syl, morph = rune_shapes(lock, taught, rnd)
        lvx = dict(lv)
        if lv["world"] == 8 or lv["id"] in ("w4-boss", "w4-l4") or lock not in lv["locks"]:
            lvx = dict(lv, locks=[lock])
        e = rune_ok(w, syl, morph, idx, lvx, used, realset)
        if e:
            e["pattern"] = e["pattern"] if lock in lv["locks"] else lock
            if lock not in lv["locks"]:
                e["review"] = True
            out.append(e)
            used.add(w)
    return out


def main():
    studio_dump = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/tests/studio_words.json"
    used = set()
    realset = set()
    levels_out = []
    for idx, lv in enumerate(LEVELS):
        for tok in pools.REAL.get(lv["id"], "").split():
            realset.add(parse_token(tok)["w"])
    for idx, lv in enumerate(LEVELS):
        reads, nreal, nrune = needs(lv["rune"])
        real = [entry_for(tok, idx, lv) for tok in pools.REAL.get(lv["id"], "").split()]
        want_runes = max(15, nrune + 2)
        runes = make_runes(idx, lv, want_runes, used, realset, seed=sum(ord(c) * (i + 1) for i, c in enumerate(lv["id"])))
        levels_out.append(dict(id=lv["id"], world=lv["world"], name=lv["name"], map=lv["map"], locks=lv["locks"],
                               teaches=lv["teaches"], runeShare=lv["rune"], note=lv["note"],
                               need=dict(reads=reads, real=nreal, runes=nrune), realWords=real, runes=runes,
                               swapSets=extras.swap_sets(lv, idx, real, taught_upto(idx))))
    plan = dict(note="Word plan for unbuilt levels (Claude, Dec 6, 2026). Planning only: tap choices for every word "
                     "and clips come with each level's word-list prompt.",
                base=sorted(BASE), heart={str(k): v for k, v in HEART.items()}, levels=levels_out,
                banks=extras.banks(levels_out))
    out = os.path.join(ROOT, "docs", "word-plan.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
    # word_check dump: Studio levels, then the planned levels
    if os.path.exists(studio_dump):
        d = json.load(open(studio_dump))
        for lv in levels_out:
            d["levels"][lv["id"]] = dict(worldId=f"w{lv['world']}", num=0, name=lv["name"], vowels=lv["locks"],
                                         teaches=lv["teaches"], plan=True, world=lv["world"],
                                         realWords=lv["realWords"], runes=lv["runes"], swapSets=lv["swapSets"])
            d["order"].append(lv["id"])
        d["heart"] = plan["heart"]
        json.dump(d, open(os.path.join(os.path.dirname(studio_dump), "studio_words_plan.json"), "w"), indent=1)
    import report
    report.write_md(plan, os.path.join(ROOT, "docs", "WORD-PLAN.md"))
    print("wrote", out)


if __name__ == "__main__":
    main()
