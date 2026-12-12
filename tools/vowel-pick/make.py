"""Makes the S-180 vowel sound candidates by cutting the vowel out of spoken words already in the game.

Usage: python3 -I tools/vowel-pick/make.py STUDIO_FOLDER OUT_FOLDER
Reads public/assets/audio/words (sprite.mp3, manifest.json), writes OUT_FOLDER/<id>.mp3 (24 kHz mono 64 kbps,
like the game's sprite) and OUT_FOLDER/candidates.json with each cut's source, times and measurements.
Each cut: 10 ms fade in (20 ms when it starts mid-vowel) and 10 ms fade out, peak -6 dB (the game's level for
sound clips), 0.015 s quiet before and 0.12 s after.
"""
import json, os, subprocess, sys
import numpy as np

SR = 24000
studio, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
base = os.path.join(studio, "public/assets/audio/words")
man = json.load(open(os.path.join(base, "manifest.json"), encoding="utf-8"))["en"]
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(base, "sprite.mp3"), "-ac", "1", "-ar", str(SR),
                      "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768

# key, candidate id, source word, cut start and end inside the word (seconds), fade in (s)
CUTS = [
    ("snd:a", "a1", "at", 0.02, 0.22, 0.01),
    ("snd:o", "o1", "odd", 0.03, 0.31, 0.01),
    ("snd:o", "o2", "odd", 0.10, 0.37, 0.02),
    ("snd:o", "o3", "on", 0.03, 0.27, 0.01),
    ("snd:a_e", "ae1", "aim", 0.02, 0.27, 0.01),
    ("snd:a_e", "ae2", "ate", 0.03, 0.18, 0.01),
    ("snd:o_e", "oe1", "own", 0.03, 0.21, 0.01),
    ("snd:o_e", "oe2", "oat", 0.01, 0.18, 0.01),
]


def f0(seg):
    seg = seg - seg.mean()
    n = len(seg)
    ac = np.correlate(seg, seg, "full")[n - 1:]
    lo, hi = SR // 400, SR // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return SR / k if ac[k] > 0.5 * ac[0] else 0


def pitch(seg):
    fr = SR // 100
    p = [f0(seg[i:i + 2 * fr]) for i in range(0, len(seg) - 2 * fr, fr)]
    p = [v for v in p if v]
    return (round(float(np.median(p))), round(float(12 * np.log2(max(p) / min(p))), 1), [round(v) for v in p]) if len(p) > 3 else (None, None, p)


def write(path, y):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "64k", "-ar", str(SR), "-ac", "1", path],
                   input=y.astype(np.float32).tobytes(), check=True)


info = []
for key, cid, word, a, b, fin in CUTS:
    s, d = man[word]
    seg = x[int((s + a) * SR):int((s + b) * SR)].copy()
    ni, no = int(fin * SR), int(0.01 * SR)
    seg[:ni] *= np.linspace(0, 1, ni)
    seg[-no:] *= np.linspace(1, 0, no)
    seg *= 10 ** (-6 / 20) / np.abs(seg).max()
    y = np.concatenate([np.zeros(int(0.015 * SR)), seg, np.zeros(int(0.12 * SR))])
    write(os.path.join(out, cid + ".mp3"), y)
    med, span, curve = pitch(seg)
    info.append({"key": key, "id": cid, "word": word, "cut": [a, b], "sound": round(b - a, 2),
                 "pitchHz": med, "pitchSpan": span, "pitch": curve})
# the clips the game plays today, and the consonant sounds for the blend examples
for key, cid in [("snd:a", "now_a"), ("snd:o", "now_o"), ("snd:a_e", "now_ae"), ("snd:o_e", "now_oe"),
                 ("snd:m", "c_m"), ("snd:p", "c_p"), ("snd:t", "c_t"), ("snd:c", "c_c"), ("snd:k", "c_k"), ("snd:h", "c_h"),
                 ("at", "w_at"), ("odd", "w_odd"), ("on", "w_on"), ("aim", "w_aim"), ("ate", "w_ate"), ("own", "w_own"), ("oat", "w_oat"),
                 ("map", "w_map"), ("top", "w_top"), ("cake", "w_cake"), ("home", "w_home")]:
    s, d = man[key]
    seg = x[int(s * SR):int((s + d) * SR)]
    write(os.path.join(out, cid + ".mp3"), seg)
    med, span, curve = pitch(seg[: int(0.45 * SR)])
    info.append({"key": key, "id": cid, "word": None, "sound": round(d, 2), "pitchHz": med, "pitchSpan": span, "pitch": curve})
json.dump(info, open(os.path.join(out, "candidates.json"), "w"), indent=1)
for i in info:
    print(f'{i["id"]:7} {i["key"]:8} from {str(i["word"]):5} {i["sound"]:.2f}s  pitch {i["pitchHz"]} Hz, span {i["pitchSpan"]} semitones  {i["pitch"]}')
