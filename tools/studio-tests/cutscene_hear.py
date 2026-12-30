"""Sends one world's cutscene voice clips to the game's own speech checker and prints every word it did not hear, or heard in another order.
Usage: python3 -I cutscene_hear.py STUDIO w7 WORK_FOLDER     Needs curl and ffmpeg. About 10 seconds for 23 clips.
It catches wrong, missing or extra words. It does not judge how the voice feels; Mr. Scott's ear does that."""
import difflib, json, os, re, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
S, W, D = sys.argv[1:4]; os.makedirs(D, exist_ok=True)
CL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../studio-code/S-558/clips.json'), encoding='utf-8'))[W]
norm = lambda t: re.findall("[a-z0-9']+", t.lower().replace('’', "'"))
def one(c):
    f = f"{D}/{c['id']}.wav"; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f"{S}/public/assets/audio/tts-cache/Leda_{c['id']}.mp3", '-af', 'adelay=300,apad=pad_dur=0.5', '-ac', '1', '-ar', '16000', f], check=True); j = {}
    for _ in range(3):
        p = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + f, 'https://rift-runners-speech.jimmaoscott.workers.dev/passage?ref=' + urllib.parse.quote(c['text'])], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except ValueError: j = {'raw': (p.stdout + p.stderr)[:200]}; continue
        if j.get('words'): break
    return c, j
with ThreadPoolExecutor(6) as ex: rows = list(ex.map(one, CL))
bad = 0
for c, j in rows:
    ws = j.get('words') or []; a, b = norm(c['text']), norm(j.get('heard') or '')
    diff = [(' '.join(a[i:k]), ' '.join(b[m:n])) for t, i, k, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
    low = [(w['w'], round(w['accuracy'])) for w in ws if w['accuracy'] < 60]
    if diff or low or not ws: bad += 1; print(f"  {c['id']} | said, heard: {diff} | low {low}{'' if ws else ' | no answer ' + str(j)[:200]}")
print(len(rows), 'clips,', bad, 'to look at')
