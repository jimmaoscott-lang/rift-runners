"""Sends the clips of manifest.json to the live speech checker, a few at a time, and saves the raw answers.
Usage (in the scratch folder with clips/): python3 send.py OUT.jsonl [how many at once, default 6]. Safe to run again: only missing clips go."""
import json, os, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
man = json.load(open('manifest.json')); done = set()
if os.path.exists(OUT):
    for l in open(OUT): r = json.loads(l); done.add((r['target'], r['said'], r['voice']))
lock = threading.Lock(); f = open(OUT, 'a')
def one(m):
    if (m['target'], m['said'], m['voice']) in done: return 0
    for a in range(5):
        p = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + m['file'], 'https://rift-runners-speech.jimmaoscott.workers.dev/check?ref=' + m['target'].replace(' ', '%20')], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except Exception: j = None
        if j and j.get('status'): break
        time.sleep(1 + 2 * a)
    if not j or not j.get('status'): return 1
    with lock: f.write(json.dumps({**{k: v for k, v in m.items() if k != 'file'}, 'json': j}, ensure_ascii=False) + '\n'); f.flush()
    return 0
with ThreadPoolExecutor(N) as ex: bad = sum(ex.map(one, man))
print(len(man), 'clips, no answer', bad)
