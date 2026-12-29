"""Measures clips in the Studio's sound packs: length, quiet before and after the sound, cut-off edges, pitch.

Usage: python3 -I tools/rule-card-check/clip_check.py STUDIO_FOLDER KEY [KEY ...]
Keys starting with rule. are read from the ui pack, the rest (snd:a, words) from words2, or words when words2 has no such key.
Needs ffmpeg and numpy. Same 20 ms frame rules as learning-card-check.html:
  cut start   first 20 ms within 20 dB of the clip's loudest frame
  cut end     last 40 ms within 30 dB of the loudest frame
  pitch span  semitones between the lowest and highest pitch while voiced; a held, sung vowel stays under
              about 1.5, spoken vowels fall 3 or more. "vs speech" compares the median pitch with the voice in
              rule.asIn (about 160 Hz for Leda).
"""
import json, os, subprocess, sys
import numpy as np

SR = 16000
studio = sys.argv[1]


def load(pack):
    base = os.path.join(studio, "public/assets/audio", pack)
    man = json.load(open(os.path.join(base, "manifest.json"), encoding="utf-8"))["en"]
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(base, "sprite.mp3"), "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return man, np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768


def f0(seg):
    seg = seg - seg.mean()
    n = len(seg)
    ac = np.correlate(seg, seg, "full")[n - 1:]
    lo, hi = SR // 400, SR // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return SR / k if ac[k] > 0.5 * ac[0] else 0


def measure(x, start, dur):
    seg = x[int(start * SR):int((start + dur) * SR)]
    fr = SR // 50
    n = len(seg) // fr
    db = 10 * np.log10((seg[:n * fr].reshape(n, fr) ** 2).mean(1) + 1e-12)
    pk = db.max()
    act = db > max(-45, pk - 35)
    if not act.any():
        return {"dur": dur, "silent": True}
    a = int(np.argmax(act))
    b = n - 1 - int(np.argmax(act[::-1]))
    gap = run = 0
    for f in range(a, b + 1):
        run = 0 if act[f] else run + 1
        gap = max(gap, run)
    p = [f0(seg[i * fr:(i + 2) * fr]) for i in range(a, b)]
    p = [v for v in p if v]
    return {"dur": round(dur, 2), "lead": round(a * 0.02, 2), "tail": round((n - 1 - b) * 0.02, 2),
            "sound": round((b + 1 - a) * 0.02, 2), "gap": round(gap * 0.02, 2),
            "cutStart": bool(db[0] > pk - 20), "cutEnd": bool(max(db[-1], db[-2]) > pk - 30),
            "pitchHz": round(float(np.median(p))) if len(p) > 4 else None,
            "pitchSpan": round(float(12 * np.log2(max(p) / min(p))), 1) if len(p) > 4 else None}


packs = {}
for key in sys.argv[2:]:
    order = ["ui"] if key.startswith("rule.") else ["words3", "words2", "words"]
    for pack in order:
        if pack not in packs:
            packs[pack] = load(pack)
        man, x = packs[pack]
        if key in man:
            break
    if key not in man:
        print(f"{key:22} MISSING from {pack}/manifest.json")
        continue
    print(f"{key:22}", json.dumps(measure(x, *man[key])))
