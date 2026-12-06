"""Tap-choice sets for sounds Spanish speakers often swap, and the verb and noun banks per world
(for battle orders, scout reports and Rift Seals, written later). Part of the word plan builder."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import phonics as P  # noqa: E402
from check_decodable import blocked, sounds_blocked  # noqa: E402

SWAP_TYPES = ["sh/ch", "b/v", "short i/short e", "short a/short o", "long e/short i"]
FAR = {"a": "iu", "i": "au", "e": "ou", "o": "ie", "u": "ie"}
FAR_TEAM = {"ee": ["oa", "oo"], "ea": ["oa", "oo"], "ai": ["oo", "ee"], "ay": ["ee", "oo"], "igh": ["oa", "ee"],
            "oa": ["ee", "ai"], "ow": ["ee", "ai"], "ou": ["ee", "ai"], "oi": ["ee", "ai"], "oy": ["ee", "ay"],
            "aw": ["ee", "ay"], "au": ["ee", "ai"], "oo": ["ee", "ai"], "ew": ["ay", "ee"], "ue": ["ee", "ay"],
            "ar": ["ur", "eer"], "or": ["ur", "eer"], "ore": ["ire", "ure"], "oar": ["eer", "ur"], "er": ["ar", "or"],
            "ir": ["ar", "or"], "ur": ["ar", "or"], "air": ["ur", "oor"], "are": ["ore", "ure"], "ear": ["ar", "or"],
            "eer": ["ar", "or"]}
CHOICE_REJECT = {"beer", "dutch", "butch", "mitch", "fitch", "titch", "dick", "nick", "rich", "bitch", "witch"}


def zipf(w):
    from wordfreq import zipf_frequency as z
    return z(w, "en")


def real_ok(w, minz=2.6):
    return w in P.cmu() and zipf(w) >= minz and not blocked(w) and not sounds_blocked(w)


def same_sound(a, b):
    pa, pb = P.cmu().get(a, []), P.cmu().get(b, [])
    return any(x == y for x in pa for y in pb)


def pin_pen(a, b):
    if len(a) != len(b):
        return False
    d = [i for i in range(len(a)) if a[i] != b[i]]
    return len(d) == 1 and {a[d[0]], b[d[0]]} == {"i", "e"} and d[0] + 1 < len(a) and a[d[0] + 1] in "mn"


def choice_ok(c, w):
    if not c or c == w or c in CHOICE_REJECT or blocked(c) or sounds_blocked(c) or same_sound(c, w) or pin_pen(c, w):
        return False
    if c.endswith("v"):
        return False
    if c in P.cmu() and zipf(c) < 2.0:
        return False  # a rare real word would confuse; a made-up sound is fine
    return True


def nucleus(e):
    t = e.get("tiles") or []
    for i, x in enumerate(t):
        if x[:1] in "aeiou":
            return i, x
    return None, None


def with_nucleus(e, i, new):
    t = list(e["tiles"])
    vce = len(t) >= 2 and t[-1] == "e" and len(t[i]) == 1
    if new in ("ire", "ure", "ore", "are") and i + 1 < len(t) and t[i + 1] != "":
        return None
    t[i] = new
    if vce and len(new) > 1:
        t = t[:-1]
    return "".join(t)


def far_for(e, avoid):
    i, nuc = nucleus(e)
    if nuc is None:
        return None
    opts = FAR.get(nuc, "") if len(nuc) == 1 else FAR_TEAM.get(nuc, [])
    best = None
    for o in opts:
        c = with_nucleus(e, i, o)
        if c in avoid or not choice_ok(c, e["w"]):
            continue
        if c in P.cmu():
            return c
        best = best or c
    return best


def swap_sets(lv, idx, real, taught):
    sets = {t: [] for t in SWAP_TYPES}
    for e in real:
        if e.get("pattern") == "?" or not e.get("tiles"):
            continue
        if e.get("syl") or e.get("morph"):
            w = e["w"]
            m = re.search(r"[aeiou]", w)
            for typ, partner in ((("sh/ch", w.replace("sh", "ch", 1)) if "sh" in w else (None, None)),
                                 (("sh/ch", w.replace("ch", "sh", 1)) if "ch" in w and "tch" not in w else (None, None)),
                                 (("b/v", "v" + w[1:]) if w[0] == "b" else (None, None)),
                                 (("b/v", "b" + w[1:]) if w[0] == "v" else (None, None))):
                if not typ or len(sets[typ]) >= 5 or not choice_ok(partner, w) or not m:
                    continue
                other = None
                for nv in FAR.get(w[m.start()], ""):
                    c = w[:m.start()] + nv + w[m.start() + 1:]
                    if choice_ok(c, w):
                        other = c
                        break
                if other:
                    sets[typ].append(dict(type=typ, w=w, options=[partner, other]))
            continue
        w = e["w"]
        keys = set(e.get("keys", []))
        i, nuc = nucleus(e)
        if nuc is None:
            continue
        cand = []
        t = e["tiles"]
        if "sh" in t:
            cand.append(("sh/ch", "".join("ch" if x == "sh" else x for x in t)))
        if "ch" in t:
            cand.append(("sh/ch", "".join("sh" if x == "ch" else x for x in t)))
        if "tch" in t:
            cand.append(("sh/ch", "".join("sh" if x == "tch" else x for x in t)))
        if w[0] == "b":
            cand.append(("b/v", "v" + w[1:]))
        if w[0] == "v":
            cand.append(("b/v", "b" + w[1:]))
        short = nuc in "aeiou" and nuc in keys
        nxt = t[i + 1] if i + 1 < len(t) else ""
        if short and nuc in "ie" and nxt[:1] not in ("m", "n"):
            cand.append(("short i/short e", with_nucleus(e, i, "e" if nuc == "i" else "i")))
        if short and nuc in "ao" and not re.match(r"(w|sw|qu|squ|wh)", w) and "w_rule" not in keys:
            cand.append(("short a/short o", with_nucleus(e, i, "o" if nuc == "a" else "a")))
        if nuc in ("ee", "ea") and e.get("vowelSound") != "ea_short":
            cand.append(("long e/short i", with_nucleus(e, i, "i")))
        for typ, partner in cand:
            if len(sets[typ]) >= 5 or not choice_ok(partner, w):
                continue
            other = far_for(e, {partner})
            if not other:
                continue
            sets[typ].append(dict(type=typ, w=w, options=[partner, other]))
    out = []
    for t in SWAP_TYPES:
        out += sets[t]
    return out


BANKS = {
    3: dict(verbs="hit stop zap smash crush blast trap stun shake strike slice chase drive block grab spot scan hold fling",
            nouns="troll bat imp gate path bridge stone flame spike crag cliff ledge shell wing fang snake bolt rock blade"),
    4: dict(verbs="freeze slow sweep heal float spray soak drain seal hook knock boost sink catch toss",
            nouns="beast eel reef wave tide crab hound crow hawk squid wreck boat coast beam"),
    5: dict(verbs="burn scorch charge swarm turn stir hurl burst warn start scare",
            nouns="shark torch forge dart horn worm bird herd spark lord shore fern ward"),
    6: dict(verbs="protect defend attack follow destroy rescue complete collect connect explode escape target signal",
            nouns="robot monster tiger dragon giant eagle spider insect rocket cannon tower pilot captain enemy magnet planet comet helmet metal"),
    7: dict(verbs="attacked defended protected destroyed returned retreated repaired disarmed unlocked reloaded replaced inspected constructed transported interrupted reported",
            nouns="invasion explosion creature structure station defender protection direction adventure statement shipment settlement fortress weakness"),
    8: dict(verbs="advance surround command capture retreat reinforce deploy defeat explore",
            nouns="cavalry fortress invasion revolution victory defeat treaty colony independence"),
}


def banks(levels_out):
    """For each world, the bank words with the first planned level where each is decodable."""
    sys.path.insert(0, HERE)
    from build import taught_upto, heart_upto
    from levels import LEVELS
    out = {}
    for world, d in BANKS.items():
        res = {}
        for kind in ("verbs", "nouns"):
            items = []
            for w in d[kind].split():
                first = None
                for i, lv in enumerate(LEVELS):
                    if lv["world"] < world:
                        continue
                    if w in heart_upto(lv["world"]):
                        first = lv["id"] + " (heart)"
                        break
                    prons = P.cmu().get(w, [])
                    nv = max((len(P.vowels_of(p)) for p in prons), default=1)
                    syl = P.syllabify(w, None, taught_upto(i)) if nv > 1 else None
                    ok = False
                    for a in P.analyze(w, syl, None) if (nv == 1 or syl) else []:
                        if not a.probs and a.keys <= taught_upto(i) and P.sound_matches(a, w):
                            ok = True
                            break
                    if not ok:
                        for m in P_inflect(w):
                            syl2 = P.syllabify(w, m, taught_upto(i)) if nv > 1 else None
                            for a in P.analyze(w, syl2, m):
                                if not a.probs and a.keys <= taught_upto(i) and P.sound_matches(a, w):
                                    ok = True
                                    break
                            if ok:
                                break
                    if ok:
                        first = lv["id"]
                        break
                items.append(dict(w=w, first=first or "not decodable by World 8"))
            res[kind] = items
        out[str(world)] = res
    return out


def P_inflect(w):
    out = []
    for sfx in ("ed", "ing", "s", "es", "er"):
        if w.endswith(sfx):
            stem = w[:-len(sfx)]
            for b in (stem, stem + "e", stem[:-1] if len(stem) > 2 and stem[-1] == stem[-2] else None):
                if b and b in P.cmu():
                    for pre in ("re", "un", "dis", "con", "in", "ex", "trans", "inter", "de"):
                        if b.startswith(pre) and len(b) > len(pre) + 2:
                            out.append(f"{pre}+{b[len(pre):]}+{sfx}")
                    out.append(f"{b}+{sfx}")
    return out
