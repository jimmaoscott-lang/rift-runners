"""S-107 check: compares the Studio's built w3-l5 (from dump_words.ts) with Claude's list in w3l5_list.py,
field by field, then checks level settings, sound clips, aliases, rule clips and the Spanish dictionary.
Run after dump_words.ts:  python3 -I tools/studio-tests/s107_compare.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = "/home/claude/jimmaoscott-lang/rift-runners-studio"
import sys
sys.path.insert(0, HERE)
import w3l5_list as G  # noqa: E402

d = json.load(open("/home/claude/tests/studio_words.json"))
lv = d["levels"]["w3-l5"]
probs = []
want = {"name": "The Silver Crown", "vowels": ["soft_c", "soft_g", "blend3", "long_closed"], "headline": "Hold The Silver Crown"}
for k, v in want.items():
    if lv.get(k) != v:
        probs.append(f"level {k}: {lv.get(k)!r} != {v!r}")
got = {e["w"]: e for e in lv["realWords"]}
gr = {e["w"]: e for e in lv["runes"]}
listed = {r[0] for r in G.REAL}
for w in got:
    if w not in listed:
        probs.append(f"extra real word {w}")
VS = {"s", "j", "i_e", "o_e"}
for (w, p, t, idx, o, es, flags) in G.REAL:
    e = got.get(w)
    if not e:
        probs.append(f"missing {w}"); continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("es", es), ("kind", "real")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    fl = (flags or "").split()
    vs = next((f for f in fl if f in VS), None)
    if e.get("vowelSound") != vs:
        probs.append(f"{w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")
    if bool(e.get("cognate")) != ("c" in fl):
        probs.append(f"{w} cognate: {e.get('cognate')!r}")
for w in gr:
    if w not in {r[0] for r in G.RUNES}:
        probs.append(f"extra rune {w}")
for (w, p, t, idx, o, vs) in G.RUNES:
    e = gr.get(w)
    if not e:
        probs.append(f"missing rune {w}"); continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("azureRef", w), ("kind", "rune")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    if (e.get("vowelSound") or "") != vs:
        probs.append(f"rune {w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")
    if e.get("noSpeak"):
        print("noSpeak rune:", w)
wm = json.load(open(f"{STUDIO}/public/assets/audio/words/manifest.json"))
en = wm.get("en", wm)
need = set(got) | set(gr)
for e in list(got.values()) + list(gr.values()):
    need |= set(e.get("options", []))
miss = sorted(w for w in need if w not in en)
if miss:
    probs.append(f"clips missing: {miss}")
for k in G.NEW_SOUNDS:
    if k not in en:
        probs.append(f"sound clip missing: {k}")
for a, t in {**G.ALIAS, "snd:sc": "snd:sk"}.items():
    if a not in en or en.get(a) != en.get(t):
        probs.append(f"alias {a}: {en.get(a)} vs {t} {en.get(t)}")
um = json.load(open(f"{STUDIO}/public/assets/audio/ui/manifest.json"))
uen = um.get("en", um)
for k in ["rule.softc.v1", "rule.softg.v1", "rule.blend3.v1", "rule.longclosed.v1"]:
    if k not in uen:
        probs.append(f"rule clip missing: {k}")
es_src = open(f"{STUDIO}/src/data/ellSpanish.ts").read()
for (w, *_r) in G.REAL:
    if not re.search(r"(^|[\s{,])['\"]?" + re.escape(w) + r"['\"]?\s*:", es_src, re.M):
        probs.append(f"ellSpanish has no entry for {w}")
print(f"w3-l5: {len(got)} real, {len(gr)} runes, vowels {lv.get('vowels')}")
print("\n".join(probs) if probs else "S-107 list matches w3l5_list.py word for word; clips, sounds, aliases, rule clips and Spanish present.")
print(f"{len(probs)} problem(s)")
