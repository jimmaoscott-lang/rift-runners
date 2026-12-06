"""W3-L4 Mistveil Gorge word list (Claude, Dec 6, prompt S-102). Adds it to the Studio dump as level w3-l4,
then runs word_check.py on the result, lists clips missing from the word manifest and writes the IPA for
every new clip into docs/word-ipa.json (with --write-ipa). After S-102 is built, compare this list with the
dumped w3-l4 level instead (it should match word for word).

Run (after dump_words.ts and python3 -I tools/word_plan/build.py /home/claude/tests/studio_words.json):
  python3 -I tools/studio-tests/w3l4_list.py [--write-ipa] [--prompt]
  --prompt prints the word block for the S-102 prompt text.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
STUDIO = "/home/claude/jimmaoscott-lang/rift-runners-studio"

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags
# flags: c = cognate, and a vowelSound key (ll, ss, ff) for the double letter words
REAL = [
    # ng
    ("long", "ng", ["l", "o", "ng"], 2, ["lang", "ling"], "largo", ""),
    ("thing", "ng", ["th", "i", "ng"], 2, ["thin", "thick"], "cosa", ""),
    ("song", "ng", ["s", "o", "ng"], 2, ["sang", "sing"], "canción", ""),
    ("king", "ng", ["k", "i", "ng"], 2, ["kin", "kid"], "rey", ""),
    ("ring", "ng", ["r", "i", "ng"], 2, ["rin", "rip"], "anillo", ""),
    ("wing", "ng", ["w", "i", "ng"], 2, ["win", "wig"], "ala", ""),
    ("hang", "ng", ["h", "a", "ng"], 2, ["hong", "hing"], "colgar", ""),
    ("sing", "ng", ["s", "i", "ng"], 2, ["sin", "sip"], "cantar", ""),
    ("lung", "ng", ["l", "u", "ng"], 2, ["lun", "lug"], "pulmón", ""),
    ("sting", "ng", ["st", "i", "ng"], 2, ["stin", "stick"], "picadura o picar", ""),
    ("cling", "ng", ["cl", "i", "ng"], 2, ["clin", "clip"], "aferrarse", ""),
    ("fang", "ng", ["f", "a", "ng"], 2, ["fong", "fung"], "colmillo", ""),
    ("length", "ng", ["l", "e", "ng", "th"], 2, ["lenth", "lent"], "largo o longitud", ""),
    # nk
    ("think", "nk", ["th", "i", "nk"], 2, ["thing", "thick"], "pensar", ""),
    ("thank", "nk", ["th", "a", "nk"], 2, ["thonk", "think"], "agradecer", ""),
    ("bank", "nk", ["b", "a", "nk"], 2, ["vank", "bunk"], "banco", "c"),
    ("link", "nk", ["l", "i", "nk"], 2, ["ling", "lip"], "eslabón o enlace", ""),
    ("tank", "nk", ["t", "a", "nk"], 2, ["tang", "tap"], "tanque", "c"),
    ("sink", "nk", ["s", "i", "nk"], 2, ["sing", "sit"], "hundirse", ""),
    ("rank", "nk", ["r", "a", "nk"], 2, ["rang", "rat"], "rango", ""),
    ("blank", "nk", ["bl", "a", "nk"], 2, ["vlank", "blink"], "en blanco", "c"),
    ("blink", "nk", ["bl", "i", "nk"], 2, ["vlink", "blank"], "parpadear", ""),
    ("ink", "nk", ["i", "nk"], 1, ["in", "it"], "tinta", ""),
    ("chunk", "nk", ["ch", "u", "nk"], 2, ["chuck", "chug"], "trozo", ""),
    ("sank", "nk", ["s", "a", "nk"], 2, ["sang", "sad"], "se hundió", ""),
    # tch
    ("match", "tch", ["m", "a", "tch"], 2, ["mash", "mutch"], "fósforo o partido", ""),
    ("catch", "tch", ["c", "a", "tch"], 2, ["cash", "citch"], "atrapar", ""),
    ("pitch", "tch", ["p", "i", "tch"], 2, ["pish", "patch"], "lanzar", ""),
    ("patch", "tch", ["p", "a", "tch"], 2, ["pash", "pitch"], "parche", ""),
    ("ditch", "tch", ["d", "i", "tch"], 2, ["detch", "datch"], "zanja", ""),
    ("hatch", "tch", ["h", "a", "tch"], 2, ["hash", "hat"], "escotilla", ""),
    ("fetch", "tch", ["f", "e", "tch"], 2, ["fesh", "fed"], "ir a traer", ""),
    ("notch", "tch", ["n", "o", "tch"], 2, ["nosh", "not"], "muesca", ""),
    ("latch", "tch", ["l", "a", "tch"], 2, ["lash", "lap"], "pestillo", ""),
    ("clutch", "tch", ["cl", "u", "tch"], 2, ["clush", "club"], "agarrar fuerte", ""),
    ("stitch", "tch", ["st", "i", "tch"], 2, ["stetch", "statch"], "puntada", ""),
    ("batch", "tch", ["b", "a", "tch"], 2, ["bash", "bat"], "tanda", ""),
    # floss (ff ll ss zz); vowelSound names the doubled tile
    ("still", "floss", ["st", "i", "ll"], 2, ["stell", "stall"], "quieto o todavía", "ll"),
    ("well", "floss", ["w", "e", "ll"], 2, ["will", "woll"], "bien o pozo", "ll"),
    ("off", "floss", ["o", "ff"], 1, ["on", "at"], "apagado o fuera", "ff"),
    ("tell", "floss", ["t", "e", "ll"], 2, ["tall", "ten"], "decir", "ll"),
    ("less", "floss", ["l", "e", "ss"], 2, ["loss", "let"], "menos", "ss"),
    ("class", "floss", ["cl", "a", "ss"], 2, ["clash", "clap"], "clase", "ss c"),
    ("miss", "floss", ["m", "i", "ss"], 2, ["mess", "mill"], "extrañar o fallar", "ss"),
    ("hill", "floss", ["h", "i", "ll"], 2, ["hall", "hit"], "colina", "ll"),
    ("shell", "floss", ["sh", "e", "ll"], 2, ["shall", "shed"], "concha", "ll"),
    ("grass", "floss", ["gr", "a", "ss"], 2, ["gross", "grab"], "pasto", "ss"),
    ("spell", "floss", ["sp", "e", "ll"], 2, ["spill", "spend"], "hechizo o deletrear", "ll"),
    ("cliff", "floss", ["cl", "i", "ff"], 2, ["cuff", "clip"], "acantilado", "ff"),
    ("moss", "floss", ["m", "o", "ss"], 2, ["mass", "mob"], "musgo", "ss"),
    ("chill", "floss", ["ch", "i", "ll"], 2, ["chip", "chat"], "frío o escalofrío", "ll"),
    # review, no lock: other end blends
    ("help", "lp", ["h", "e", "lp"], 2, ["held", "hop"], "ayudar", ""),
    ("gift", "ft", ["g", "i", "ft"], 2, ["gill", "gap"], "regalo", ""),
    ("left", "ft", ["l", "e", "ft"], 2, ["lift", "let"], "izquierda o se fue", ""),
    ("desk", "sk_end", ["d", "e", "sk"], 2, ["disk", "dust"], "escritorio", ""),
    ("next", "xt", ["n", "e", "xt"], 2, ["net", "nest"], "siguiente", ""),
    ("mist", "st_end", ["m", "i", "st"], 2, ["mitt", "mix"], "neblina", ""),
]
# Review, no lock: silent e words copied exactly from earlier levels (tap choice is the short partner)
REVIEW = {"cape": "w3-l1", "kite": "w3-l1", "ride": "w3-l1", "hope": "w3-l2", "note": "w3-l2", "cube": "w3-l3"}

# rune, pattern, tiles, target tile index, [choice 1, choice 2], vowelSound
RUNES = [
    ("freng", "ng", ["fr", "e", "ng"], 2, ["fren", "frog"], ""),
    ("sping", "ng", ["sp", "i", "ng"], 2, ["spin", "spit"], ""),
    ("grong", "ng", ["gr", "o", "ng"], 2, ["gron", "grog"], ""),
    ("veng", "ng", ["v", "e", "ng"], 2, ["ven", "vet"], ""),
    ("frung", "ng", ["fr", "u", "ng"], 2, ["frun", "frug"], ""),
    ("theng", "ng", ["th", "e", "ng"], 2, ["then", "thud"], ""),
    ("grank", "nk", ["gr", "a", "nk"], 2, ["gran", "grab"], ""),
    ("tenk", "nk", ["t", "e", "nk"], 2, ["teng", "tep"], ""),
    ("nonk", "nk", ["n", "o", "nk"], 2, ["nong", "nop"], ""),
    ("nank", "nk", ["n", "a", "nk"], 2, ["nang", "nap"], ""),
    ("jonk", "nk", ["j", "o", "nk"], 2, ["jong", "job"], ""),
    ("venk", "nk", ["v", "e", "nk"], 2, ["ven", "vet"], ""),
    ("clitch", "tch", ["cl", "i", "tch"], 2, ["clish", "clip"], ""),
    ("sputch", "tch", ["sp", "u", "tch"], 2, ["spush", "spud"], ""),
    ("shatch", "tch", ["sh", "a", "tch"], 2, ["shash", "shad"], ""),
    ("jotch", "tch", ["j", "o", "tch"], 2, ["josh", "job"], ""),
    ("jetch", "tch", ["j", "e", "tch"], 2, ["jesh", "jet"], ""),
    ("stetch", "tch", ["st", "e", "tch"], 2, ["stesh", "step"], ""),
    ("fraff", "floss", ["fr", "a", "ff"], 2, ["frap", "frat"], "ff"),
    ("juff", "floss", ["j", "u", "ff"], 2, ["jug", "jut"], "ff"),
    ("zess", "floss", ["z", "e", "ss"], 2, ["zet", "zed"], "ss"),
    ("peff", "floss", ["p", "e", "ff"], 2, ["pet", "peg"], "ff"),
    ("thuss", "floss", ["th", "u", "ss"], 2, ["thud", "thug"], "ss"),
    ("vuss", "floss", ["v", "u", "ss"], 2, ["vud", "vug"], "ss"),
]

NEW_SOUNDS = ["snd:ng", "snd:nk", "snd:lp", "snd:ft", "snd:sk", "snd:xt"]
ALIAS_SOUNDS = {"snd:tch": "snd:ch", "snd:ff": "snd:f", "snd:ll": "snd:l", "snd:ss": "snd:s", "snd:zz": "snd:z"}

# plain-letter IPA for words that are not in the CMU dictionary (runes and made-up choices)
TOK = [("tch", "tʃ"), ("ng", "ŋ"), ("nk", "ŋk"), ("ch", "tʃ"), ("sh", "ʃ"), ("th", "θ"), ("ck", "k"), ("ff", "f"),
       ("ll", "l"), ("ss", "s"), ("xt", "kst"), ("qu", "kw"), ("a", "æ"), ("e", "ɛ"), ("i", "ɪ"), ("o", "ɑ"),
       ("u", "ʌ"), ("j", "dʒ"), ("r", "ɹ"), ("x", "ks"), ("c", "k")]
ARPA = {"AA": "ɑ", "AE": "æ", "AH": "ʌ", "AO": "ɔ", "AW": "aʊ", "AY": "aɪ", "B": "b", "CH": "tʃ", "D": "d",
        "DH": "ð", "EH": "ɛ", "ER": "ɝ", "EY": "eɪ", "F": "f", "G": "g", "HH": "h", "IH": "ɪ", "IY": "iː",
        "JH": "dʒ", "K": "k", "L": "l", "M": "m", "N": "n", "NG": "ŋ", "OW": "oʊ", "OY": "ɔɪ", "P": "p",
        "R": "ɹ", "S": "s", "SH": "ʃ", "T": "t", "TH": "θ", "UH": "ʊ", "UW": "uː", "V": "v", "W": "w",
        "Y": "j", "Z": "z", "ZH": "ʒ"}


def letters_ipa(w):
    out, i = "", 0
    while i < len(w):
        for g, p in TOK:
            if w.startswith(g, i):
                out += p
                i += len(g)
                break
        else:
            out += w[i]
            i += 1
    return out


def cmu_ipa(w, cmu):
    prons = cmu.get(w)
    if not prons:
        return None
    return "".join(ARPA[re.sub(r"\d", "", p)] for p in prons[0])


def build():
    base = json.load(open("/home/claude/tests/studio_words.json"))
    prev = {}
    for lid in ("w3-l1", "w3-l2", "w3-l3"):
        for e in base["levels"][lid]["realWords"]:
            prev.setdefault(e["w"], (lid, e))
    real = []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        fls = fl.split()
        if "c" in fls:
            e["cognate"] = True
        for f in fls:
            if f in ("ll", "ss", "ff"):
                e["vowelSound"] = f
        real.append(e)
    for w, lid in REVIEW.items():
        assert prev[w][0] == lid, (w, prev[w][0])
        real.append(prev[w][1])
    runes = []
    for (w, p, t, idx, o, vs) in RUNES:
        e = dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w)
        if vs:
            e["vowelSound"] = vs
        runes.append(e)
    # Start from the plan dump (tools/word_plan/build.py writes it), so the level sits in its place in the order
    # and is read with the planned-level checks. Every word's choices are also fed in as swap sets, so the choice
    # checks (blocked, sound-alike, pin/pen, cot/caught) run on all of them.
    d = json.load(open("/home/claude/tests/studio_words_plan.json"))
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"]["w3-l4"] = dict(worldId="w3", num=4, name="Mistveil Gorge", vowels=["ng", "nk", "tch", "floss"],
                                teaches=["blendF", "lp", "ft", "xt", "sk_end", "st_end"], plan=True, world=3,
                                realWords=real, runes=runes, swapSets=swaps)
    return d, real, runes


def main():
    d, real, runes = build()
    json.dump(d, open("/home/claude/tests/studio_words_w3l4.json", "w"), indent=1)
    man = json.load(open(STUDIO + "/public/assets/audio/words/manifest.json"))["en"]
    ipa = json.load(open(os.path.join(ROOT, "docs", "word-ipa.json")))
    import cmudict
    cmu = cmudict.dict()
    need = []
    for e in real + runes:
        for x in [e["w"]] + e["options"]:
            if x not in man and x not in need:
                need.append(x)
    # words that came from earlier levels have clips already; only new ones count
    print("Real words: %d (new %d, review %d). Runes: %d." % (len(real), len(REAL), len(REVIEW), len(runes)))
    print("Clips missing from the manifest: %d" % len(need))
    print(" ", ", ".join(need))
    print("New sound clips:", ", ".join(NEW_SOUNDS))
    add = {}
    # Short o words say /ɑ/ here (the tiles teach short o), and length is said without the k (l-e-ng-th)
    override = {"off": "ɑf", "moss": "mɑs", "length": "lɛŋθ", "grong": "gɹɔŋ", "nong": "nɔŋ", "hong": "hɔŋ",
                "fong": "fɔŋ", "jong": "dʒɔŋ"}
    for x in need:
        add[x] = override.get(x) or cmu_ipa(x, cmu) or letters_ipa(x)
    for s, v in {"snd:ng": "ŋ", "snd:nk": "ŋk", "snd:lp": "lp", "snd:ft": "ft", "snd:sk": "sk", "snd:xt": "kst"}.items():
        if s not in ipa:
            add[s] = v
    print("IPA to add:", len(add))
    if "--write-ipa" in sys.argv:
        ipa.update({k: v for k, v in add.items() if k not in ipa})
        # same layout as the file today: one entry per line, existing order, new entries at the end
        body = ",\n".join("%s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                          for k, v in ipa.items())
        open(os.path.join(ROOT, "docs", "word-ipa.json"), "w", encoding="utf-8").write("{\n" + body + "\n}\n")
        print("Wrote docs/word-ipa.json (%d entries)" % len(ipa))
    json.dump(add, open("/home/claude/tests/w3l4_new_ipa.json", "w"), ensure_ascii=False, indent=1)
    if "--prompt" in sys.argv:
        print(prompt_words(real, runes, add))
        new_real = [e["w"] for e in real[:len(REAL)] if e["w"] not in man]
        seen = set(new_real)
        ch = []
        for e in real[:len(REAL)]:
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
        print("\nWORDS:", ", ".join(new_real), "(%d)" % len(new_real))
        print("CHOICES:", ", ".join(ch), "(%d)" % len(ch))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"),
                            "/home/claude/tests/studio_words_w3l4.json"])


def prompt_words(real, runes, add):
    lines = []
    for e in real[:len(REAL)]:
        t = "[" + ",".join(e["tiles"]) + "]"
        row = "   %-7s %-7s %-22s %d [%s, %s]  %s" % (e["w"], e["pattern"], t, e["targetTileIdx"], e["options"][0],
                                                 e["options"][1], e["es"])
        if e.get("vowelSound"):
            row += "   vowelSound '%s'" % e["vowelSound"]
        lines.append(row)
    lines.append("")
    for e in runes:
        t = "[" + ",".join(e["tiles"]) + "]"
        row = "   %-7s %-7s %-22s %d [%s, %s]" % (e["w"], e["pattern"], t, e["targetTileIdx"], e["options"][0],
                                              e["options"][1])
        if e.get("vowelSound"):
            row += "   vowelSound '%s'" % e["vowelSound"]
        lines.append(row)
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
