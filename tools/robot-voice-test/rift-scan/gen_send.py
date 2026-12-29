"""Rift Scan robot voice test (Dec 29, 2026): right and wrong readings of the 64 scan words, and story 4, sent to the live speech checker.
Right: each word by six computer voices (three read the spelling, three say the exact sounds). Wrong: both tap choices by four voices.
Run from a scratch folder that has voice/*.onnx (piper, en-us-libritts-high; see ../README.md):
  python3 gen_send.py OUT.jsonl STUDIO_FOLDER     Safe to run again: only missing answers are sent. score.mts scores them.
"""
import glob, json, os, re, subprocess, sys, threading, time, urllib.parse, wave
from concurrent.futures import ThreadPoolExecutor
from importlib import util
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
s = util.spec_from_file_location('sw', R + '/tools/rift-scan/scan_words.py'); W = util.module_from_spec(s); s.loader.exec_module(W)
from piper import PiperVoice, SynthesisConfig
OUT = sys.argv[1]; IPA = json.load(open(R + '/docs/word-ipa.json'))
ESP = [('eɪ', '1'), ('aɪ', '2'), ('aʊ', '3'), ('ɔɪ', '4'), ('oʊ', '5'), ('ɑɹ', '6'), ('ɔɹ', '7'), ('ɛɹ', '8'), ('ɑ', 'ɑː'), ('ɔ', 'ɔː'), ('i', 'iː'), ('u', 'uː'), ('ɝ', 'ɜː'), ('ʌ', 'ʌ'),
       ('1', 'eɪ'), ('2', 'aɪ'), ('3', 'aʊ'), ('4', 'ɔɪ'), ('5', 'oʊ'), ('6', 'ɑːɹ'), ('7', 'oːɹ'), ('8', 'ɛɹ')]
def esp(i):
    i = i.replace('g', 'ɡ')
    if 'ˈ' not in i: m = re.search('[æɑɔɛɪiuʊʌɝaeo]', i); i = i[:m.start()] + 'ˈ' + i[m.start():]
    else: a, b = i.split('ˈ', 1); m = re.search('[æɑɔɛɪiuʊʌɝaeo]', b); i = a + b[:m.start()] + 'ˈ' + b[m.start():]
    for a, b in ESP: i = i.replace(a, b)
    return i
rows = []
# CAND='nix:nɪks:i nod:nɑd:o': try other words, right readings only (word:sounds:pattern[:vowelSound]).
# MORE=1 uses twelve other voices, for a word that came out close.
SP = (30, 101, 150, 222, 260, 333, 401, 450, 512, 600, 701, 800) if os.environ.get('MORE') else (12, 87, 203, 415, 640, 300)
CAND = [c.split(':') for c in os.environ.get('CAND', '').split()]
for c in CAND:
    for n, v in enumerate(SP):
        rows.append(dict(target=c[0], said=c[0], ok=1, voice=f'lib{v}', group='cand', pattern=c[2], vs=c[3] if len(c) > 3 else None, text=c[0].capitalize() + '.' if n % 2 else f'[[ {esp(c[1])} ]]'))
for gid, _, ws in [] if CAND else W.GROUPS:
    for w, i, key, vs, near, far in ws:
        for n, v in enumerate((12, 87, 203, 415, 640, 300)):
            rows.append(dict(target=w, said=w, ok=1, voice=f'lib{v}', group=gid, text=w.capitalize() + '.' if n < 3 else f'[[ {esp(i)} ]]'))
        for o in (near, far):
            for v in (12, 87, 203, 415): rows.append(dict(target=w, said=o, ok=0, voice=f'lib{v}', group=gid, text=f"[[ {esp(W.CHOICE_IPA.get(o) or IPA[o])} ]]"))
for n, t in enumerate([] if CAND else re.findall(r'[^.]+\.', W.STORY4.split('\n')[0])):
    for v in (12, 87, 203, 415): rows.append(dict(target=t.strip(), said=t.strip(), ok=1, voice=f'lib{v}', group='story4', text=t.strip()))
if os.environ.get('ONLY'): rows = [r for r in rows if r['target'] in os.environ['ONLY'].split(',')]
done = {(r['target'], r['said'], r['voice']) for r in map(json.loads, open(OUT))} if os.path.exists(OUT) else set()
rows = [r for r in rows if (r['target'], r['said'], r['voice']) not in done]
os.makedirs('c', exist_ok=True); v = PiperVoice.load(glob.glob('voice/*.onnx')[0]); lock = threading.Lock(); f = open(OUT, 'a')
def send(k):
    r = rows[k]; raw = f'c/{k}.raw.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f'c/{k}.wav'], check=True); os.remove(raw)
    route = 'passage' if r['group'] == 'story4' else 'check'; j = None
    for a in range(5):
        q = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', f'@c/{k}.wav', f'https://rift-runners-speech.jimmaoscott.workers.dev/{route}?ref=' + urllib.parse.quote(r['target'])], capture_output=True, text=True)
        try:
            j = json.loads(q.stdout)
            if j.get('status') or j.get('words'): break
        except Exception: pass
        j = None; time.sleep(1 + 2 * a)
    if j:
        with lock: f.write(json.dumps({**{x: y for x, y in r.items() if x != 'text'}, 'json': j}, ensure_ascii=False) + '\n'); f.flush()
    return j is None
with ThreadPoolExecutor(6) as ex:
    fs = []
    for k, r in enumerate(rows):
        with wave.open(f'c/{k}.raw.wav', 'wb') as g: v.synthesize_wav(r['text'], g, syn_config=SynthesisConfig(speaker_id=int(r['voice'][3:]), length_scale=1.15))
        fs.append(ex.submit(send, k))
    print(len(rows), 'clips, no answer', sum(x.result() for x in fs))
