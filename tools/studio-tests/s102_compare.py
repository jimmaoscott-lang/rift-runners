"""S-102 check: compares the Studio's built w3-l4 (from dump_words.ts) with Claude's list in w3l4_list.py,
field by field, and checks the level settings, review words, Spanish dictionary, sound keys and rule clips.
Run after dump_words.ts:  python3 -I tools/studio-tests/s102_compare.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = "/home/claude/jimmaoscott-lang/rift-runners-studio"
src = open(os.path.join(HERE, "w3l4_list.py")).read().split("def letters_ipa")[0]
g = {"__file__": os.path.join(HERE, "w3l4_list.py")}
exec(src, g)

d = json.load(open("/home/claude/tests/studio_words.json"))
lv = d["levels"]["w3-l4"]
probs = []

want_lv = {"name": "Mistveil Gorge", "vowels": ["ng", "nk", "tch", "floss"], "headline": "Hold Mistveil Gorge"}
for k, v in want_lv.items():
    if lv.get(k) != v:
        probs.append(f"level {k}: {lv.get(k)!r} != {v!r}")

got = {e["w"]: e for e in lv["realWords"]}
gr = {e["w"]: e for e in lv["runes"]}
listed = {r[0] for r in g["REAL"]} | set(g["REVIEW"])
for w in got:
    if w not in listed:
        probs.append(f"extra real word {w}")
for (w, p, t, idx, o, es, flags) in g["REAL"]:
    e = got.get(w)
    if not e:
        probs.append(f"missing {w}")
        continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("es", es), ("kind", "real")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    vs = next((f for f in flags.split() if f in ("ll", "ss", "ff")), None) if flags else None
    if e.get("vowelSound") != vs:
        probs.append(f"{w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")
    cog = "c" in (flags or "").split()
    if bool(e.get("cognate")) != cog:
        probs.append(f"{w} cognate: {e.get('cognate')!r} != {cog}")
for w, lid in g["REVIEW"].items():
    e = got.get(w)
    prev = next((x for x in d["levels"][lid]["realWords"] if x["w"] == w), None)
    if not e:
        probs.append(f"missing review {w}")
    elif e != prev:
        probs.append(f"review {w} differs from {lid}: {e} vs {prev}")
for w in gr:
    if w not in {r[0] for r in g["RUNES"]}:
        probs.append(f"extra rune {w}")
for (w, p, t, idx, o, vs) in g["RUNES"]:
    e = gr.get(w)
    if not e:
        probs.append(f"missing rune {w}")
        continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("azureRef", w), ("kind", "rune")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    if (e.get("vowelSound") or "") != vs:
        probs.append(f"rune {w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")

# Clips: every word, choice and rune in the word manifest; sounds, aliases and rule clips present
wm = json.load(open(f"{STUDIO}/public/assets/audio/words/manifest.json"))
en = wm.get("en", wm)
need = set(got) | set(gr)
for e in list(got.values()) + list(gr.values()):
    need |= set(e.get("options", []))
miss = sorted(w for w in need if w not in en)
if miss:
    probs.append(f"clips missing: {miss}")
for k in ["snd:ng", "snd:nk", "snd:lp", "snd:ft", "snd:sk", "snd:xt"]:
    if k not in en:
        probs.append(f"sound clip missing: {k}")
for a, t in {"snd:tch": "snd:ch", "snd:ff": "snd:f", "snd:ll": "snd:l", "snd:ss": "snd:s", "snd:zz": "snd:z"}.items():
    if en.get(a) != en.get(t) or a not in en:
        probs.append(f"alias {a}: {en.get(a)} vs {t} {en.get(t)}")
um = json.load(open(f"{STUDIO}/public/assets/audio/ui/manifest.json"))
uen = um.get("en", um)
for k in ["rule.ng.v1", "rule.nk.v1", "rule.tch.v1", "rule.floss.v1"]:
    if k not in uen and k not in um:
        probs.append(f"rule clip missing: {k}")

# Spanish dictionary entries for the new real words
es_src = open(f"{STUDIO}/src/data/ellSpanish.ts").read()
for (w, *_rest) in g["REAL"]:
    if not re.search(r"(^|[\s{,])['\"]?" + re.escape(w) + r"['\"]?\s*:", es_src, re.M):
        probs.append(f"ellSpanish has no entry for {w}")

print(f"w3-l4: {len(got)} real, {len(gr)} runes, vowels {lv.get('vowels')}")
print("\n".join(probs) if probs else "S-102 list matches w3l4_list.py word for word; clips, sounds, aliases, rule clips and Spanish all present.")
print(f"{len(probs)} problem(s)")
