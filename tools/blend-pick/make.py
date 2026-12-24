"""Makes the choices for blend-sound-pick.html: sounds cut and joined from Leda clips already in the game (no recording).

Usage: python3 -I tools/blend-pick/make.py STUDIO_FOLDER OUT_FOLDER
Writes OUT_FOLDER/<id>.mp3 and candidates.json. A choice is a list of pieces [clip, start, end, gain dB, fade in, overlap]:
pieces are joined with an equal-power crossfade of "overlap" seconds (0 = butt joined), then faded, set to a -4 dB peak
(-6 dB for snd:), with 0.02 s of quiet before and 0.12 s after. A number is a silent gap in seconds.
"""
import json, os, subprocess, sys
import numpy as np
SR = 24000

def load(studio):
    M, X = {}, {}
    for p in ("words", "words2"):
        b = os.path.join(studio, "public/assets/audio", p)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", b + "/sprite.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
        X[p] = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
        M.update({k: (p, *v[:2]) for k, v in json.load(open(b + "/manifest.json", encoding="utf-8"))["en"].items()})
    def clip(k):
        p, s, d = M[k]; return X[p][int(s * SR):int((s + d) * SR)]
    return clip

# key, id, how it was made (shown on the page), pieces
C = [
 ("snd:sl", "sl1", "s from slide, then a held l", [("slide", 0, .17, 0, .02, 0), ("snd:l", .06, .32, -3, 0, .03)]),
 ("snd:sl", "sl2", "cut from slide", [("slide", 0, .235, 0, .02, 0)]),
 ("snd:sm", "sm1", "s from small, then a held m", [("small", .02, .155, 0, .02, 0), ("snd:m", .06, .32, -3, 0, .03)]),
 ("snd:sm", "sm2", "cut from smile", [("smile", .02, .25, 0, .02, 0)]),
 ("snd:sn", "sn1", "s from snack, then a held n", [("snack", .04, .25, 0, .02, 0), ("snd:n", .06, .32, -3, 0, .03)]),
 ("snd:sn", "sn2", "cut from snack", [("snack", .04, .35, 0, .02, 0)]),
 ("snd:fl", "fl1", "a held f, then a held l", [("snd:f", .02, .24, -4, .02, 0), ("snd:l", .06, .32, 0, 0, .03)]),
 ("snd:fl", "fl2", "f from fly, then a held l", [("fly", .19, .37, 6, .02, 0), ("snd:l", .06, .32, 0, 0, .03)]),
 ("snd:sk", "sk1", "a held s, then k", [("snd:s", .04, .30, 0, .02, 0), .07, ("snd:k", 0, .11, 3, 0, 0)]),
 ("snd:sk", "sk2", "s from sky, then k", [("sky", 0, .19, 0, .02, 0), .07, ("snd:k", 0, .11, 3, 0, 0)]),
 ("snd:dr", "dr1", "d from drop, then a held r", [("drop", .025, .115, 2, .003, 0), ("snd:r", .06, .32, 0, 0, .025)]),
 ("snd:dr", "dr2", "d from drip, then a held r", [("drip", .035, .085, 2, .003, 0), ("snd:r", .05, .32, 0, 0, .02)]),
 ("snd:tr", "tr1", "t from trap, then a held r", [("trap", .012, .125, 0, .003, 0), ("snd:r", .06, .32, 0, 0, .03)]),
 ("snd:tr", "tr2", "t from trip, then a held r", [("trip", .015, .115, 0, .003, 0), ("snd:r", .06, .32, 0, 0, .03)]),
 ("syl:zhun", "zh1", "the end of explosion", [("explosion", .775, 1.24, 0, .015, 0)]),
 ("syl:zhun", "zh2", "the end of fusion", [("fusion", .755, 1.30, 0, .015, 0)]),
 ("syl:zhun", "zh3", "the end of version", [("version", .49, 1.02, 0, .015, 0)]),
 ("syl:frac", "fr1", "fra from fracture, then k", [("fracture", .01, .355, 0, .02, 0), .05, ("snd:k", 0, .11, 3, 0, 0)]),
 ("syl:frac", "fr2", "fra from fraction, then k", [("fraction", .03, .335, 0, .02, 0), .05, ("snd:k", 0, .11, 3, 0, 0)]),
 ("syl:ni", "ni1", "cut from furniture", [("furniture", .325, .475, 0, .015, 0)]),
 ("syl:ni", "ni2", "cut from the start of nick", [("nick", .005, .195, 0, .008, 0)]),
 ("syl:ni", "ni3", "cut from the start of nit", [("nit", .005, .30, 0, .008, 0)]),
 ("flimption", "fm1", "flimp from flimpture, tion from zumption", [("flimpture", 0, .575, 0, .01, 0), ("zumption", .695, 1.14, 0, .005, 0)]),
 ("flimption", "fm2", "flimp from flimpture, tion from vumption", [("flimpture", 0, .575, 0, .01, 0), ("vumption", .43, .97, 0, .005, 0)]),
]
NOW = ["snd:sl", "snd:sm", "snd:sn", "snd:fl", "snd:sk", "snd:dr", "snd:tr", "syl:zhun", "syl:frac"]
WORDS = {"snd:sl": "slip", "snd:sm": "smell", "snd:sn": "snap", "snd:fl": "flag", "snd:sk": "skip", "snd:dr": "drop", "snd:tr": "trap",
         "syl:zhun": "explosion", "syl:frac": "fracture", "syl:ni": "furniture", "flimption": "flimpture"}

