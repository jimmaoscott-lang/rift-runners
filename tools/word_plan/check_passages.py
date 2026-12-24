"""Sentence and passage checker for battle orders and Rift Seals (Claude, Dec 6, 2026).

Reads a Markdown draft and checks every word of every sentence placed between two marker
comments:

    <!-- check: w3-l5 -->
    1. Hold the bridge.
    2. Stop the troll at the gate.
    <!-- end check -->

The level id after "check:" (w3-l5, w3-boss, ...) sets what counts as taught: everything in
tools/word_plan/levels.py up to and including that level, plus the heart words of that world
and every earlier world (docs/word-plan.json). Lines between the markers are read as text:
list numbers, Markdown bullets, bold marks and punctuation are stripped. Lines that start
with ">" or "|" count as text too. Lines that start with "#" or "<!--" are skipped.

For every word it runs the same tests as check_decodable.py --plan uses for real words:
  - classroom-safe: not on the blocked list and does not sound like a blocked word
    (blocked() and sounds_blocked() from check_decodable.py, as word_check.py uses)
  - heart word for this world or earlier: accepted
  - in the CMU Pronouncing Dictionary and common enough (wordfreq zipf 2.3 or more)
  - one syllable before World 6 (longer words wait for syllable division)
  - decodable with the taught pattern keys, and the spelling matches the sound
    (shared analyzer tools/phonics.py)
  - before World 7, not a common word plus an ending (trolls, blasted: endings wait for World 7)
It also counts words per block, and lists each distinct word with where its audio clip
comes from: the Studio word sprite, a Studio word list (level1.ts words and tap choices),
a docs/word-plan.json pool, or NEW (needs a recorded clip). The Studio folder is read only.

Run:
  python3 -I tools/word_plan/check_passages.py docs/W3-ORDERS-AND-SEAL.md \
      [--studio /path/to/rift-runners-studio] [--ipa]
--ipa prints a starting IPA line for each NEW clip word, in the docs/word-ipa.json format,
made from the CMU dictionary (check it by ear before recording).
Needs: pip install cmudict wordfreq
Exit code 1 when any word is flagged.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

from check_decodable import blocked, sounds_blocked  # noqa: E402
import phonics as P  # noqa: E402
from levels import LEVELS, BASE, ALL_KEYS  # noqa: E402

PLAN = os.path.join(ROOT, "docs", "word-plan.json")
MARK = re.compile(r"<!--\s*check:\s*([a-z0-9-]+)\s*(.*?)-->")
END = re.compile(r"<!--\s*end check\s*-->")

ARPA_IPA = {
    "AA": "ɑ", "AE": "æ", "AH": "ʌ", "AO": "ɔ", "AW": "aʊ", "AY": "aɪ", "EH": "ɛ", "ER": "ɝ", "EY": "eɪ",
    "IH": "ɪ", "IY": "i", "OW": "oʊ", "OY": "ɔɪ", "UH": "ʊ", "UW": "u",
    "B": "b", "CH": "tʃ", "D": "d", "DH": "ð", "F": "f", "G": "g", "HH": "h", "JH": "dʒ", "K": "k", "L": "l",
    "M": "m", "N": "n", "NG": "ŋ", "P": "p", "R": "r", "S": "s", "SH": "ʃ", "T": "t", "TH": "θ", "V": "v",
    "W": "w", "Y": "j", "Z": "z", "ZH": "ʒ",
}


def taught_at(lid):
    t = set(BASE)
    for lv in LEVELS:
        t |= set(lv["locks"]) | set(lv["teaches"])
        if lv["world"] == 8:
            t |= ALL_KEYS
        if lv["id"] == lid:
            return t, lv["world"]
    raise KeyError(f"unknown level id '{lid}' (see tools/word_plan/levels.py)")


def hearts(plan, world):
    h = set()
    for k, v in plan["heart"].items():
        if int(k) <= world:
            h |= {x.lower() for x in v}
    return h


# The ending test (P.inflected_base) reads these plain one-syllable words as a word plus -s.
# They are not: "this" is th + short i + s (World 2). Keep this list short and explain each entry.
NOT_INFLECTED = {"this"}

# From W7-L4 (Dec 24, Shifting Sands): real words the CMU dictionary does not list, with their sounds, so the analyzer
# can check the spelling against the sound as it does for every other word. wraith = wr (W4-L3) + ai (W4-L1) + th.
EXTRA_SOUNDS = {"wraith": [["R", "EY1", "TH"]]}
for _w, _p in EXTRA_SOUNDS.items():
    P.cmu().setdefault(_w, _p)

# Endings a word may carry once their key is taught (World 7): ending -> pattern key in tools/word_plan/levels.py.
ENDING_KEY = {"s": "s_es", "es": "s_es", "ed": "ed", "d": "ed", "ing": "ing", "er": "er_est", "est": "er_est",
              "ly": "ly", "ful": "ful_less", "less": "ful_less", "ness": "ness_ment", "ment": "ness_ment"}

# Prefixes a word may carry once their key is taught (W7-L3 Gilded Crypt): prefix -> pattern key.
PREFIX_KEY = {"un": "un", "re": "re", "pre": "pre", "dis": "dis_mis", "mis": "dis_mis"}


def ending_morphs(w, y_to_i=False):
    """Every way to read w as a word plus an ending (name+ed before nam+ed is not assumed: all are tried).
    y_to_i (taught at W7-L2 Rune Hall): a stem that ends in i may be a base that ends in y (happi+ness = happy+ness)."""
    from wordfreq import zipf_frequency as z
    out = []
    for sfx in P.INFLECT:
        if not w.endswith(sfx) or len(w) - len(sfx) < 2:
            continue
        stem = w[:-len(sfx)]
        if len(stem) < 2 or (sfx == "s" and stem.endswith("s")):
            continue
        cands = [] if (sfx[0] == "e" and stem.endswith("e")) else [stem]
        if sfx[0] in "aeiouy":
            cands.insert(0, stem + "e")
        if len(stem) > 3 and stem[-1] == stem[-2]:
            cands.insert(0, stem[:-1])
        if y_to_i and len(stem) > 2 and stem.endswith("i") and stem[-2] not in "aeiou" and not sfx.startswith("i"):
            cands.insert(0, stem[:-1] + "y")
        for b in cands:
            if len(b) >= 2 and re.search(r"[aeiouy]", b) and P.cmu_has(b) and z(b, "en") >= 2.3:
                out.append(b + "+" + sfx)
    return out


SILENT_E = {"a_e", "i_e", "o_e", "u_e", "e_e"}
W3_OTHER = {"ng", "nk", "tch", "floss", "blendF", "blend2", "blend3", "soft_c", "soft_g", "emark", "long_closed"}

LAST_KEYS = {}


def check_word(w, taught, world, heart):
    """Return a problem string, or None when the word is fine. The pattern keys of the
    reading that passed are left in LAST_KEYS[w] (empty for heart words)."""
    from wordfreq import zipf_frequency as z
    LAST_KEYS[w] = set()
    if blocked(w) or sounds_blocked(w):
        return "classroom-safe check: on or sounds like the blocked list"
    if w in heart:
        return None
    # From W7-L2 (Dec 22): a regular ending on a word the dictionary does not list with it (golems, wisps), or on a
    # heart word (doors), passes when the base passes and the ending is taught. Earlier levels read as before.
    if "er_est" in taught and world >= 7 and w not in NOT_INFLECTED:
        for m in ending_morphs(w, "y_to_i" in taught):
            b, sfx = m.split("+")
            if ENDING_KEY.get(sfx) in taught and (b in heart or not P.cmu_has(w)) and \
                    check_word(b, taught, world, heart) is None:
                LAST_KEYS[w] = {ENDING_KEY[sfx]}
                return None
    # From W7-L3 (Dec 23, Gilded Crypt): a taught prefix on a word the dictionary does not list with it (reglow,
    # unglowing) passes when the rest of the word passes. Words the dictionary lists are read by the analyzer below.
    if world >= 7 and not P.cmu_has(w):
        for pre, key in PREFIX_KEY.items():
            if key in taught and w.startswith(pre) and len(w) - len(pre) >= 3 and \
                    check_word(w[len(pre):], taught, world, heart) is None:
                LAST_KEYS[w] = {key}
                return None
    if not P.cmu_has(w):
        return "not in the pronouncing dictionary"
    if z(w, "en") < 2.3:
        return f"rare word (zipf {z(w, 'en'):.1f})"
    nv = min(len(P.vowels_of(p)) for p in P.cmu()[w])
    if nv > 1 and world < 6:
        return f"{nv} syllables (longer words wait for World 6)"
    # World 7 (Dec 22, W7-L1 brief): a word plus a taught ending (stops, marched, running) is read as the pool reads
    # it, base + ending, when the base word passes this same check (or is a heart word) and the ending's key is taught.
    morphs = [None]
    if world >= 7 and w not in NOT_INFLECTED:
        morphs = [m for m in ending_morphs(w, "y_to_i" in taught)
                  if ENDING_KEY.get(m.split("+")[1]) in taught
                  and check_word(m.split("+")[0], taught, world, heart) is None] + [None]
        LAST_KEYS[w] = set()
    ok = sound_ok = syl = morph = None
    for morph in morphs:
        syl = P.syllabify(w, morph, taught) if nv > 1 else None
        if nv > 1 and not syl:
            continue
        for a in P.analyze(w, syl if nv > 1 else None, morph):
            if a.probs or not a.keys <= taught:
                continue
            sound_ok = sound_ok or a
            if P.sound_matches(a, w):
                ok = a
                break
        if ok:
            break
    if nv > 1 and not syl and not ok:
        return "no syllable split the analyzer can read"
    if not ok:
        if sound_ok:
            return f"spelling does not match how it sounds ({P.pron_of(w)})"
        missing = set()
        for c in P.analyze(w, syl if nv > 1 else None, morph):
            if not c.probs:
                missing |= c.keys - taught
        return ("uses " + ", ".join(sorted(missing)) + " before it is taught") if missing \
            else "cannot be read with the sequence"
    if world < 7 and w not in NOT_INFLECTED and P.inflected_base(w):
        return f"looks like {P.inflected_base(w)} (endings wait for World 7)"
    LAST_KEYS[w] = set(ok.keys)
    return None


def words_of(line):
    line = re.sub(r"^\s*(?:[-*>|]|\d+[.)])\s*", "", line)
    line = line.replace("**", "").replace("_", " ").replace("|", " ")
    out = []
    for raw in re.split(r"[\s/]+", line):
        w = re.sub(r"^[^A-Za-z']+|[^A-Za-z']+$", "", raw)
        if w:
            out.append(w)
    return out


def read_blocks(path):
    blocks, cur = [], None
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        m = MARK.search(line)
        if m:
            label = m.group(2).strip() or m.group(1)
            rng = re.search(r"(\d+)-(\d+) words", label)
            cur = {"level": m.group(1), "label": label, "lines": [],
                   "range": (int(rng.group(1)), int(rng.group(2))) if rng else None}
            continue
        if END.search(line):
            if cur:
                blocks.append(cur)
            cur = None
            continue
        if cur is None:
            continue
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("<!--"):
            continue
        cur["lines"].append((n, s))
    return blocks


def studio_words(studio):
    """Words with a clip or a list entry in the Studio build (read only)."""
    sprite, lists = set(), set()
    if not studio:
        return sprite, lists
    man = os.path.join(studio, "public", "assets", "audio", "words", "manifest.json")
    if os.path.exists(man):
        sprite = {k.lower() for k in json.load(open(man, encoding="utf-8")).get("en", {})}
    lv = os.path.join(studio, "src", "data", "level1.ts")
    if os.path.exists(lv):
        txt = open(lv, encoding="utf-8").read()
        lists |= {m.lower() for m in re.findall(r"\bw:\s*'([A-Za-z]+)'", txt)}
        for opts in re.findall(r"options:\s*\[([^\]]*)\]", txt):
            lists |= {m.lower() for m in re.findall(r"'([A-Za-z]+)'", opts)}
    return sprite, lists


def ipa(w):
    p = P.cmu().get(w)
    if not p:
        return "?"
    return "".join(ARPA_IPA.get(re.sub(r"\d", "", ph), "?") for ph in p[0])


_POOL_UPTO = {}


def pool_upto(plan, level):
    """Real words of the World 7 and 8 pools up to and including this level (empty before World 7)."""
    if level not in _POOL_UPTO:
        out = set()
        ids = [lv["id"] for lv in LEVELS]
        for lv in plan["levels"]:
            if lv["world"] >= 7 and lv["id"] in ids and level in ids and ids.index(lv["id"]) <= ids.index(level):
                out |= {e["w"].lower() for e in lv["realWords"]}
        _POOL_UPTO[level] = out
    return _POOL_UPTO[level]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--studio", default="")
    ap.add_argument("--ipa", action="store_true")
    args = ap.parse_args()
    plan = json.load(open(PLAN, encoding="utf-8"))
    pools = {}
    for lv in plan["levels"]:
        if lv["world"] <= 3:
            for e in lv["realWords"]:
                pools.setdefault(e["w"].lower(), lv["id"])
    sprite, lists = studio_words(args.studio)
    blocks = read_blocks(args.draft)
    if not blocks:
        print("No <!-- check: level --> blocks found.")
        return 1
    flags, seen = [], {}
    for b in blocks:
        taught, world = taught_at(b["level"])
        heart = hearts(plan, world)
        locks = set(next(lv["locks"] for lv in LEVELS if lv["id"] == b["level"]))
        n_words, n_lines, n_se, n_w3, n_heart, n_lock = 0, 0, 0, 0, 0, 0
        for n, line in b["lines"]:
            ws = words_of(line)
            if not ws:
                continue
            n_lines += 1
            n_words += len(ws)
            if b["range"] and not b["range"][0] <= len(ws) <= b["range"][1]:
                flags.append(f"line {n} [{b['label']}]: {len(ws)} words, outside {b['range'][0]} to {b['range'][1]}")
            for raw in ws:
                w = raw.lower()
                why = check_word(w, taught, world, heart)
                # From W7-L3 (Dec 23): a word in this level's own pool, or an earlier World 7 or 8 pool, has passed the
                # pool check (check_decodable.py --plan), so a card may use it even when it is rare (misinform).
                if why and not why.startswith("classroom-safe") and w in pool_upto(plan, b["level"]):
                    why = None
                if why:
                    flags.append(f"line {n} [{b['label']}] '{raw}': {why}")
                keys = LAST_KEYS.get(w, set())
                n_heart += w in heart
                n_se += bool(keys & SILENT_E)
                n_w3 += bool(keys & (SILENT_E | W3_OTHER))
                n_lock += bool(keys & locks)
                seen.setdefault(w, {"heart": w in heart, "blocks": set()})["blocks"].add(b["label"])
        pct = (lambda k: f"{100 * k / n_words:.0f}%") if n_words else (lambda k: "-")
        print(f"{b['label']} ({b['level']}): {n_lines} lines, {n_words} words; silent e {n_se} ({pct(n_se)}), "
              f"any World 3 pattern {n_w3} ({pct(n_w3)}), this level's locks {n_lock} ({pct(n_lock)}), "
              f"heart words {n_heart} ({pct(n_heart)})")
    print()
    for f in flags:
        print("  - " + f)
    print(f"Check: {len(seen)} distinct words; {len(flags)} flags.")
    if args.studio:
        rows = {"sprite": [], "list": [], "pool": [], "new": []}
        for w in sorted(seen):
            if w in sprite:
                rows["sprite"].append(w)
            elif w in lists:
                rows["list"].append(w)
            elif w in pools:
                rows["pool"].append(f"{w} ({pools[w]})")
            else:
                rows["new"].append(w + (" (h)" if seen[w]["heart"] else ""))
        print()
        print(f"Clip already in the Studio word sprite: {len(rows['sprite'])}")
        print(f"In a Studio word list, no clip found in the sprite: {len(rows['list'])}: {', '.join(rows['list'])}")
        print(f"In a word-plan pool (clip comes with that level's list): {len(rows['pool'])}: {', '.join(rows['pool'])}")
        print(f"NEW clip needed: {len(rows['new'])}: {', '.join(rows['new'])}")
        if args.ipa:
            print()
            for w in rows["new"]:
                w = w.split(" ")[0]
                print(f'"{w}": "{ipa(w)}",')
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
