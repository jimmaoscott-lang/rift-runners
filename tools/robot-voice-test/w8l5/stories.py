"""Heart of the Rift story parts on the speech worker's /passage route, one sentence at a time as the card sends them (S-522, Dec 29).
Every sentence read right by four natural piper voices (en-us-libritts-high, speakers 12, 87, 203, 415) and two rough ones (flite slt, pico),
and once by two voices with one word swapped for another real word. Also the three words the level's parts lean on the most.
Usage, from a scratch folder that has voice/*.onnx: python3 stories.py. Writes replies-stories.jsonl; clips are not kept."""
import contextlib, glob, io, json, os, re, subprocess, sys, time, urllib.parse, wave
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../battle-orders')); sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()): import w8l5_text as X
from piper import PiperVoice, SynthesisConfig
SWAP = [('monster', 'master'), ('stopped', 'stepped'), ('impossible', 'possible'), ('telescope', 'microscope'), ('volcano', 'canoe'), ('invisible', 'visible'), ('inspect', 'expect'), ('microphone', 'telephone')]
LIB = [12, 87, 203, 415]; rows = []; os.makedirs('sc', exist_ok=True)
for n, (p, (a, b)) in enumerate(zip(X.STORY, SWAP), 1):
    for i, t in enumerate(p[2]):
        for v in [f'lib{s}' for s in LIB] + ['slt', 'pico']: rows.append(dict(part='w8r%02d' % n, s=i, target=t, said=t, swapped=None, voice=v, ok=1))
        if re.search(r'(?i)\b%s\b' % a, t):
            for v in ('lib12', 'lib203', 'pico'): rows.append(dict(part='w8r%02d' % n, s=i, target=t, said=re.sub(r'(?i)\b%s\b' % a, b, t), swapped=a, voice=v, ok=0))
V = PiperVoice.load(glob.glob('voice/*.onnx')[0])
def make(k):
    r = rows[k]; raw = f'sc/{k}.raw.wav'
    if r['voice'] == 'pico': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, r['said']], check=True)
    elif r['voice'] == 'slt': subprocess.run(['flite', '-voice', 'slt', '-t', r['said'], '-o', raw], check=True, stdout=subprocess.DEVNULL)
    else:
        with wave.open(raw, 'wb') as f: V.synthesize_wav(r['said'], f, syn_config=SynthesisConfig(speaker_id=int(r['voice'][3:]), length_scale=1.15))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f'sc/{k}.wav'], check=True)
def send(k):
    for a in range(5):
        q = subprocess.run(['curl', '-sS', '-m', '30', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', f'@sc/{k}.wav', 'https://rift-runners-speech.jimmaoscott.workers.dev/passage?ref=' + urllib.parse.quote(rows[k]['target'])], capture_output=True, text=True)
        try:
            j = json.loads(q.stdout)
            if j.get('words'): return j
        except Exception: pass
        time.sleep(1 + a)
    return {}
have = lambda t: subprocess.run(['which', t], capture_output=True).returncode == 0
rows = [r for r in rows if not (r['voice'] == 'pico' and not have('pico2wave')) and not (r['voice'] == 'slt' and not have('flite'))]
for k in range(len(rows)): make(k)
with ThreadPoolExecutor(8) as ex: js = list(ex.map(send, range(len(rows))))
open('replies-stories.jsonl', 'w').write(''.join(json.dumps({**r, 'json': j}, ensure_ascii=False) + '\n' for r, j in zip(rows, js))); print(len(rows), 'clips', sum(not j for j in js), 'no answer')
