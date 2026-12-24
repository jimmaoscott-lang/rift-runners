"""Makes S-424's appendable frames and manifest values for Mr. Scott's picks on blend-sound-pick.html.

Usage: python3 -I tools/blend-pick/append.py STUDIO_FOLDER OUT_FOLDER
The sounds are built by make.py, so they are the same audio he heard on the pick page.
Writes OUT_FOLDER/<nn>-<id>.frames.mp3 (bare MP3 frames, 24 kHz mono 64 kbps like the sprite) and the same bytes as
.b64.txt, s424-data.json (what s424-apply.mjs reads: sizes, SHA-256 and manifest values) and OUT_FOLDER/test/ with the
finished words2 sprite and both manifests, for testing only. Appending bare frames never changes an older byte.
"""
import base64, hashlib, importlib.util, json, os, subprocess, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("make", os.path.join(here, "make.py")); mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
SR = mk.SR
studio, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, "test"), exist_ok=True)

# Mr. Scott's picks, Dec 24 (Copy my picks). snd:sc is the same sound as snd:sk.
PICKS = ["sl1", "sm1", "sn2", "fl2", "sk1", "dr2", "tr2", "zh1", "fr1", "ni3", "fm2"]
ALSO = {"snd:sk": ["snd:sc"]}
PRE, POST = 0.06, 0.10  # extra quiet round each sound inside its frame file

def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
sha = lambda b: hashlib.sha256(b).hexdigest()

base = os.path.join(studio, "public/assets/audio")
w2 = os.path.join(base, "words2/sprite.mp3")
old_bytes = open(w2, "rb").read(); old = decode(w2)
clip = mk.load(studio); byid = {c[1]: c for c in mk.C}
frames, ys = [], []
for n, cid in enumerate(PICKS, 1):
    key, _, how, pieces = byid[cid]
    y = mk.build(clip, pieces, key)
    full = np.concatenate([np.zeros(int(PRE * SR), np.float32), y, np.zeros(int(POST * SR), np.float32)])
    name = f"{n:02d}-{cid}.frames.mp3"; path = os.path.join(out, name)
    mk.mp3(path, full, bare=True)
    data = open(path, "rb").read()
    assert data[:2] == b"\xff\xf3" and b"Xing" not in data[:400] and b"Info" not in data[:400], name
    open(path + ".b64.txt", "w").write(base64.b64encode(data).decode() + "\n")
    frames.append((name, data)); ys.append((key, cid, how, y))

new_bytes = old_bytes + b"".join(d for _, d in frames)
tdir = os.path.join(out, "test"); open(os.path.join(tdir, "sprite.mp3"), "wb").write(new_bytes)
new = decode(os.path.join(tdir, "sprite.mp3"))
assert len(new) > len(old) and float(np.abs(new[:len(old)] - old).max()) == 0.0, "older audio changed"
print(f"older audio decodes the same after the append (old {len(old)/SR:.3f} s, new {len(new)/SR:.3f} s)")

# find each sound in the decoded new sprite by matching its own samples
lines, pos, info = {}, len(old), []
for (key, cid, how, y), (name, data) in zip(ys, frames):
    seg = new[pos:pos + len(y) + int((PRE + POST + 0.3) * SR)]
    c = np.correlate(seg, y, "valid"); at = int(c.argmax())
    got = seg[at:at + len(y)]; r = float(np.dot(got, y) / (np.linalg.norm(got) * np.linalg.norm(y)))
    assert r > 0.95, (cid, r)
    t0 = (pos + at) / SR  # y starts here: 0.02 s quiet, the sound, 0.12 s quiet
    span = [round(t0 + 0.005, 4), round(len(y) / SR - 0.005, 4)]
    for k in [key] + ALSO.get(key, []): lines[k] = span
    info.append({"key": key, "pick": cid, "how": how, "sound": round(len(y) / SR - 0.14, 2), "match": round(r, 3)})
    print(f"{key:10} {cid} sound {len(y)/SR-0.14:.2f} s  manifest {span}  match {r:.3f}")
    pos = pos + at + len(y)
v = sorted(set(map(tuple, lines.values())))
for a, b in zip(v, v[1:]): assert a[0] + a[1] <= b[0], "spans overlap"
assert v[-1][0] + v[-1][1] <= len(new) / SR

wm_path = os.path.join(base, "words/manifest.json"); wm_text = open(wm_path, encoding="utf-8").read(); wm = json.loads(wm_text)
m2_path = os.path.join(base, "words2/manifest.json"); m2_text = open(m2_path, encoding="utf-8").read(); m2 = json.loads(m2_text)
remove = [k for k in lines if k in wm["en"]]
for k in remove: del wm["en"][k]
m2["en"].update(lines)
data = {"task": "S-424", "sprite": "public/assets/audio/words2/sprite.mp3",
        "oldSize": len(old_bytes), "oldSha256": sha(old_bytes), "newSize": len(new_bytes), "newSha256": sha(new_bytes),
        "closedSprite": "public/assets/audio/words/sprite.mp3", "closedSize": os.path.getsize(os.path.join(base, "words/sprite.mp3")),
        "frames": [{"file": n, "size": len(d), "sha256": sha(d)} for n, d in frames],
        "set": lines, "removeFromWords": remove,
        "enBefore": {"words": len(json.loads(wm_text)["en"]), "words2": len(json.loads(m2_text)["en"])},
        "enAfter": {"words": len(wm["en"]), "words2": len(m2["en"])}, "clips": info}
json.dump(data, open(os.path.join(out, "s424-data.json"), "w"), indent=1)
json.dump(wm, open(os.path.join(tdir, "words-manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(m2, open(os.path.join(tdir, "words2-manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({k: data[k] for k in ("oldSize", "newSize", "newSha256", "removeFromWords", "enBefore", "enAfter")}, indent=1))
