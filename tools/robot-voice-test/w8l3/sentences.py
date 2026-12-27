"""Hydra Pools sentence cards on the speech worker's /passage route (S-479, Dec 27). Each sentence read right by four free voices, each wrong
phrase by two (a right phrase on the card, the wrong one said). Writes replies-sentences.jsonl in the folder it runs in.
Usage: python3 phrases.py   (from a scratch folder; clips are not kept)"""
import json, os, subprocess, sys, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../battle-orders'))
import w8l3_orders as O
os.makedirs('pclips', exist_ok=True); rows = []
for _, _, w, p, o in O.SENTENCES:
    for said, voices, ok in [(p, ('rms', 'slt', 'awb', 'pico'), 1), (o[0], ('slt', 'pico'), 0), (o[1], ('slt', 'pico'), 0)]:
        for v in voices: rows.append(dict(target=p, said=said, voice=v, ok=ok, file=f'pclips/{len(rows)}.wav'))
def one(r):
    raw = r['file'] + '.raw.wav'
    subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, r['said']] if r['voice'] == 'pico' else ['flite', '-voice', r['voice'], '-t', r['said'], '-o', raw], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True)
    for a in range(5):
        q = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + r['file'], '-w', '\n%{http_code}',
                            'https://rift-runners-speech.jimmaoscott.workers.dev/passage?ref=' + urllib.parse.quote(r['target'])], capture_output=True, text=True)
        b, _, c = q.stdout.rpartition('\n')
        if c == '200': return json.loads(b)
        time.sleep(4 * (a + 1))
    return dict(http=c, body=b[:200])
with ThreadPoolExecutor(3) as ex: js = list(ex.map(one, rows))
with open('replies-sentences.jsonl', 'w') as f:
    for r, j in zip(rows, js): f.write(json.dumps({**{k: v for k, v in r.items() if k != 'file'}, 'json': j}, ensure_ascii=False) + '\n')
print(len(rows), 'clips')
