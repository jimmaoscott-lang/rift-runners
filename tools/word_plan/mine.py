"""Candidate finder for the word plan. Lists common real words (CMU dictionary, wordfreq) that a level
can use: decodable with what is taught by then, the sound matches the spelling, and the word holds one of
the level's locks. Claude picks the final pools by hand from this list (pools.py).

Run: python3 -I tools/word_plan/mine.py w4-l1 [min_zipf] [count]
Needs: pip install cmudict wordfreq
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import phonics as P  # noqa: E402
from levels import LEVELS, BASE, ALL_KEYS  # noqa: E402


def taught_at(lid):
    t = set(BASE)
    for lv in LEVELS:
        t |= set(lv["locks"]) | set(lv["teaches"])
        if lv["world"] == 8:
            t |= ALL_KEYS
        if lv["id"] == lid:
            return t
    raise KeyError(lid)


def guess_morphs(w, z):
    out = []
    for sfx in sorted(P.SUFFIXES, key=len, reverse=True):
        if sfx == "y" or not w.endswith(sfx) or len(w) - len(sfx) < 2:
            continue
        stem = w[:-len(sfx)]
        bases = {stem, stem + "e"}
        if len(stem) > 2 and stem[-1] == stem[-2]:
            bases.add(stem[:-1])
        if stem.endswith("i"):
            bases.add(stem[:-1] + "y")
        for b in bases:
            if P.cmu_has(b) and z(b, "en") >= 2.5:
                out.append(f"{b}+{sfx}")
                for pre in P.PREFIXES:
                    if b.startswith(pre) and P.cmu_has(b[len(pre):]) and len(b) - len(pre) >= 3:
                        out.append(f"{pre}+{b[len(pre):]}+{sfx}")
    for pre in sorted(P.PREFIXES, key=len, reverse=True):
        rest = w[len(pre):]
        if w.startswith(pre) and len(rest) >= 3:
            if (P.cmu_has(rest) and z(rest, "en") >= 2.5) or rest in P.ROOTS:
                out.append(f"{pre}+{rest}")
            for r in P.ROOTS:
                if rest.startswith(r) and rest[len(r):] in P.SUFFIXES:
                    out.append(f"{pre}+{r}+{rest[len(r):]}")
    return out


def classify(w, lid, morph=None):
    taught = taught_at(lid)
    prons = P.cmu().get(w, [])
    nv = max((len(P.vowels_of(p)) for p in prons), default=1)
    syl = None
    if nv > 1:
        syl = P.syllabify(w, morph, taught)
        if not syl:
            return None
    for a in P.analyze(w, syl, morph):
        if a.probs or not P.sound_matches(a, w):
            continue
        if a.keys <= taught:
            return a, syl
    return None


def main():
    from wordfreq import zipf_frequency as z, top_n_list
    lid = sys.argv[1]
    minz = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
    count = int(sys.argv[3]) if len(sys.argv) > 3 else 150
    lv = next(x for x in LEVELS if x["id"] == lid)
    locks = set(lv["locks"])
    rows = []
    for w in top_n_list("en", 40000):
        if not re.fullmatch(r"[a-z]{2,}", w) or not P.cmu_has(w):
            continue
        zz = z(w, "en")
        if zz < minz:
            break
        if lv["world"] < 7 and P.inflected_base(w):
            continue
        morphs = [None]
        if lv["world"] >= 7:
            morphs += guess_morphs(w, z)
        for m in morphs:
            r = classify(w, lid, m)
            if not r:
                continue
            a, syl = r
            hit = a.keys & locks
            if hit or lv["world"] == 8:
                rows.append((zz, w, syl or "", m or "", ",".join(sorted(hit))))
                break
    for zz, w, syl, m, hit in rows[:count]:
        print(f"{zz:.2f} {w:14s} {syl:18s} {m:20s} {hit}")
    print(len(rows), "candidates")


if __name__ == "__main__":
    main()
