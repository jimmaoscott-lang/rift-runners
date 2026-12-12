"""Makes S-180's appendable sound frames and the exact manifest entries for Mr. Scott's picks.

Usage: python3 -I tools/vowel-pick/append.py STUDIO_FOLDER OUT_FOLDER
Writes OUT_FOLDER/<n>-<key>.frames.mp3 (bare MP3 frames: no ID3 tag, no Xing/LAME header, 24 kHz mono
64 kbps like the sprite), OUT_FOLDER/manifest-lines.json and OUT_FOLDER/check.json (old and new sprite size and
SHA-256). It also writes OUT_FOLDER/test/ with the new sprite.mp3 and manifest.json, for testing only.

AI Studio's job is then only: append the frame files' bytes to sprite.mp3 in order and set the four keys.
Appending bare frames never changes the old bytes, so no older clip can move.
"""
import hashlib, json, os, shutil, subprocess, sys
import numpy as np

SR = 24000
studio, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, "test"), exist_ok=True)
base = os.path.join(studio, "public/assets/audio/words")
sprite_path = os.path.join(base, "sprite.mp3")
manifest = json.load(open(os.path.join(base, "manifest.json"), encoding="utf-8"))
man = manifest["en"]


def decode(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768


old = decode(sprite_path)
old_bytes = open(sprite_path, "rb").read()

# Mr. Scott's picks (Dec 12, vowel-sound-pick.html): key, source word, cut start and end, fade in
PICKS = [
    ("snd:a", "at", 0.02, 0.22, 0.01),     # a1
    ("snd:o", "odd", 0.10, 0.37, 0.02),    # o2
    ("snd:a_e", "ate", 0.03, 0.18, 0.01),  # ae2
    ("snd:o_e", "oat", 0.01, 0.18, 0.01),  # oe2
]
LEAD, TAIL = 0.05, 0.20  # silence in each frame file; the manifest span keeps 0.015 s before and 0.12 s after

frames, cuts = [], []
for n, (key, word, a, b, fin) in enumerate(PICKS, 1):
    s, d = man[word]
    seg = old[int((s + a) * SR):int((s + b) * SR)].copy()
    ni, no = int(fin * SR), int(0.01 * SR)
    seg[:ni] *= np.linspace(0, 1, ni)
    seg[-no:] *= np.linspace(1, 0, no)
    seg *= 10 ** (-6 / 20) / np.abs(seg).max()
    y = np.concatenate([np.zeros(int(LEAD * SR)), seg, np.zeros(int(TAIL * SR))]).astype(np.float32)
    name = f"{n}-{key.replace(':', '_')}.frames.mp3"
    path = os.path.join(out, name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "64k", "-ar", str(SR), "-ac", "1",
                    "-write_xing", "0", "-id3v2_version", "0", "-f", "mp3", path], input=y.tobytes(), check=True)
    data = open(path, "rb").read()
    assert data[:3] != b"ID3" and b"Xing" not in data[:400] and b"Info" not in data[:400] and data[:2] == b"\xff\xf3", name
    frames.append((name, data))
    cuts.append((key, word, round(b - a, 3)))

new_bytes = old_bytes + b"".join(d for _, d in frames)
test_dir = os.path.join(out, "test")
open(os.path.join(test_dir, "sprite.mp3"), "wb").write(new_bytes)
new = decode(os.path.join(test_dir, "sprite.mp3"))
same = len(new) >= len(old) and float(np.abs(new[:len(old)] - old).max()) == 0.0
print("old audio decodes identically after the append:", same, f"(old {len(old)/SR:.3f} s, new {len(new)/SR:.3f} s)")
assert same

# find each appended sound: loud regions after the old audio, in order
tail = new[len(old):]
fr = SR // 100
db = 20 * np.log10(np.sqrt((tail[:len(tail) // fr * fr].reshape(-1, fr) ** 2).mean(1)) + 1e-9)
act = db > -45
regions, i = [], 0
while i < len(act):
    if act[i]:
        j = i
        while j + 1 < len(act) and (act[j + 1] or (j + 4 < len(act) and act[j + 2:j + 5].any())):
            j += 1
        regions.append((i, j + 1))
        i = j + 1
    else:
        i += 1
assert len(regions) == 4, regions
lines = {}
for (key, word, dur), (r0, r1) in zip(cuts, regions):
    on = len(old) / SR + r0 * 0.01
    off = len(old) / SR + r1 * 0.01
    start = round(on - 0.015, 4)
    lines[key] = [start, round(off + 0.12 - start, 4)]
    print(f"{key:8} from {word:4} sound {off - on:.2f} s (cut {dur:.2f} s)  manifest {lines[key]}")
for a, b in zip(list(lines.values()), list(lines.values())[1:]):
    assert a[0] + a[1] <= b[0], "spans overlap"

check = {"oldSize": len(old_bytes), "oldSha256": hashlib.sha256(old_bytes).hexdigest(),
         "newSize": len(new_bytes), "newSha256": hashlib.sha256(new_bytes).hexdigest(),
         "frames": [{"file": n, "size": len(d), "sha256": hashlib.sha256(d).hexdigest()} for n, d in frames]}
json.dump(lines, open(os.path.join(out, "manifest-lines.json"), "w"), indent=1)
json.dump(check, open(os.path.join(out, "check.json"), "w"), indent=1)
manifest["en"].update(lines)
shutil.copy(os.path.join(base, "manifest.json"), os.path.join(test_dir, "manifest.orig.json"))
json.dump(manifest, open(os.path.join(test_dir, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(json.dumps(check, indent=1))