def build(clip, pieces, key):
    y = np.zeros(0, np.float32)
    for p in pieces:
        if isinstance(p, float): y = np.concatenate([y, np.zeros(int(p * SR), np.float32)]); continue
        w, a, b, g, fin, ov = p
        s = clip(w)[int(a * SR):int(b * SR)] * 10 ** (g / 20); n = int(fin * SR)
        if n: s[:n] *= np.linspace(0, 1, n)
        m = int(ov * SR)
        if m:
            t = np.linspace(0, np.pi / 2, m); s = s.copy(); s[:m] *= np.sin(t); y[-m:] *= np.cos(t)
            y = np.concatenate([y[:-m], y[-m:] + s[:m], s[m:]])
        else: y = np.concatenate([y, s])
        # a tiny fade at every hard cut, so a join never clicks
        e = int(.004 * SR); y[-e:] *= np.linspace(1, 0, e) if not m else 1
    out = int((.06 if key.startswith("snd:") and key not in ("snd:sk",) else .012) * SR); y[-out:] *= np.cos(np.linspace(0, np.pi / 2, out))
    y *= 10 ** ((-6 if key.startswith("snd:") else -4) / 20) / np.abs(y).max()
    return np.concatenate([np.zeros(int(.02 * SR)), y, np.zeros(int(.12 * SR))]).astype(np.float32)

def mp3(path, y, bare=False):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "64k", "-ar", str(SR), "-ac", "1"]
                   + (["-write_xing", "0", "-id3v2_version", "0", "-f", "mp3"] if bare else []) + [path], input=y.tobytes(), check=True)

if __name__ == "__main__":
    studio, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); clip = load(studio); info = []
    for key, cid, how, pieces in C:
        y = build(clip, pieces, key); mp3(f"{out}/{cid}.mp3", y); info.append({"key": key, "id": cid, "how": how, "sound": round(len(y) / SR - .14, 2)})
    for k in NOW: mp3(f"{out}/now_{k.replace(':', '_')}.mp3", clip(k).copy())
    for k, w in WORDS.items(): mp3(f"{out}/w_{w}.mp3", clip(w).copy())
    json.dump({"cands": info, "now": NOW, "words": WORDS}, open(f"{out}/candidates.json", "w"), indent=1)
    for i in info: print(i["key"], i["id"], i["sound"], i["how"])
