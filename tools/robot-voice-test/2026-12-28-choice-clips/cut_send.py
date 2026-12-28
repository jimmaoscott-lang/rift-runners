"""Dec 28: can the tap choices of the made-up words of Worlds 6 to 8 be told apart by ear? Cuts each word's own clip and
its two wrong-choice clips out of the game's sound files and sends all three to the speech checker with the right word as
the reference. A wrong-choice clip the game's rules accept as the right word is a pair a student cannot hear apart.
Usage, from a scratch folder: python3 cut_send.py STUDIO_DIR -> clips/, replies-choices.jsonl"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
S = sys.argv[1]; src = open(S + '/src/data/level1.ts').read().split('\n')
packs = {p: json.load(open(f'{S}/public/assets/audio/{p}/manifest.json'))['en'] for p in ('words', 'words2')}
ipa = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../docs/word-ipa.json')))
cur = None; rows = []; seen = set()
for l in src:
    m = re.match(r'(?:export )?const (W[5678]_L\d)_RUNES', l)
    if m: cur = m.group(1).lower().replace('_', '-'); continue
    if cur and l.startswith(']'): cur = None
    m = cur and re.match(r"  \{ w: '([a-z]+)', kind: 'rune', pattern: '(\w+)', tiles: \[([^\]]*)\], targetTileIdx: (\d), options: \[([^\]]*)\], azureRef: '([a-z]+)'", l)
    if m and m.group(1) not in seen:
        seen.add(m.group(1)); w, pat, tiles, idx, opts, ref = m.groups()
        for said in [w] + re.findall(r"'([a-z]+)'", opts):
            rows.append(dict(level=cur, target=w, ref=ref, said=said, ok=int(said == w), pattern=pat, tiles=re.findall(r"'([a-z]+)'", tiles), idx=int(idx), ipa=ipa.get(said), voice='leda'))
os.makedirs('clips', exist_ok=True)
def one(r):
    k = r['said']; pk = next((p for p in ('words2', 'words') if k in packs[p]), None)
    if not pk: return {**r, 'json': {}, 'noclip': True}
    st, du = packs[pk][k][:2]; f = f'clips/{k}.wav'; r['dur'] = du
    if not os.path.exists(f):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(st), '-t', str(du), '-i', f'{S}/public/assets/audio/{pk}/sprite.mp3', '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True)
    j = {}
    for a in range(4):
        p = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + f, 'https://rift-runners-speech.jimmaoscott.workers.dev/check?ref=' + r['ref']], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except Exception: j = {}
        if j.get('status'): break
    return {**r, 'json': j}
with ThreadPoolExecutor(8) as ex: out = list(ex.map(one, rows))
open('replies-choices.jsonl', 'w').write('\n'.join(json.dumps(o, ensure_ascii=False) for o in out) + '\n')
print(len(out), 'clips,', sum(1 for o in out if o.get('noclip')), 'without a clip,', sum(1 for o in out if not o.get('noclip') and not o['json'].get('status')), 'no answer')
