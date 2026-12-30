"""Checks the cutscene voice clips (S-228 to S-230, World 5 S-497, Worlds 6 to 8 S-559, S-562, S-565). Usage: python3 -I cutscene_clip_check.py STUDIO_COPY [world-prefix ...]
Reads studio-code/S-558/clips.json (every beat, its text, its recorded flag). For each beat that has a clip in
public/assets/audio/tts-cache: mono, bitrate 48 to 96 kbps, length matches the word count (1.8 to 3.8 words a second plus a
little tail), peak not clipped, loud enough, no long silence at the start or the end. Prints missing clips and failures."""
import json, subprocess, sys, os, re
studio = sys.argv[1]; worlds = sys.argv[2:] or ["w1", "w2", "w3", "w4"]
clips = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "studio-code", "S-558", "clips.json")))
d = os.path.join(studio, "public", "assets", "audio", "tts-cache")
missing, bad, good = [], [], 0
def probe(path):
  j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=channels,bit_rate,sample_rate:format=duration,bit_rate", "-of", "json", path], capture_output=True, text=True).stdout)
  s = j["streams"][0]; return float(j["format"]["duration"]), int(s["channels"]), int(s.get("bit_rate") or j["format"].get("bit_rate") or 0)
def vol(path):
  r = subprocess.run(["ffmpeg", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
  mx = re.search(r"max_volume: (-?[\d.]+) dB", r); mean = re.search(r"mean_volume: (-?[\d.]+) dB", r)
  return float(mx.group(1)), float(mean.group(1))
def silence(path):
  r = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-45dB:d=0.4", "-f", "null", "-"], capture_output=True, text=True).stderr
  starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
  return starts, ends
for w in worlds:
  for c in clips[w]:
    p = next((os.path.join(d, f"Leda_{c['id']}.{e}") for e in ("mp3", "wav") if os.path.exists(os.path.join(d, f"Leda_{c['id']}.{e}"))), None)
    if not p: missing.append(c["id"]); continue
    dur, ch, br = probe(p); mx, mean = vol(p); st, en = silence(p)
    words = len(c["text"].split()); wps = words / dur
    why = []
    if ch != 1: why.append(f"channels {ch}")
    if p.endswith(".mp3") and not (48000 <= br <= 96000): why.append(f"bitrate {br}")
    if not (1.8 <= wps <= 3.8): why.append(f"{words} words in {dur:.1f}s ({wps:.1f}/s)")
    if mx > -0.3: why.append(f"peak {mx} dB (clipping)")
    if mean < -30: why.append(f"quiet (mean {mean} dB)")
    if st and st[0] < 0.05 and en and en[0] > 0.8: why.append(f"silence at the start {en[0]:.1f}s")
    if st and st[-1] > dur - 3 and (not en or en[-1] < st[-1]) and dur - st[-1] > 1.5: why.append(f"silence at the end {dur - st[-1]:.1f}s")
    if why: bad.append((c["id"], why))
    else: good += 1
print(f"checked worlds {worlds}: {good} good, {len(bad)} with problems, {len(missing)} missing")
for i, w in bad: print("  PROBLEM", i, "; ".join(w))
if missing: print("  MISSING", ", ".join(missing[:60]) + (" ..." if len(missing) > 60 else ""))
sys.exit(1 if bad or missing else 0)
