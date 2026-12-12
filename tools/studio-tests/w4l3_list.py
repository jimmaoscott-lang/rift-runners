"""W4-L3 Siren Reef word list (Claude, Dec 12, prompt S-175). Vowel teams oi and oy (coin, boy), aw and au (saw,
haul), and silent k and w (know, wrap) taught with no lock. Adds it to the Studio dump after w4-l1, adds every planned level after it (so a
rune that is a real word later in the game is caught), runs word_check.py on the result, lists the clips missing from
the word manifest, and writes the sound spelling of every new clip. Pool from docs/WORD-PLAN.md (tiles from
word-plan.json).

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w4l3_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-175/w4l3-words.ts.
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

LEVEL_ID = "w4-l3"
LEVEL_NUM = 3
LEVEL_NAME = "Siren Reef"
LOCKS = ["oi", "oy", "aw", "au"]
OUT_TS = os.path.join("studio-code", "S-175", "w4l3-words.ts")
IPA_OUT = "w4l3-word-ipa.json"
# vowelSound: the sound each team says, and the clip its tile plays: oi and oy say oi (new clip snd:oi), aw and au say
# aw (new clip snd:aw). The kn and wr review words carry the sound of their vowel tile (know o_e, knee e_e, knight i_e,
# write i_e; short vowels need none), so the tile and the speech check want the right vowel.
VS = {"oi": "oi", "oy": "oi", "aw": "aw", "au": "aw"}
KNWR_VS = {"know": "o_e", "knee": "e_e", "kneel": "e_e", "knight": "i_e", "write": "i_e"}

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags (c = cognate)
# Near choice: the team's likely misreading in the same frame (oi read as a plain o; aw and au read as ow, never short
# o, since cot and caught sound alike for many students); kn and wr words keep the silent letter and change the vowel.
# Required Spanish swap sets (WORD-PLAN.md): choice, shawl (sh/ch); boil, boy, vault (b/v); wreck, wrist (i/e); knot,
# knock (a/o); knee, kneel (long e/short i).
REAL = [
    # oi
    ("point", "oi", ["p", "oi", "n", "t"], 1, ["pont", "paint"], "punto o señalar", ""),
    ("oil", "oi", ["oi", "l"], 0, ["ole", "eel"], "aceite", ""),
    ("choice", "oi", ["ch", "oi", "ce"], 1, ["shoice", "cheece"], "elección", ""),
    ("voice", "oi", ["v", "oi", "ce"], 1, ["vose", "vice"], "voz", ""),
    ("join", "oi", ["j", "oi", "n"], 1, ["jone", "jean"], "unirse", ""),
    ("joint", "oi", ["j", "oi", "n", "t"], 1, ["jont", "jaint"], "articulación o unión", ""),
    ("noise", "oi", ["n", "oi", "se"], 1, ["nose", "niece"], "ruido", ""),
    ("soil", "oi", ["s", "oi", "l"], 1, ["sole", "seal"], "tierra o suelo", ""),
    ("coin", "oi", ["c", "oi", "n"], 1, ["cone", "keen"], "moneda", ""),
    ("boil", "oi", ["b", "oi", "l"], 1, ["voil", "bail"], "hervir", ""),
    ("spoil", "oi", ["sp", "oi", "l"], 1, ["spole", "spail"], "echar a perder", ""),
    ("foil", "oi", ["f", "oi", "l"], 1, ["foal", "feel"], "papel de aluminio o frustrar", ""),
    ("coil", "oi", ["c", "oi", "l"], 1, ["coal", "keel"], "espiral o enrollar", ""),
    ("hoist", "oi", ["h", "oi", "st"], 1, ["host", "heist"], "izar o levantar", ""),
    # oy
    ("boy", "oy", ["b", "oy"], 1, ["voy", "bee"], "niño o chico", ""),
    ("joy", "oy", ["j", "oy"], 1, ["joe", "jay"], "alegría", ""),
    ("toy", "oy", ["t", "oy"], 1, ["toe", "tea"], "juguete", ""),
    ("soy", "oy", ["s", "oy"], 1, ["soe", "see"], "soya", ""),
    ("ploy", "oy", ["pl", "oy"], 1, ["ploe", "play"], "truco", ""),
    ("coy", "oy", ["c", "oy"], 1, ["coe", "key"], "tímido", ""),
    # aw
    ("law", "aw", ["l", "aw"], 1, ["lou", "lay"], "ley", ""),
    ("saw", "aw", ["s", "aw"], 1, ["sou", "say"], "vio o sierra", ""),
    ("draw", "aw", ["dr", "aw"], 1, ["drou", "dray"], "dibujar", ""),
    ("raw", "aw", ["r", "aw"], 1, ["rou", "ray"], "crudo", ""),
    ("dawn", "aw", ["d", "aw", "n"], 1, ["down", "dean"], "amanecer", ""),
    ("straw", "aw", ["str", "aw"], 1, ["strou", "stray"], "paja o popote", ""),
    ("jaw", "aw", ["j", "aw"], 1, ["jou", "jay"], "mandíbula", ""),
    ("lawn", "aw", ["l", "aw", "n"], 1, ["lain", "lean"], "césped", ""),
    ("hawk", "aw", ["h", "aw", "k"], 1, ["houk", "hake"], "halcón", ""),
    ("crawl", "aw", ["cr", "aw", "l"], 1, ["croul", "creel"], "gatear o arrastrarse", ""),
    ("claw", "aw", ["cl", "aw"], 1, ["clou", "clay"], "garra", ""),
    ("paw", "aw", ["p", "aw"], 1, ["pou", "pay"], "pata", ""),
    ("flaw", "aw", ["fl", "aw"], 1, ["flou", "flay"], "defecto", ""),
    ("yawn", "aw", ["y", "aw", "n"], 1, ["yane", "yeen"], "bostezo o bostezar", ""),
    ("drawn", "aw", ["dr", "aw", "n"], 1, ["droun", "drain"], "dibujado", ""),
    ("shawl", "aw", ["sh", "aw", "l"], 1, ["chawl", "sheel"], "chal", ""),
    ("thaw", "aw", ["th", "aw"], 1, ["thoe", "thee"], "derretir o deshielo", ""),
    # au
    ("cause", "au", ["c", "au", "se"], 1, ["cows", "case"], "causa", "c"),
    ("launch", "au", ["l", "au", "n", "ch"], 1, ["lounch", "lunch"], "lanzar", ""),
    ("fault", "au", ["f", "au", "lt"], 1, ["fout", "felt"], "culpa o falta", "c"),
    ("fraud", "au", ["fr", "au", "d"], 1, ["froud", "freed"], "fraude", "c"),
    ("sauce", "au", ["s", "au", "ce"], 1, ["souce", "seece"], "salsa", ""),
    ("pause", "au", ["p", "au", "se"], 1, ["pows", "pays"], "pausa", "c"),
    ("clause", "au", ["cl", "au", "se"], 1, ["clows", "clays"], "cláusula", ""),
    ("vault", "au", ["v", "au", "lt"], 1, ["bault", "veelt"], "bóveda", ""),
    ("haul", "au", ["h", "au", "l"], 1, ["howl", "hail"], "arrastrar o cargar", ""),
    ("haunt", "au", ["h", "au", "n", "t"], 1, ["hount", "hint"], "embrujar o rondar", ""),
    ("taunt", "au", ["t", "au", "n", "t"], 1, ["tount", "tent"], "burla o burlarse", ""),
    # review: silent k and w (kn and wr); the target tile is the kn or wr tile
    ("know", "kn_wr", ["kn", "ow"], 0, ["knay", "knee"], "saber o conocer", ""),
    ("knot", "kn_wr", ["kn", "o", "t"], 0, ["knat", "knit"], "nudo", ""),
    ("knock", "kn_wr", ["kn", "o", "ck"], 0, ["knack", "knick"], "tocar (la puerta) o golpe", ""),
    ("knee", "kn_wr", ["kn", "ee"], 0, ["kni", "knoa"], "rodilla", ""),
    ("wrap", "kn_wr", ["wr", "a", "p"], 0, ["wrip", "wrop"], "envolver", ""),
    ("wreck", "kn_wr", ["wr", "e", "ck"], 0, ["wrick", "wrock"], "naufragio o destrozar", ""),
    ("write", "kn_wr", ["wr", "i", "t", "e"], 0, ["wrote", "wrate"], "escribir", ""),
    ("wrong", "kn_wr", ["wr", "o", "ng"], 0, ["wring", "wrang"], "incorrecto", ""),
    ("knight", "kn_wr", ["kn", "igh", "t"], 0, ["knit", "knote"], "caballero", ""),
    ("wrist", "kn_wr", ["wr", "i", "st"], 0, ["wrest", "wrast"], "muñeca (de la mano)", ""),
    ("kneel", "kn_wr", ["kn", "ee", "l"], 0, ["knil", "knoal"], "arrodillarse", ""),
]
# rune, pattern, tiles, target tile index, [near, far]. No kn or wr runes (taught with no lock).
RUNES = [
    ("foit", "oi", ["f", "oi", "t"], 1, ["fote", "fate"]),
    ("spoit", "oi", ["sp", "oi", "t"], 1, ["spote", "spate"]),
    ("ploin", "oi", ["pl", "oi", "n"], 1, ["plone", "plane"]),
    ("foid", "oi", ["f", "oi", "d"], 1, ["fode", "fade"]),
    ("zoip", "oi", ["z", "oi", "p"], 1, ["zope", "zape"]),
    ("smoit", "oi", ["sm", "oi", "t"], 1, ["smote", "smate"]),
    ("smoy", "oy", ["sm", "oy"], 1, ["smoe", "smay"]),
    ("thoy", "oy", ["th", "oy"], 1, ["thoa", "thay"]),
    ("sloy", "oy", ["sl", "oy"], 1, ["sloe", "slay"]),
    ("shoy", "oy", ["sh", "oy"], 1, ["shoa", "shay"]),
    ("droy", "oy", ["dr", "oy"], 1, ["droe", "dray"]),
    ("gloy", "oy", ["gl", "oy"], 1, ["gloe", "glay"]),
    ("plawk", "aw", ["pl", "aw", "k"], 1, ["plouk", "plake"]),
    ("blawl", "aw", ["bl", "aw", "l"], 1, ["bloul", "blail"]),
    ("trawk", "aw", ["tr", "aw", "k"], 1, ["trouk", "trake"]),
    ("drawk", "aw", ["dr", "aw", "k"], 1, ["drouk", "draik"]),
    ("glawp", "aw", ["gl", "aw", "p"], 1, ["gloup", "glape"]),
    ("vawl", "aw", ["v", "aw", "l"], 1, ["voul", "vail"]),
    ("vaul", "au", ["v", "au", "l"], 1, ["vole", "veel"]),
    ("bauth", "au", ["b", "au", "th"], 1, ["bouth", "baith"]),
    ("glaut", "au", ["gl", "au", "t"], 1, ["glout", "glate"]),
    ("zauch", "au", ["z", "au", "ch"], 1, ["zouch", "zaich"]),
    ("staun", "au", ["st", "au", "n"], 1, ["stoun", "stain"]),
]
# Sound spellings for made-up words and choices (and choices whose spelling a voice might misread).
OVERRIDE = {
    "pont": "pɑnt", "vole": "voʊl", "ole": "oʊl", "shoice": "ʃɔɪs", "cheece": "tʃis", "vose": "voʊs", "jone": "dʒoʊn", "jont": "dʒɑnt",
    "jaint": "dʒeɪnt", "spole": "spoʊl", "spail": "speɪl", "voil": "vɔɪl", "voy": "vɔɪ", "soe": "soʊ", "ploe": "ploʊ",
    "coe": "koʊ", "lou": "laʊ", "sou": "saʊ", "drou": "dɹaʊ", "rou": "ɹaʊ", "strou": "stɹaʊ", "jou": "dʒaʊ",
    "houk": "haʊk", "croul": "kɹaʊl", "clou": "klaʊ", "pou": "paʊ", "flou": "flaʊ", "yane": "jeɪn", "yeen": "jin",
    "droun": "dɹaʊn", "chawl": "tʃɔl", "sheel": "ʃil", "thoe": "θoʊ", "thee": "θi", "cows": "kaʊz", "lounch": "laʊntʃ",
    "fout": "faʊt", "froud": "fɹaʊd", "souce": "saʊs", "seece": "sis", "pows": "paʊz", "clows": "klaʊz",
    "bault": "bɔlt", "veelt": "vilt", "hount": "haʊnt", "tount": "taʊnt", "knay": "neɪ", "knat": "næt", "knit": "nɪt",
    "knack": "næk", "knick": "nɪk", "kni": "nɪ", "knoa": "noʊ", "wrip": "ɹɪp", "wrop": "ɹɑp", "wrick": "ɹɪk",
    "wrock": "ɹɑk", "wrate": "ɹeɪt", "wrang": "ɹæŋ", "knote": "noʊt", "wrest": "ɹɛst", "wrast": "ɹæst", "knil": "nɪl",
    "knoal": "noʊl",
    "foit": "fɔɪt", "fote": "foʊt", "spoit": "spɔɪt", "spote": "spoʊt", "spate": "speɪt", "ploin": "plɔɪn",
    "plone": "ploʊn", "foid": "fɔɪd", "fode": "foʊd", "zoip": "zɔɪp", "zope": "zoʊp", "zape": "zeɪp", "smoit": "smɔɪt",
    "smote": "smoʊt", "smate": "smeɪt", "smoy": "smɔɪ", "smoe": "smoʊ", "smay": "smeɪ", "thoy": "θɔɪ", "thoa": "θoʊ",
    "thay": "θeɪ", "sloy": "slɔɪ", "shoy": "ʃɔɪ", "shoa": "ʃoʊ", "shay": "ʃeɪ", "droy": "dɹɔɪ", "droe": "dɹoʊ",
    "gloy": "glɔɪ", "gloe": "gloʊ", "glay": "gleɪ", "plawk": "plɔk", "plouk": "plaʊk", "plake": "pleɪk",
    "blawl": "blɔl", "bloul": "blaʊl", "blail": "bleɪl", "trawk": "tɹɔk", "trouk": "tɹaʊk", "trake": "tɹeɪk",
    "drawk": "dɹɔk", "drouk": "dɹaʊk", "draik": "dɹeɪk", "glawp": "glɔp", "gloup": "glaʊp", "glape": "gleɪp",
    "vawl": "vɔl", "voul": "vaʊl", "vail": "veɪl", "vaul": "vɔl", "veel": "vil", "bauth": "bɔθ", "bouth": "baʊθ",
    "baith": "beɪθ", "glaut": "glɔt", "glout": "glaʊt", "glate": "gleɪt", "zauch": "zɔtʃ", "zouch": "zaʊtʃ",
    "zaich": "zeɪtʃ", "staun": "stɔn", "stoun": "staʊn",
}


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    real, runes = [], []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        if "c" in fl.split():
            e["cognate"] = True
        if p in VS:
            e["vowelSound"] = VS[p]
        elif w in KNWR_VS:
            e["vowelSound"] = KNWR_VS[w]
        real.append(e)
    for (w, p, t, idx, o) in RUNES:
        runes.append(dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w,
                          vowelSound=VS[p]))
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    for lid in ("w3-l4", "w3-l5", "w3-l6", "w4-l1", "w4-l2"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    for lid in ("w4-l1", "w4-l2"):
        d["levels"][lid]["world"] = 4
        d["levels"][lid]["teaches"] = plan_lv[lid]["teaches"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w4", num=LEVEL_NUM, name=LEVEL_NAME, vowels=LOCKS,
                                 teaches=plan_lv[LEVEL_ID]["teaches"], plan=True, world=4, realWords=real,
                                 runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", "w4-l1", "w4-l2", LEVEL_ID):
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
        if e.get("vowelSound"):
            parts.append("vowelSound: '%s'" % e["vowelSound"])
        return "  { " + ", ".join(parts) + " },"
    out = ["// Written by tools/studio-tests/w4l3_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W4_L3_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W4_L3_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w4l3.json")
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
    ipa_path = os.path.join(ROOT, "docs", "drafts", IPA_OUT)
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
        p = os.path.join(ROOT, OUT_TS)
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
