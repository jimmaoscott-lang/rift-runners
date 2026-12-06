"""W3-L5 The Silver Crown word list (Claude, Dec 6, prompt S-107). Adds it to the plan dump as level w3-l5, runs
word_check.py on the result, lists clips missing from the word manifest and (with --write-ipa) writes the IPA
for every new clip into docs/word-ipa.json. After S-107 is built, compare this list with the dumped w3-l5 level.

Run (after dump_words.ts and python3 -I tools/word_plan/build.py /home/claude/tests/studio_words.json):
  python3 -I tools/studio-tests/w3l5_list.py [--write-ipa] [--prompt]
  --prompt prints the word block and the clip lists for the S-107 prompt text.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w3l4_list as L4  # noqa: E402  (helpers: STUDIO, ROOT, cmu_ipa, letters_ipa)

ROOT = L4.ROOT
STUDIO = L4.STUDIO
SOFT_C, SOFT_G, LONG_I, LONG_O = "s", "j", "i_e", "o_e"

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags
# flags: c = cognate; s / j / i_e / o_e = vowelSound key (soft c, soft g, long i, long o)
REAL = [
    # soft c
    ("since", "soft_c", ["s", "i", "n", "ce"], 3, ["sink", "sing"], "desde que o puesto que", "s"),
    ("place", "soft_c", ["pl", "a", "c", "e"], 2, ["plate", "plan"], "lugar", "s"),
    ("face", "soft_c", ["f", "a", "c", "e"], 2, ["fake", "fate"], "cara", "s"),
    ("nice", "soft_c", ["n", "i", "c", "e"], 2, ["nick", "nine"], "agradable", "s"),
    ("chance", "soft_c", ["ch", "a", "n", "ce"], 3, ["chant", "chin"], "oportunidad", "s c"),
    ("price", "soft_c", ["pr", "i", "c", "e"], 2, ["prim", "prize"], "precio", "s"),
    ("space", "soft_c", ["sp", "a", "c", "e"], 2, ["spade", "spat"], "espacio", "s c"),
    ("race", "soft_c", ["r", "a", "c", "e"], 2, ["rack", "rate"], "carrera", "s"),
    ("ice", "soft_c", ["i", "c", "e"], 1, ["it", "ill"], "hielo", "s"),
    ("dance", "soft_c", ["d", "a", "n", "ce"], 3, ["dank", "dash"], "bailar", "s c"),
    ("twice", "soft_c", ["tw", "i", "c", "e"], 2, ["twig", "twine"], "dos veces", "s"),
    ("prince", "soft_c", ["pr", "i", "n", "ce"], 3, ["prink", "print"], "príncipe", "s c"),
    ("slice", "soft_c", ["sl", "i", "c", "e"], 2, ["slick", "slide"], "rebanada", "s"),
    ("fence", "soft_c", ["f", "e", "n", "ce"], 3, ["fend", "fell"], "cerca", "s"),
    # soft g
    ("age", "soft_g", ["a", "g", "e"], 1, ["ag", "ate"], "edad", "j"),
    ("page", "soft_g", ["p", "a", "g", "e"], 2, ["pag", "pale"], "página", "j c"),
    ("stage", "soft_g", ["st", "a", "g", "e"], 2, ["stag", "state"], "escenario", "j"),
    ("huge", "soft_g", ["h", "u", "g", "e"], 2, ["hug", "hut"], "enorme", "j"),
    ("judge", "soft_g", ["j", "u", "dge"], 2, ["jug", "jut"], "juez o juzgar", "j"),
    ("bridge", "soft_g", ["br", "i", "dge"], 2, ["brig", "brick"], "puente", "j"),
    ("edge", "soft_g", ["e", "dge"], 1, ["egg", "end"], "borde", "j"),
    ("cage", "soft_g", ["c", "a", "g", "e"], 2, ["cag", "cake"], "jaula", "j"),
    ("ridge", "soft_g", ["r", "i", "dge"], 2, ["rig", "rim"], "cresta", "j"),
    ("badge", "soft_g", ["b", "a", "dge"], 2, ["bag", "bat"], "insignia", "j"),
    ("ledge", "soft_g", ["l", "e", "dge"], 2, ["leg", "led"], "saliente o repisa", "j"),
    ("wedge", "soft_g", ["w", "e", "dge"], 2, ["web", "wet"], "cuña", "j"),
    ("plunge", "soft_g", ["pl", "u", "n", "ge"], 3, ["plug", "plum"], "zambullirse", "j"),
    # three-letter blends
    ("strong", "blend3", ["str", "o", "ng"], 0, ["strung", "song"], "fuerte", ""),
    ("spring", "blend3", ["spr", "i", "ng"], 0, ["sprang", "sing"], "primavera o resorte", ""),
    ("strike", "blend3", ["str", "i", "k", "e"], 0, ["stick", "stride"], "golpear o huelga", ""),
    ("split", "blend3", ["spl", "i", "t"], 0, ["spit", "slit"], "dividir o partir", ""),
    ("string", "blend3", ["str", "i", "ng"], 0, ["sting", "strung"], "cuerda o hilo", ""),
    ("strap", "blend3", ["str", "a", "p"], 0, ["trap", "strip"], "correa", ""),
    ("stretch", "blend3", ["str", "e", "tch"], 0, ["sketch", "stitch"], "estirar", ""),
    ("stroke", "blend3", ["str", "o", "k", "e"], 0, ["stoke", "stock"], "caricia o trazo", ""),
    ("scratch", "blend3", ["scr", "a", "tch"], 0, ["scrap", "catch"], "rasguñar o rascar", ""),
    ("throne", "blend3", ["thr", "o", "n", "e"], 0, ["thorn", "throw"], "trono", ""),
    ("splash", "blend3", ["spl", "a", "sh"], 0, ["slash", "spat"], "salpicar o chapoteo", ""),
    ("shrink", "blend3", ["shr", "i", "nk"], 0, ["shrunk", "sink"], "encoger", ""),
    ("stripe", "blend3", ["str", "i", "p", "e"], 0, ["strip", "stride"], "raya", ""),
    ("scrape", "blend3", ["scr", "a", "p", "e"], 0, ["scrap", "strap"], "raspar", ""),
    # long vowel with no e
    ("most", "long_closed", ["m", "o", "st"], 1, ["mist", "must"], "la mayoría", "o_e"),
    ("find", "long_closed", ["f", "i", "nd"], 1, ["fin", "fund"], "encontrar", "i_e"),
    ("old", "long_closed", ["o", "ld"], 0, ["odd", "ill"], "viejo", "o_e"),
    ("told", "long_closed", ["t", "o", "ld"], 1, ["tell", "toll"], "dijo o contó", "o_e"),
    ("kind", "long_closed", ["k", "i", "nd"], 1, ["kin", "kid"], "amable", "i_e"),
    ("post", "long_closed", ["p", "o", "st"], 1, ["pot", "past"], "poste o publicar", "o_e"),
    ("mind", "long_closed", ["m", "i", "nd"], 1, ["mint", "mild"], "mente", "i_e"),
    ("child", "long_closed", ["ch", "i", "ld"], 1, ["chill", "chip"], "niño o niña", "i_e"),
    ("hold", "long_closed", ["h", "o", "ld"], 1, ["hole", "held"], "sostener", "o_e"),
    ("gold", "long_closed", ["g", "o", "ld"], 1, ["goat", "golf"], "oro", "o_e"),
    ("cold", "long_closed", ["c", "o", "ld"], 1, ["cot", "coal"], "frío", "o_e"),
    ("wild", "long_closed", ["w", "i", "ld"], 1, ["will", "wind"], "salvaje", "i_e"),
    ("bolt", "long_closed", ["b", "o", "lt"], 1, ["belt", "boat"], "perno o rayo", "o_e"),
    ("troll", "long_closed", ["tr", "o", "ll"], 1, ["trill", "drill"], "trol", "o_e"),
    # review, start blends, no lock (the silent e partner is the near choice only where it helps)
    ("brave", "br", ["br", "a", "v", "e"], 0, ["brag", "crave"], "valiente", ""),
    ("drive", "dr", ["dr", "i", "v", "e"], 0, ["drip", "dive"], "conducir", ""),
    ("globe", "gl", ["gl", "o", "b", "e"], 0, ["glob", "glove"], "globo terráqueo", "c"),
    ("smile", "sm", ["sm", "i", "l", "e"], 0, ["smell", "mile"], "sonreír o sonrisa", ""),
    ("flame", "fl", ["fl", "a", "m", "e"], 0, ["flap", "blame"], "llama", ""),
]
# rune, pattern, tiles, target tile index, [near, far], vowelSound
RUNES = [
    ("drence", "soft_c", ["dr", "e", "n", "ce"], 3, ["drent", "drend"], SOFT_C),
    ("rence", "soft_c", ["r", "e", "n", "ce"], 3, ["renk", "rend"], SOFT_C),
    ("brence", "soft_c", ["br", "e", "n", "ce"], 3, ["brenk", "brend"], SOFT_C),
    ("prace", "soft_c", ["pr", "a", "c", "e"], 2, ["prack", "prake"], SOFT_C),
    ("thace", "soft_c", ["th", "a", "c", "e"], 2, ["thack", "thate"], SOFT_C),
    ("plince", "soft_c", ["pl", "i", "n", "ce"], 3, ["plink", "plind"], SOFT_C),
    ("slince", "soft_c", ["sl", "i", "n", "ce"], 3, ["slink", "slind"], SOFT_C),
    ("dadge", "soft_g", ["d", "a", "dge"], 2, ["dag", "dab"], SOFT_G),
    ("clidge", "soft_g", ["cl", "i", "dge"], 2, ["clig", "clib"], SOFT_G),
    ("tradge", "soft_g", ["tr", "a", "dge"], 2, ["trag", "trat"], SOFT_G),
    ("smodge", "soft_g", ["sm", "o", "dge"], 2, ["smog", "smod"], SOFT_G),
    ("spedge", "soft_g", ["sp", "e", "dge"], 2, ["speg", "sped"], SOFT_G),
    ("thodge", "soft_g", ["th", "o", "dge"], 2, ["thog", "thod"], SOFT_G),
    ("studge", "soft_g", ["st", "u", "dge"], 2, ["stug", "stud"], SOFT_G),
    ("ludge", "soft_g", ["l", "u", "dge"], 2, ["lug", "lud"], SOFT_G),
    ("vodge", "soft_g", ["v", "o", "dge"], 2, ["vog", "vod"], SOFT_G),
    ("thramp", "blend3", ["thr", "a", "mp"], 0, ["thram", "thrap"], ""),
    ("splud", "blend3", ["spl", "u", "d"], 0, ["spud", "splug"], ""),
    ("sprid", "blend3", ["spr", "i", "d"], 0, ["spid", "sprig"], ""),
    ("shrud", "blend3", ["shr", "u", "d"], 0, ["shud", "shrug"], ""),
    ("shrab", "blend3", ["shr", "a", "b"], 0, ["shab", "shrag"], ""),
    ("sprod", "blend3", ["spr", "o", "d"], 0, ["spod", "sprog"], ""),
    ("thrip", "blend3", ["thr", "i", "p"], 0, ["thip", "thrim"], ""),
    ("strup", "blend3", ["str", "u", "p"], 0, ["stup", "strub"], ""),
    ("thrag", "blend3", ["thr", "a", "g"], 0, ["thag", "thrab"], ""),
]
NEW_SOUNDS = ["snd:br", "snd:cr", "snd:dr", "snd:tr", "snd:pr", "snd:gl", "snd:pl", "snd:sl", "snd:sm", "snd:sn",
              "snd:sw", "snd:sc", "snd:fl", "snd:tw", "snd:str", "snd:spr", "snd:scr", "snd:spl", "snd:thr",
              "snd:shr", "snd:ld", "snd:lt"]
ALIAS = {"snd:ce": "snd:s", "snd:ge": "snd:j", "snd:dge": "snd:j"}
SOUND_IPA = {"snd:br": "bɹ", "snd:cr": "kɹ", "snd:dr": "dɹ", "snd:tr": "tɹ", "snd:pr": "pɹ", "snd:gl": "gl",
             "snd:pl": "pl", "snd:sl": "sl", "snd:sm": "sm", "snd:sn": "sn", "snd:sw": "sw", "snd:sc": "sk",
             "snd:fl": "fl", "snd:tw": "tw", "snd:str": "stɹ", "snd:spr": "spɹ", "snd:scr": "skɹ",
             "snd:spl": "spl", "snd:thr": "θɹ", "snd:shr": "ʃɹ", "snd:ld": "ld", "snd:lt": "lt"}
OVERRIDE = {"drence": "dɹɛns", "rence": "ɹɛns", "brence": "bɹɛns", "plince": "plɪns", "slince": "slɪns",
            "prace": "pɹeɪs", "thace": "θeɪs", "prake": "pɹeɪk", "thate": "θeɪt", "dadge": "dædʒ",
            "clidge": "klɪdʒ", "tradge": "tɹædʒ", "smodge": "smɑdʒ", "spedge": "spɛdʒ", "thodge": "θɑdʒ",
            "studge": "stʌdʒ", "ludge": "lʌdʒ", "vodge": "vɑdʒ"}


def build():
    real = []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        for f in fl.split():
            if f == "c":
                e["cognate"] = True
            else:
                e["vowelSound"] = f
        real.append(e)
    runes = []
    for (w, p, t, idx, o, vs) in RUNES:
        e = dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w)
        if vs:
            e["vowelSound"] = vs
        runes.append(e)
    d = json.load(open("/home/claude/tests/studio_words_plan.json"))
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"]["w3-l5"] = dict(worldId="w3", num=5, name="The Silver Crown",
                                vowels=["soft_c", "soft_g", "blend3", "long_closed"],
                                teaches=["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn", "sw", "sk", "sc", "fl", "tw", "qu"], plan=True, world=3,
                                realWords=real, runes=runes, swapSets=swaps)
    return d, real, runes


def main():
    d, real, runes = build()
    json.dump(d, open("/home/claude/tests/studio_words_w3l5.json", "w"), indent=1)
    man = json.load(open(STUDIO + "/public/assets/audio/words/manifest.json"))["en"]
    ipa = json.load(open(os.path.join(ROOT, "docs", "word-ipa.json")))
    import cmudict
    cmu = cmudict.dict()
    need = []
    for e in real + runes:
        for x in [e["w"]] + e["options"]:
            if x not in man and x not in need:
                need.append(x)
    print("Real words: %d. Runes: %d." % (len(real), len(runes)))
    print("Clips missing from the manifest: %d" % len(need))
    print(" ", ", ".join(need))
    add = {}
    for x in need:
        add[x] = OVERRIDE.get(x) or L4.cmu_ipa(x, cmu) or L4.letters_ipa(x)
    for s, v in SOUND_IPA.items():
        if s not in ipa:
            add[s] = v
    print("IPA to add:", len(add))
    if "--write-ipa" in sys.argv:
        ipa.update({k: v for k, v in add.items() if k not in ipa})
        body = ",\n".join("%s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                          for k, v in ipa.items())
        open(os.path.join(ROOT, "docs", "word-ipa.json"), "w", encoding="utf-8").write("{\n" + body + "\n}\n")
        print("Wrote docs/word-ipa.json (%d entries)" % len(ipa))
    json.dump(add, open("/home/claude/tests/w3l5_new_ipa.json", "w"), ensure_ascii=False, indent=1)
    if "--prompt" in sys.argv:
        print(L4.prompt_words.__call__(real, runes, add) if False else prompt_words(real, runes))
        words = [e["w"] for e in real if e["w"] not in man]
        seen = set(words)
        ch = []
        for e in real:
            for x in e["options"]:
                if x not in man and x not in seen:
                    seen.add(x)
                    ch.append(x)
        rn = [e["w"] for e in runes]
        seen |= set(rn)
        rch = []
        for e in runes:
            for x in e["options"]:
                if x not in man and x not in seen:
                    seen.add(x)
                    rch.append(x)
        print("\nWORDS:", ", ".join(words), "(%d)" % len(words))
        print("CHOICES:", ", ".join(ch), "(%d)" % len(ch))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"),
                            "/home/claude/tests/studio_words_w3l5.json"])


def prompt_words(real, runes):
    lines = []
    for grp in (real, runes):
        for e in grp:
            t = "[" + ",".join(e["tiles"]) + "]"
            row = "   %-8s %-12s %-22s %d [%s, %s]" % (e["w"], e["pattern"], t, e["targetTileIdx"], e["options"][0], e["options"][1])
            if e.get("es"):
                row += "  " + e["es"]
            if e.get("vowelSound"):
                row += "   vowelSound '%s'" % e["vowelSound"]
            lines.append(row)
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
