"""W3-L3 Skyreach Bridge word list (Claude, Dec 3, prompt S-65). Adds it to the Studio dump as level w3-l3,
then runs word_check.py on the result and lists clips missing from the word manifest. After S-65 is built,
compare this list with the dumped w3-l3 level instead (it should match word for word)."""
import json, subprocess, sys

# word, pattern, tiles, options, es, sound (IPA), vowel sound key for the target tile
REAL = [
    # u_e says /yoo/
    ("cube", "u_e", ["c", "u", "b", "e"], ["cub", "cab"], "cubo", "kjuːb", "u_e"),
    ("cute", "u_e", ["c", "u", "t", "e"], ["cut", "cat"], "lindo", "kjuːt", "u_e"),
    ("mule", "u_e", ["m", "u", "l", "e"], ["mull", "made"], "mula", "mjuːl", "u_e"),
    ("mute", "u_e", ["m", "u", "t", "e"], ["mutt", "mat"], "silenciar", "mjuːt", "u_e"),
    ("fuse", "u_e", ["f", "u", "s", "e"], ["fuzz", "fan"], "fusible", "fjuːz", "u_e"),
    ("fume", "u_e", ["f", "u", "m", "e"], ["fum", "fin"], "humo", "fjuːm", "u_e"),
    ("use", "u_e", ["u", "s", "e"], ["up", "yes"], "usar", "juːz", "u_e"),
    # u_e says /oo/
    ("tube", "u_e", ["t", "u", "b", "e"], ["tub", "tab"], "tubo", "tuːb", "u_e_oo"),
    ("tune", "u_e", ["t", "u", "n", "e"], ["tone", "tan"], "melodía", "tuːn", "u_e_oo"),
    ("dune", "u_e", ["d", "u", "n", "e"], ["den", "dime"], "duna", "duːn", "u_e_oo"),
    ("rude", "u_e", ["r", "u", "d", "e"], ["rod", "ride"], "grosero", "ruːd", "u_e_oo"),
    ("rule", "u_e", ["r", "u", "l", "e"], ["role", "rail"], "regla", "ruːl", "u_e_oo"),
    ("dude", "u_e", ["d", "u", "d", "e"], ["dud", "dig"], "tipo", "duːd", "u_e_oo"),
    # e_e
    ("these", "e_e", ["th", "e", "s", "e"], ["those", "this"], "estos", "ðiːz", "e_e"),
    ("theme", "e_e", ["th", "e", "m", "e"], ["them", "thin"], "tema", "θiːm", "e_e"),
]
# Review (no lock): same entries as W3-L1 and W3-L2, clips already exist
REVIEW = ["cake", "bike", "hope", "stone", "gate", "time"]

RUNES = [
    ("pume", "u_e", ["p", "u", "m", "e"], ["pum", "pime"], "pjuːm", "u_e"),
    ("vune", "u_e", ["v", "u", "n", "e"], ["vun", "vane"], "vjuːn", "u_e"),
    ("hube", "u_e", ["h", "u", "b", "e"], ["hub", "hike"], "hjuːb", "u_e"),
    ("rupe", "u_e", ["r", "u", "p", "e"], ["rup", "ripe"], "ruːp", "u_e_oo"),
    ("zede", "e_e", ["z", "e", "d", "e"], ["zed", "zade"], "ziːd", "e_e"),
    ("kete", "e_e", ["k", "e", "t", "e"], ["ket", "kite"], "kiːt", "e_e"),
    ("vede", "e_e", ["v", "e", "d", "e"], ["ved", "vade"], "viːd", "e_e"),
    ("zeme", "e_e", ["z", "e", "m", "e"], ["zem", "zome"], "ziːm", "e_e"),
    ("tepe", "e_e", ["t", "e", "p", "e"], ["tep", "tape"], "tiːp", "e_e"),
]

d = json.load(open("/home/claude/tests/studio_words.json"))
prev = {e["w"]: e for lid in ("w3-l1", "w3-l2") for e in d["levels"][lid]["realWords"]}
real = [dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=t.index(p[0]), options=o, es=es)
        for (w, p, t, o, es, ipa, snd) in REAL] + [prev[w] for w in REVIEW]
runes = [dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=t.index(p[0]), options=o, azureRef=w)
         for (w, p, t, o, ipa, snd) in RUNES]
d["levels"]["w3-l3"] = dict(worldId="w3", num=3, name="Skyreach Bridge", vowels=["u_e", "e_e"],
                            realWords=real, runes=runes)
d["order"].append("w3-l3")
json.dump(d, open("/home/claude/tests/studio_words_w3l3.json", "w"), indent=1)

man = json.load(open("/home/claude/jimmaoscott-lang/rift-runners-studio/public/assets/audio/words/manifest.json"))["en"]
need = []
for (w, p, t, o, *_r) in REAL + RUNES:
    for x in [w] + o:
        if x not in man and x not in need:
            need.append(x)
for s in ("snd:u_e", "snd:u_e_oo", "snd:e_e"):
    if s not in man:
        need.append(s)
print("Clips missing from the manifest:", len(need))
print(" ", ", ".join(need))
print("Have snd:u_e?", "snd:u_e" in man)
sys.exit(subprocess.call([sys.executable, "-I", "/home/claude/rift-runners/tools/studio-tests/word_check.py",
                          "/home/claude/tests/studio_words_w3l3.json"]))
