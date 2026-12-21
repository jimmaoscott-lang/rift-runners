"""Stand-in words2 pack for S-337 tests. Usage: python3 -I make_words2.py STUDIO KEYS.json
Cuts real clips out of words/sprite.mp3 (cycling through existing words) for each key in KEYS.json,
joins them with 0.3 s of quiet, encodes with the S-337 ffmpeg command, writes words2/manifest.json,
and removes those keys from words/manifest.json (as AI Studio is told to)."""
import json, subprocess, sys, os, struct
st, keyfile = sys.argv[1], sys.argv[2]
keys = [k for k in json.load(open(keyfile)) if not k.startswith('_')]
wm_p = f'{st}/public/assets/audio/words/manifest.json'
wm = json.load(open(wm_p))
src = [(k, v) for k, v in wm['en'].items() if isinstance(v, list) and v[0] + v[1] < 4145 and not k.startswith('snd:') and k not in keys][:400:3]
R = 24000
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{st}/public/assets/audio/words/sprite.mp3', '-f', 's16le', '-ac', '1', '-ar', str(R), 'pipe:1'], capture_output=True, check=True).stdout
gap = b'\0\0' * int(0.3 * R)
out = bytearray(gap); man = {}
for i, k in enumerate(keys):
    s, d = src[i % len(src)][1]
    a, b = int(round(s * R)) * 2, int(round((s + d) * R)) * 2
    man[k] = [round(len(out) / 2 / R, 4), round((b - a) / 2 / R, 4)]
    out += pcm[a:b] + gap
os.makedirs(f'{st}/public/assets/audio/words2', exist_ok=True)
raw = f'{st}/public/assets/audio/words2/_join.raw'; open(raw, 'wb').write(out)
# The S-337 command (the prompt gives the same one): 24,000 Hz, mono, 64 kbps constant bit rate.
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', raw,
                '-ar', '24000', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '64k', f'{st}/public/assets/audio/words2/sprite.mp3'], check=True)
os.remove(raw)
json.dump({'sprite': '/assets/audio/words2/sprite.mp3', 'en': man, 'es': {}}, open(f'{st}/public/assets/audio/words2/manifest.json', 'w'), separators=(',', ':'))
for k in keys: wm['en'].pop(k, None)
json.dump(wm, open(wm_p, 'w'), separators=(',', ':'), ensure_ascii=False)
print('words2', len(man), 'clips', os.path.getsize(f'{st}/public/assets/audio/words2/sprite.mp3'), 'bytes; words now', len(wm['en']))
