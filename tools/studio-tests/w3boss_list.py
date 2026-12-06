"""W3 boss level word list (Claude, Dec 6, prompt S-120). The level id is w3-l6 (the Power Plan timeline already
calls the World 3 boss w3-l6). Adds it to the Studio dump after w3-l5, adds every planned level after it (so a rune
that is a real word later in the game is caught), runs word_check.py on the result, lists the clips missing from the
word manifest, and writes the sound spelling of every new clip.

Run:
  bun dump_words.ts   (or tsx; writes studio_words.json, see dump_words.ts)
  python3 -I tools/studio-tests/w3boss_list.py [--prompt] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the S-120 prompt text.
  --ipa F   writes the new sound spellings to F (default: docs/drafts/w3boss-word-ipa.json).
Paths (override with environment variables):
  RR_WORK    folder holding studio_words.json (default /home/claude/tests); the checker file is written there too
  RR_STUDIO  the Studio folder, read only (default /home/claude/jimmaoscott-lang/rift-runners-studio)
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)

LEVEL_ID = "w3-l6"
LEVEL_NAME = "Stormspire Keep"  # Mr. Scott's call
U_OO = "u_e_oo"

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags
# flags: c = cognate; u_e_oo = vowelSound for the oo sound of u
REAL = [
    # a_e (25)
    ("make", "a_e", ["m", "a", "k", "e"], 1, ["mike", "mad"], "hacer", ""),
    ("made", "a_e", ["m", "a", "d", "e"], 1, ["mad", "mud"], "hizo", ""),
    ("take", "a_e", ["t", "a", "k", "e"], 1, ["tap", "tame"], "tomar o llevar", ""),
    ("same", "a_e", ["s", "a", "m", "e"], 1, ["sad", "safe"], "mismo o igual", ""),
    ("state", "a_e", ["st", "a", "t", "e"], 1, ["stag", "stage"], "estado", "c"),
    ("game", "a_e", ["g", "a", "m", "e"], 1, ["gum", "gem"], "juego", ""),
    ("name", "a_e", ["n", "a", "m", "e"], 1, ["nine", "nap"], "nombre", ""),
    ("late", "a_e", ["l", "a", "t", "e"], 1, ["let", "lot"], "tarde", ""),
    ("gave", "a_e", ["g", "a", "v", "e"], 1, ["gab", "gate"], "dio", ""),
    ("date", "a_e", ["d", "a", "t", "e"], 1, ["dam", "dime"], "fecha", ""),
    ("trade", "a_e", ["tr", "a", "d", "e"], 1, ["trap", "trail"], "cambiar o intercambio", ""),
    ("safe", "a_e", ["s", "a", "f", "e"], 1, ["sag", "save"], "seguro", ""),
    ("base", "a_e", ["b", "a", "s", "e"], 1, ["bat", "bake"], "base", "c"),
    ("lake", "a_e", ["l", "a", "k", "e"], 1, ["like", "lock"], "lago", ""),
    ("scale", "a_e", ["sc", "a", "l", "e"], 1, ["scab", "scrape"], "escala o escama", ""),
    ("grade", "a_e", ["gr", "a", "d", "e"], 1, ["grab", "gate"], "grado o calificación", "c"),
    ("wave", "a_e", ["w", "a", "v", "e"], 1, ["wag", "wade"], "ola o saludar con la mano", ""),
    ("frame", "a_e", ["fr", "a", "m", "e"], 1, ["fram", "flame"], "marco", ""),
    ("plate", "a_e", ["pl", "a", "t", "e"], 1, ["plan", "place"], "plato", "c"),
    ("brave", "a_e", ["br", "a", "v", "e"], 1, ["vrave", "brive"], "valiente", ""),
    ("flame", "a_e", ["fl", "a", "m", "e"], 1, ["flap", "blame"], "llama", ""),
    ("crane", "a_e", ["cr", "a", "n", "e"], 1, ["can", "crave"], "grúa", ""),
    ("skate", "a_e", ["sk", "a", "t", "e"], 1, ["skip", "state"], "patinar o patín", ""),
    ("blaze", "a_e", ["bl", "a", "z", "e"], 1, ["vlaze", "blize"], "llamarada o incendio", ""),
    ("shape", "a_e", ["sh", "a", "p", "e"], 1, ["shop", "shade"], "forma", ""),
    # i_e (16)
    ("time", "i_e", ["t", "i", "m", "e"], 1, ["tame", "tin"], "tiempo", ""),
    ("life", "i_e", ["l", "i", "f", "e"], 1, ["lift", "like"], "vida", ""),
    ("side", "i_e", ["s", "i", "d", "e"], 1, ["sit", "sad"], "lado", ""),
    ("line", "i_e", ["l", "i", "n", "e"], 1, ["lane", "lip"], "línea", "c"),
    ("five", "i_e", ["f", "i", "v", "e"], 1, ["fib", "fire"], "cinco", ""),
    ("fine", "i_e", ["f", "i", "n", "e"], 1, ["fin", "fan"], "bien o fino", ""),
    ("drive", "i_e", ["dr", "i", "v", "e"], 1, ["drip", "dive"], "conducir", ""),
    ("size", "i_e", ["s", "i", "z", "e"], 1, ["sit", "side"], "tamaño", ""),
    ("wide", "i_e", ["w", "i", "d", "e"], 1, ["win", "wipe"], "ancho", ""),
    ("ride", "i_e", ["r", "i", "d", "e"], 1, ["rid", "red"], "montar", ""),
    ("prime", "i_e", ["pr", "i", "m", "e"], 1, ["prim", "price"], "principal o primero", "c"),
    ("rise", "i_e", ["r", "i", "s", "e"], 1, ["rid", "ride"], "subir o levantarse", ""),
    ("smile", "i_e", ["sm", "i", "l", "e"], 1, ["smell", "mile"], "sonreír o sonrisa", ""),
    ("prize", "i_e", ["pr", "i", "z", "e"], 1, ["print", "price"], "premio", ""),
    ("slide", "i_e", ["sl", "i", "d", "e"], 1, ["slit", "slice"], "deslizar o resbalar", ""),
    ("tribe", "i_e", ["tr", "i", "b", "e"], 1, ["trip", "tide"], "tribu", "c"),
    # o_e (15)
    ("home", "o_e", ["h", "o", "m", "e"], 1, ["hum", "hike"], "casa", ""),
    ("hope", "o_e", ["h", "o", "p", "e"], 1, ["hop", "hate"], "esperanza", ""),
    ("vote", "o_e", ["v", "o", "t", "e"], 1, ["bote", "vite"], "votar", "c"),
    ("code", "o_e", ["c", "o", "d", "e"], 1, ["cod", "cake"], "código", "c"),
    ("note", "o_e", ["n", "o", "t", "e"], 1, ["not", "nine"], "nota", "c"),
    ("broke", "o_e", ["br", "o", "k", "e"], 1, ["vroke", "brike"], "se rompió o sin dinero", ""),
    ("rose", "o_e", ["r", "o", "s", "e"], 1, ["rob", "rope"], "rosa", "c"),
    ("stone", "o_e", ["st", "o", "n", "e"], 1, ["stun", "stem"], "piedra", ""),
    ("zone", "o_e", ["z", "o", "n", "e"], 1, ["zip", "zap"], "zona", "c"),
    ("smoke", "o_e", ["sm", "o", "k", "e"], 1, ["smog", "smile"], "humo", ""),
    ("spoke", "o_e", ["sp", "o", "k", "e"], 1, ["spun", "spin"], "habló", ""),
    ("chose", "o_e", ["ch", "o", "s", "e"], 1, ["shose", "chise"], "eligió", ""),
    ("globe", "o_e", ["gl", "o", "b", "e"], 1, ["glob", "glove"], "globo terráqueo", "c"),
    ("throne", "o_e", ["thr", "o", "n", "e"], 1, ["thorn", "throw"], "trono", ""),
    ("stove", "o_e", ["st", "o", "v", "e"], 1, ["stop", "stone"], "estufa", ""),
    # u_e (5)
    ("use", "u_e", ["u", "s", "e"], 0, ["up", "yes"], "usar", "c"),
    ("rule", "u_e", ["r", "u", "l", "e"], 1, ["role", "rail"], "regla", U_OO),
    ("tune", "u_e", ["t", "u", "n", "e"], 1, ["tone", "tan"], "melodía", U_OO),
    ("cube", "u_e", ["c", "u", "b", "e"], 1, ["cub", "cab"], "cubo", "c"),
    ("cute", "u_e", ["c", "u", "t", "e"], 1, ["cut", "cat"], "lindo", ""),
]
# rune, pattern, tiles, target tile index, [other long vowel, short partner], vowelSound
RUNES = [
    ("frafe", "a_e", ["fr", "a", "f", "e"], 1, ["frife", "fraf"], ""),
    ("dafe", "a_e", ["d", "a", "f", "e"], 1, ["dife", "daf"], ""),
    ("clale", "a_e", ["cl", "a", "l", "e"], 1, ["clile", "clal"], ""),
    ("snade", "a_e", ["sn", "a", "d", "e"], 1, ["snide", "snad"], ""),
    ("prane", "a_e", ["pr", "a", "n", "e"], 1, ["prine", "pran"], ""),
    ("spame", "a_e", ["sp", "a", "m", "e"], 1, ["speme", "spam"], ""),
    ("smipe", "i_e", ["sm", "i", "p", "e"], 1, ["smape", "smip"], ""),
    ("plipe", "i_e", ["pl", "i", "p", "e"], 1, ["plape", "plip"], ""),
    ("sife", "i_e", ["s", "i", "f", "e"], 1, ["sofe", "sif"], ""),
    ("spime", "i_e", ["sp", "i", "m", "e"], 1, ["spome", "spim"], ""),
    ("nibe", "i_e", ["n", "i", "b", "e"], 1, ["nabe", "nib"], ""),
    ("crife", "i_e", ["cr", "i", "f", "e"], 1, ["crafe", "crif"], ""),
    ("bofe", "o_e", ["b", "o", "f", "e"], 1, ["bafe", "bof"], ""),
    ("drode", "o_e", ["dr", "o", "d", "e"], 1, ["drade", "drod"], ""),
    ("plone", "o_e", ["pl", "o", "n", "e"], 1, ["plune", "plon"], ""),
    ("snofe", "o_e", ["sn", "o", "f", "e"], 1, ["snafe", "snof"], ""),
    ("snote", "o_e", ["sn", "o", "t", "e"], 1, ["snate", "snop"], ""),
    ("joze", "o_e", ["j", "o", "z", "e"], 1, ["jaze", "joz"], ""),
    ("fluze", "u_e", ["fl", "u", "z", "e"], 1, ["flaze", "fluz"], U_OO),
    ("trute", "u_e", ["tr", "u", "t", "e"], 1, ["trate", "trut"], U_OO),
    ("lufe", "u_e", ["l", "u", "f", "e"], 1, ["lafe", "luf"], U_OO),
    ("mume", "u_e", ["m", "u", "m", "e"], 1, ["mame", "mum"], ""),
    ("sluze", "u_e", ["sl", "u", "z", "e"], 1, ["slaze", "sluz"], U_OO),
]

# Sound spellings that the dictionary does not give (made-up words, and words whose sound the level fixes)
OVERRIDE = {
    "vote": "voʊt", "bote": "boʊt", "vite": "vaɪt", "broke": "bɹoʊk", "vroke": "vɹoʊk", "brike": "bɹaɪk",
    "vrave": "vɹeɪv", "brive": "bɹaɪv", "blaze": "bleɪz", "vlaze": "vleɪz", "blize": "blaɪz",
    "chose": "tʃoʊz", "shose": "ʃoʊz", "chise": "tʃaɪz", "fram": "fɹæm", "scab": "skæb", "wag": "wæg",
    "wade": "weɪd", "gab": "gæb", "dam": "dæm", "tide": "taɪd", "trip": "tɹɪp", "skip": "skɪp",
    "shade": "ʃeɪd", "wipe": "waɪp", "fib": "fɪb", "sag": "sæg", "base": "beɪs", "rob": "ɹɑb",
    "stog": "stɑg", "smog": "smɑg", "spam": "spæm", "mum": "mʌm", "nib": "nɪb", "snide": "snaɪd",
}
# Rune sound spellings, written out so a made-up word is never read by a rule of thumb
RUNE_IPA = {
    "frafe": "fɹeɪf", "dafe": "deɪf", "clale": "kleɪl", "snade": "sneɪd", "prane": "pɹeɪn", "spame": "speɪm",
    "smipe": "smaɪp", "plipe": "plaɪp", "sife": "saɪf", "spime": "spaɪm", "nibe": "naɪb", "crife": "kɹaɪf",
    "bofe": "boʊf", "drode": "dɹoʊd", "plone": "ploʊn", "snofe": "snoʊf", "snote": "snoʊt", "joze": "dʒoʊz",
    "fluze": "fluːz", "trute": "tɹuːt", "lufe": "luːf", "mume": "mjuːm", "sluze": "sluːz",
    "frife": "fɹaɪf", "fraf": "fɹæf", "dife": "daɪf", "daf": "dæf", "clile": "klaɪl", "clal": "klæl",
    "snad": "snæd", "prine": "pɹaɪn", "pran": "pɹæn", "spome": "spoʊm",
    "smape": "smeɪp", "smip": "smɪp", "plape": "pleɪp", "plip": "plɪp", "sofe": "soʊf", "sif": "sɪf",
    "speme": "spiːm", "spim": "spɪm", "nabe": "neɪb", "crafe": "kɹeɪf", "crif": "kɹɪf",
    "bafe": "beɪf", "bof": "bɑf", "drade": "dɹeɪd", "drod": "dɹɑd", "plune": "pluːn", "plon": "plɑn",
    "snafe": "sneɪf", "snof": "snɑf", "snate": "sneɪt", "snop": "snɑp", "jaze": "dʒeɪz", "joz": "dʒɑz",
    "flaze": "fleɪz", "fluz": "flʌz", "trate": "tɹeɪt", "trut": "tɹʌt", "lafe": "leɪf", "luf": "lʌf",
    "mame": "meɪm", "slaze": "sleɪz", "sluz": "slʌz",
}
CHOICE_OVERRIDE = {**OVERRIDE, **RUNE_IPA}


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    real, runes = [], []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        for f in fl.split():
            if f == "c":
                e["cognate"] = True
            else:
                e["vowelSound"] = f
        real.append(e)
    for (w, p, t, idx, o, vs) in RUNES:
        e = dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w)
        if vs:
            e["vowelSound"] = vs
        runes.append(e)
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    # the two built levels after W3-L3 are read with the planned-level checks, as for the earlier lists
    for lid in ("w3-l4", "w3-l5"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = plan_lv[lid]["teaches"]
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w3", num=6, name=LEVEL_NAME, vowels=["a_e", "i_e", "o_e", "u_e"],
                                 teaches=[], plan=True, world=3, realWords=real, runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss"):
            continue
        d["levels"][lv["id"]] = dict(worldId=f"w{lv['world']}", num=0, name=lv["name"], vowels=lv["locks"],
                                     teaches=lv["teaches"], plan=True, world=lv["world"], realWords=lv["realWords"],
                                     runes=lv["runes"], swapSets=lv["swapSets"])
        d["order"].append(lv["id"])
    d["heart"] = plan["heart"]
    return d, real, runes


def sound_spelling(w, cmu):
    """Sound spelling for a clip: the dictionary, else a silent e rule for made-up words, else letters."""
    import w3l4_list as L4
    if w in CHOICE_OVERRIDE:
        return CHOICE_OVERRIDE[w]
    x = L4.cmu_ipa(w, cmu)
    return x or L4.letters_ipa(w)


def main():
    studio_dump = os.path.join(WORK, "studio_words.json")
    d, real, runes = build(studio_dump)
    out = os.path.join(WORK, "studio_words_w3boss.json")
    json.dump(d, open(out, "w", encoding="utf-8"), indent=1)
    man = json.load(open(os.path.join(STUDIO, "public/assets/audio/words/manifest.json")))["en"]
    import cmudict
    cmu = cmudict.dict()
    new_words = [e["w"] for e in real if e["w"] not in man]
    seen = set(new_words)
    choices = []
    for e in real:
        for x in e["options"]:
            if x not in man and x not in seen:
                seen.add(x)
                choices.append(x)
    rn = [e["w"] for e in runes if e["w"] not in man]
    seen |= set(rn)
    rch = []
    for e in runes:
        for x in e["options"]:
            if x not in man and x not in seen:
                seen.add(x)
                rch.append(x)
    need = new_words + choices + rn + rch
    print("Real words: %d. Runes: %d." % (len(real), len(runes)))
    print("New clips: %d (words %d, choices %d, runes %d, rune choices %d)" %
          (len(need), len(new_words), len(choices), len(rn), len(rch)))
    add = {x: sound_spelling(x, cmu) for x in need}
    ipa_path = os.path.join(ROOT, "docs", "drafts", "w3boss-word-ipa.json")
    if "--ipa" in sys.argv:
        ipa_path = sys.argv[sys.argv.index("--ipa") + 1]
    existing = json.load(open(os.path.join(ROOT, "docs", "word-ipa.json"), encoding="utf-8"))
    add = {k: v for k, v in add.items() if k not in existing}
    os.makedirs(os.path.dirname(ipa_path), exist_ok=True)
    body = ",\n".join("%s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                      for k, v in add.items())
    open(ipa_path, "w", encoding="utf-8").write("{\n" + body + "\n}\n")
    print("Sound spellings written to", ipa_path, "(%d entries)" % len(add))
    if "--prompt" in sys.argv:
        print(prompt_words(real, runes))
        print("\nWORDS:", ", ".join(new_words), "(%d)" % len(new_words))
        print("CHOICES:", ", ".join(choices), "(%d)" % len(choices))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"), out])


def prompt_words(real, runes):
    lines = []
    for grp in (real, runes):
        for e in grp:
            t = "[" + ",".join(e["tiles"]) + "]"
            row = "   %-7s %-5s %-22s %d [%s, %s]" % (e["w"], e["pattern"], t, e["targetTileIdx"], e["options"][0], e["options"][1])
            if e.get("es"):
                row += "  " + e["es"]
            extra = []
            if e.get("cognate"):
                extra.append("cognate")
            if e.get("vowelSound"):
                extra.append("vowelSound '%s'" % e["vowelSound"])
            if extra:
                row += "   (" + ", ".join(extra) + ")"
            lines.append(row)
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
