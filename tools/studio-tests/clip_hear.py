"""Sends every new clip of the open word pack (words3, or PACK=words2) to the game's own speech checker (Dec 27, Test 219) and prints the ones it did not hear right, then how the
voice ends on each sentence (semitones above or below its middle pitch; a question should end well above 0).
Usage: python3 -I clip_hear.py STUDIO OLD_STUDIO WORK_FOLDER [SENTENCE_LIST.json]   (OLD_STUDIO = the build before the batch; the list, such as
docs/drafts/w8l3-sentence-ipa.json, gives each sentence its marks). Needs curl, ffmpeg, numpy. Word parts (syl:) are skipped.
Cost: 1,800 clips = $1. A clip is checked against its own word, so this catches wrong, missing or extra words, not a slightly odd vowel."""
import json, os, re, subprocess, sys, urllib.parse, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
S, B, D = sys.argv[1:4]; os.makedirs(D, exist_ok=True)
P = next(p for p in (f'/public/assets/audio/{x}/' for x in ([os.environ['PACK']] if os.environ.get('PACK') else ['words3', 'words2'])) if os.path.exists(S + p))  # the open pack: words3 since S-525
man = lambda r: json.load(open(r + P + 'manifest.json', encoding='utf-8'))['en']
new, old = man(S), man(B) if os.path.exists(B + P) else {}; sent = json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 else {}
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', S + P + 'sprite.mp3', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16)
def one(a):
    i, k = a; x = pcm[int(new[k][0] * 16000):int(sum(new[k][:2]) * 16000)]; f = f'{D}/{i}.wav'; v = sent.get(k); text = v.get('say', k) if isinstance(v, dict) else k
    with wave.open(f, 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(16000); o.writeframes(b'\0' * 6400 + x.tobytes() + b'\0' * 9600)
    j = {}
    for _ in range(3):
        p = subprocess.run(['curl', '-sS', '-m', '25', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + f, f"https://rift-runners-speech.jimmaoscott.workers.dev/{'passage' if ' ' in k else 'check'}?ref=" + urllib.parse.quote(text)], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except ValueError: continue
        if j.get('words') or j.get('word'): break
    return k, text, x, j
def ending(x):
    x = x.astype(float) / 32768; pk = np.abs(x).max(); v = []
    for i in range(0, len(x) - 640, 160):
        s = x[i:i + 640]
        if np.sqrt((s ** 2).mean()) < pk * .04: continue
        s = s - s.mean(); ac = np.correlate(s, s, 'full')[639:]; q = 42 + ac[42:177].argmax()
        if ac[q] > .5 * ac[0]: v.append(16000 / q)
    return 12 * np.log2(np.median(v[-6:]) / np.median(v)) if len(v) > 12 else float('nan')
with ThreadPoolExecutor(6) as ex: rows = list(ex.map(one, enumerate(k for k in new if k not in old and not k.startswith('syl:'))))
bad = 0
for k, text, x, j in rows:
    heard = ' '.join(re.findall("[a-z']+", (j.get('heard') or '').lower())); ws = j.get('words') or ([j['word']] if j.get('word') else [])
    low = [(w['w'], round(w['accuracy'])) for w in ws if w['accuracy'] < 60]
    if heard != k or low or not ws: bad += 1; print(f'  {k} | heard "{heard}" | low {low}')
print(len(rows), 'clips,', bad, 'to look at')
for k, text, x, j in rows:
    if ' ' in k: print(f'  {ending(x):6.1f}  {text}')
