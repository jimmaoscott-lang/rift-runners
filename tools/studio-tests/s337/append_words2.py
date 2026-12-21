"""Stand-in for S-329 / S-333: append clips to words2 the way AI Studio appends (new MP3 frames after the old ones,
header untouched). Usage: python3 -I append_words2.py STUDIO KEYS.json [KEYS.json ...]"""
import json, subprocess, sys, os
st = sys.argv[1]; R = 24000
keys = [k for f in sys.argv[2:] for k in json.load(open(f)) if not k.startswith('_')]
wm = json.load(open(f'{st}/public/assets/audio/words/manifest.json'))
src = [(k, v) for k, v in wm['en'].items() if isinstance(v, list) and not k.startswith('snd:')][1:900:5]
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{st}/public/assets/audio/words/sprite.mp3', '-f', 's16le', '-ac', '1', '-ar', str(R), 'pipe:1'], capture_output=True, check=True).stdout
w2p = f'{st}/public/assets/audio/words2/'; man = json.load(open(w2p + 'manifest.json'))
old = open(w2p + 'sprite.mp3', 'rb').read()
ID3 = 10 + ((old[6] & 0x7f) << 21 | (old[7] & 0x7f) << 14 | (old[8] & 0x7f) << 7 | (old[9] & 0x7f)) if old[:3] == b'ID3' else 0
oldframes = (len(old) - ID3 - 192) // 192
gap = b'\0\0' * int(0.3 * R); out = bytearray(gap); add = {}
for i, k in enumerate(keys):
    s, d = src[i % len(src)][1]; a, b = int(round(s * R)) * 2, int(round((s + d) * R)) * 2
    add[k] = [round(oldframes * 0.024 + len(out) / 2 / R, 4), round((b - a) / 2 / R, 4)]; out += pcm[a:b] + gap
out += b'\0\0' * int(0.2 * R)
open('/tmp/_app.raw', 'wb').write(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', '/tmp/_app.raw', '-ar', '24000', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '64k', '/tmp/_app.mp3'], check=True)
n = open('/tmp/_app.mp3', 'rb').read(); nID3 = 10 + ((n[6] & 0x7f) << 21 | (n[7] & 0x7f) << 14 | (n[8] & 0x7f) << 7 | (n[9] & 0x7f)) if n[:3] == b'ID3' else 0
open(w2p + 'sprite.mp3', 'wb').write(old + n[nID3 + 192:])
man['en'].update(add); json.dump(man, open(w2p + 'manifest.json', 'w'), separators=(',', ':'))
print('appended', len(add), 'clips; words2 now', len(man['en']), 'clips,', os.path.getsize(w2p + 'sprite.mp3'), 'bytes')
