"""W4-L1 Saltglass Shore word list (Claude, Dec 10, prompt S-159). The first World 4 level: long e and long a vowel
teams (ee, ea, ai, ay). Adds it to the Studio dump after w3-l6, adds every planned level after it (so a rune that is a
real word later in the game is caught), runs word_check.py on the result, lists the clips missing from the word
manifest, and writes the sound spelling of every new clip. Pool from docs/WORD-PLAN.md (tiles from word-plan.json).

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w4l1_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-159/w4l1-words.ts.
Paths: RR_WORK (default /home/claude/tests), RR_STUDIO (default /home/claude/jimmaoscott-lang/rift-runners-studio).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)

LEVEL_ID = "w4-l1"
LEVEL_NAME = "Saltglass Shore"
# vowelSound: the long vowel each team says (ee and ea say long e, ai and ay say long a). The tile plays that clip.
VS = {"ee": "e_e", "ea": "e_e", "ai": "a_e", "ay": "a_e"}

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags (c = cognate)
# Near choice: the short vowel (or the team's other sound) in the same frame, so the team is what is heard.
# Required Spanish swap sets (WORD-PLAN.md): reach, teach (sh/ch), bay (b/v), need, feel, keep, free, three (long e / short i).
REAL = [
    # ee
    ("see", "ee", ["s", "ee"], 1, ["sip", "say"], "ver", ""),
    ("need", "ee", ["n", "ee", "d"], 1, ["nid", "noad"], "necesitar", ""),
    ("feel", "ee", ["f", "ee", "l"], 1, ["fil", "foal"], "sentir", ""),
    ("keep", "ee", ["k", "ee", "p"], 1, ["kip", "koop"], "guardar o mantener", ""),
    ("free", "ee", ["fr", "ee"], 1, ["fri", "froa"], "libre o gratis", ""),
    ("three", "ee", ["thr", "ee"], 1, ["thri", "throa"], "tres", ""),
    ("tree", "ee", ["tr", "ee"], 1, ["trip", "tray"], "árbol", ""),
    ("green", "ee", ["gr", "ee", "n"], 1, ["grin", "grain"], "verde", ""),
    ("deep", "ee", ["d", "ee", "p"], 1, ["dip", "dap"], "profundo", ""),
    ("sleep", "ee", ["sl", "ee", "p"], 1, ["slip", "slap"], "dormir", ""),
    ("speed", "ee", ["sp", "ee", "d"], 1, ["sped", "spud"], "velocidad", ""),
    ("street", "ee", ["str", "ee", "t"], 1, ["strut", "strait"], "calle", ""),
    ("steel", "ee", ["st", "ee", "l"], 1, ["still", "stale"], "acero", ""),
    ("wheel", "ee", ["wh", "ee", "l"], 1, ["whale", "whip"], "rueda", ""),
    ("sweep", "ee", ["sw", "ee", "p"], 1, ["swap", "swipe"], "barrer", ""),
    # ea
    ("each", "ea", ["ea", "ch"], 0, ["itch", "etch"], "cada", ""),
    ("team", "ea", ["t", "ea", "m"], 1, ["tame", "tum"], "equipo", ""),
    ("please", "ea", ["pl", "ea", "se"], 1, ["place", "plus"], "por favor", ""),
    ("east", "ea", ["ea", "st"], 0, ["ist", "oast"], "este (el punto cardinal)", ""),
    ("eat", "ea", ["ea", "t"], 0, ["it", "ate"], "comer", ""),
    ("sea", "ea", ["s", "ea"], 1, ["say", "sip"], "mar", ""),
    ("speak", "ea", ["sp", "ea", "k"], 1, ["spike", "spoke"], "hablar", ""),
    ("clean", "ea", ["cl", "ea", "n"], 1, ["clan", "clone"], "limpio o limpiar", ""),
    ("reach", "ea", ["r", "ea", "ch"], 1, ["reash", "roach"], "alcanzar", ""),
    ("dream", "ea", ["dr", "ea", "m"], 1, ["drum", "dram"], "sueño o soñar", ""),
    ("heat", "ea", ["h", "ea", "t"], 1, ["hit", "hate"], "calor", ""),
    ("seat", "ea", ["s", "ea", "t"], 1, ["sit", "set"], "asiento", ""),
    ("steam", "ea", ["st", "ea", "m"], 1, ["stem", "stomp"], "vapor", ""),
    ("teach", "ea", ["t", "ea", "ch"], 1, ["teash", "toach"], "enseñar", ""),
    ("least", "ea", ["l", "ea", "st"], 1, ["list", "last"], "lo menos", ""),
    # ai
    ("wait", "ai", ["w", "ai", "t"], 1, ["wet", "wit"], "esperar", ""),
    ("main", "ai", ["m", "ai", "n"], 1, ["man", "moan"], "principal", ""),
    ("paid", "ai", ["p", "ai", "d"], 1, ["pad", "pod"], "pagó o pagado", ""),
    ("pain", "ai", ["p", "ai", "n"], 1, ["pan", "pine"], "dolor", ""),
    ("train", "ai", ["tr", "ai", "n"], 1, ["trap", "trine"], "tren o entrenar", "c"),
    ("claim", "ai", ["cl", "ai", "m"], 1, ["clam", "clime"], "reclamar", ""),
    ("brain", "ai", ["br", "ai", "n"], 1, ["bran", "brine"], "cerebro", ""),
    ("chain", "ai", ["ch", "ai", "n"], 1, ["chin", "chant"], "cadena", ""),
    ("rain", "ai", ["r", "ai", "n"], 1, ["ran", "run"], "lluvia", ""),
    ("paint", "ai", ["p", "ai", "n", "t"], 1, ["pant", "punt"], "pintura o pintar", ""),
    ("trail", "ai", ["tr", "ai", "l"], 1, ["trill", "troll"], "sendero", ""),
    ("plain", "ai", ["pl", "ai", "n"], 1, ["plan", "plum"], "sencillo o llanura", ""),
    ("sail", "ai", ["s", "ai", "l"], 1, ["sell", "sill"], "vela o navegar", ""),
    ("grain", "ai", ["gr", "ai", "n"], 1, ["gran", "grin"], "grano", ""),
    ("faith", "ai", ["f", "ai", "th"], 1, ["fath", "fith"], "fe", ""),
    # ay
    ("way", "ay", ["w", "ay"], 1, ["wee", "wet"], "camino o manera", ""),
    ("may", "ay", ["m", "ay"], 1, ["me", "mat"], "poder (quizás)", ""),
    ("day", "ay", ["d", "ay"], 1, ["dee", "dot"], "día", ""),
    ("say", "ay", ["s", "ay"], 1, ["see", "sad"], "decir", ""),
    ("play", "ay", ["pl", "ay"], 1, ["plea", "plan"], "jugar", ""),
    ("pay", "ay", ["p", "ay"], 1, ["pea", "pat"], "pagar", ""),
    ("stay", "ay", ["st", "ay"], 1, ["step", "stab"], "quedarse", ""),
    ("gray", "ay", ["gr", "ay"], 1, ["grab", "greet"], "gris", ""),
    ("bay", "ay", ["b", "ay"], 1, ["vay", "bee"], "bahía", ""),
    ("clay", "ay", ["cl", "ay"], 1, ["clap", "clot"], "arcilla o barro", ""),
    ("spray", "ay", ["spr", "ay"], 1, ["sprat", "spree"], "rociar", ""),
    ("tray", "ay", ["tr", "ay"], 1, ["trap", "tree"], "bandeja", ""),
    ("stray", "ay", ["str", "ay"], 1, ["strap", "street"], "perdido o callejero", ""),
    ("sway", "ay", ["sw", "ay"], 1, ["swap", "sweet"], "balancearse", ""),
    ("ray", "ay", ["r", "ay"], 1, ["rat", "reel"], "rayo", ""),
]
# rune, pattern, tiles, target tile index, [near, far]
RUNES = [
    ("preef", "ee", ["pr", "ee", "f"], 1, ["prif", "prof"]),
    ("speeth", "ee", ["sp", "ee", "th"], 1, ["spith", "spoth"]),
    ("cleem", "ee", ["cl", "ee", "m"], 1, ["clim", "clam"]),
    ("gleeb", "ee", ["gl", "ee", "b"], 1, ["glib", "glab"]),
    ("seef", "ee", ["s", "ee", "f"], 1, ["sif", "saf"]),
    ("deech", "ee", ["d", "ee", "ch"], 1, ["dich", "doch"]),
    ("dreet", "ee", ["dr", "ee", "t"], 1, ["drit", "drot"]),
    ("sneel", "ee", ["sn", "ee", "l"], 1, ["snil", "snal"]),
    ("cleet", "ee", ["cl", "ee", "t"], 1, ["clet", "clot"]),
    ("fleech", "ee", ["fl", "ee", "ch"], 1, ["flich", "floch"]),
    ("greesh", "ee", ["gr", "ee", "sh"], 1, ["grish", "grosh"]),
    ("claid", "ai", ["cl", "ai", "d"], 1, ["clad", "clid"]),
    ("plaip", "ai", ["pl", "ai", "p"], 1, ["plap", "plip"]),
    ("zail", "ai", ["z", "ai", "l"], 1, ["zal", "zil"]),
    ("snaist", "ai", ["sn", "ai", "st"], 1, ["snast", "snist"]),
    ("zaik", "ai", ["z", "ai", "k"], 1, ["zak", "zik"]),
    ("craim", "ai", ["cr", "ai", "m"], 1, ["cram", "crum"]),
    ("saip", "ai", ["s", "ai", "p"], 1, ["sap", "sop"]),
    ("slaist", "ai", ["sl", "ai", "st"], 1, ["slast", "slist"]),
    ("staist", "ai", ["st", "ai", "st"], 1, ["stast", "stist"]),
]
# Sound spellings for made-up words and choices the dictionary does not have.
OVERRIDE = {
    "nid": "nɪd", "noad": "noʊd", "fil": "fɪl", "kip": "kɪp", "koop": "kup", "fri": "fɹɪ", "froa": "fɹoʊ",
    "thri": "θɹɪ", "throa": "θɹoʊ", "dap": "dæp", "strut": "stɹʌt", "tum": "tʌm", "ist": "ɪst", "oast": "oʊst",
    "reash": "ɹiʃ", "teash": "tiʃ", "toach": "toʊtʃ", "dram": "dɹæm", "fath": "fæθ", "fith": "fɪθ",
    "dee": "di", "vay": "veɪ", "trine": "tɹaɪn", "clime": "klaɪm", "spud": "spʌd", "sprat": "spɹæt",
    "preef": "pɹif", "prif": "pɹɪf", "prof": "pɹɑf", "speeth": "spiθ", "spith": "spɪθ", "spoth": "spɑθ",
    "cleem": "klim", "clim": "klɪm", "gleeb": "glib", "glab": "glæb", "seef": "sif", "sif": "sɪf", "saf": "sæf",
    "deech": "ditʃ", "dich": "dɪtʃ", "doch": "dɑtʃ", "dreet": "dɹit", "drit": "dɹɪt", "drot": "dɹɑt",
    "sneel": "snil", "snil": "snɪl", "snal": "snæl", "cleet": "klit", "clet": "klɛt", "fleech": "flitʃ",
    "flich": "flɪtʃ", "floch": "flɑtʃ", "greesh": "gɹiʃ", "grish": "gɹɪʃ", "grosh": "gɹɑʃ", "claid": "kleɪd",
    "clid": "klɪd", "plaip": "pleɪp", "plap": "plæp", "plip": "plɪp", "zail": "zeɪl", "zal": "zæl",
    "zil": "zɪl", "snaist": "sneɪst", "snast": "snæst", "snist": "snɪst", "zaik": "zeɪk", "zak": "zæk",
    "zik": "zɪk", "craim": "kɹeɪm", "crum": "kɹʌm", "saip": "seɪp", "sop": "sɑp", "slaist": "sleɪst",
    "slast": "slæst", "slist": "slɪst", "staist": "steɪst", "stast": "stæst", "stist": "stɪst",
}


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    real, runes = [], []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        if "c" in fl.split():
            e["cognate"] = True
        e["vowelSound"] = VS[p]
        real.append(e)
    for (w, p, t, idx, o) in RUNES:
        runes.append(dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w,
                          vowelSound=VS[p]))
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    for lid in ("w3-l4", "w3-l5", "w3-l6"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w4", num=1, name=LEVEL_NAME, vowels=["ee", "ea", "ai", "ay"],
                                 teaches=plan_lv[LEVEL_ID]["teaches"], plan=True, world=4, realWords=real,
                                 runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", LEVEL_ID):
            continue
        d["levels"][lv["id"]] = dict(worldId=f"w{lv['world']}", num=0, name=lv["name"], vowels=lv["locks"],
                                     teaches=lv["teaches"], plan=True, world=lv["world"], realWords=lv["realWords"],
                                     runes=lv["runes"], swapSets=lv["swapSets"])
        d["order"].append(lv["id"])
    d["heart"] = plan["heart"]
    return d, real, runes


def sound_spelling(w, cmu):
    import w3l4_list as L4
    if w in OVERRIDE:
        return OVERRIDE[w]
    return L4.cmu_ipa(w, cmu) or L4.letters_ipa(w)


def ts_rows(real, runes):
    def row(e):
        parts = ["w: '%s'" % e["w"], "kind: '%s'" % e["kind"], "pattern: '%s'" % e["pattern"],
                 "tiles: [%s]" % ", ".join("'%s'" % t for t in e["tiles"]), "targetTileIdx: %d" % e["targetTileIdx"],
                 "options: [%s]" % ", ".join("'%s'" % o for o in e["options"])]
        if e["kind"] == "real":
            parts.append("es: %s" % json.dumps(e["es"], ensure_ascii=False).replace('"', "'"))
            if e.get("cognate"):
                parts.append("cognate: true")
        else:
            parts.append("azureRef: '%s'" % e["w"])
        parts.append("vowelSound: '%s'" % e["vowelSound"])
        return "  { " + ", ".join(parts) + " },"
    out = ["// S-159: World 4 Level 1, Saltglass Shore. Long e and long a vowel teams (ee, ea, ai, ay). Claude, Dec 10.",
           "// Written by tools/studio-tests/w4l1_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W4_L1_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W4_L1_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w4l1.json")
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
    ipa_path = os.path.join(ROOT, "docs", "drafts", "w4l1-word-ipa.json")
    if "--ipa" in sys.argv:
        ipa_path = sys.argv[sys.argv.index("--ipa") + 1]
    existing = json.load(open(os.path.join(ROOT, "docs", "word-ipa.json"), encoding="utf-8"))
    add = {x: sound_spelling(x, cmu) for x in need if x not in existing}
    os.makedirs(os.path.dirname(ipa_path), exist_ok=True)
    body = ",\n".join("%s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                      for k, v in add.items())
    open(ipa_path, "w", encoding="utf-8").write("{\n" + body + "\n}\n")
    print("Sound spellings written to", ipa_path, "(%d entries)" % len(add))
    if "--ts" in sys.argv:
        p = os.path.join(ROOT, "studio-code", "S-159", "w4l1-words.ts")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(ts_rows(real, runes))
        print("Wrote", p)
    if "--prompt" in sys.argv:
        print("\nWORDS:", ", ".join(new_words), "(%d)" % len(new_words))
        print("CHOICES:", ", ".join(choices), "(%d)" % len(choices))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"), out])


if __name__ == "__main__":
    sys.exit(main())
