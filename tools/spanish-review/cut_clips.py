"""Cuts the sounds the Spanish audio test plays out of the Studio's sound files, into assets/audio/spanish/: the recorded Spanish clips,
and en/ with each English example word of the sound tips. Writes recorded-clips.json.
Usage: python3 -I tools/spanish-review/cut_clips.py STUDIO_FOLDER     (run tip-steps.mts first; needs ffmpeg; about 10 seconds)"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.normpath(os.path.join(here, '..', '..')); A = os.path.join(sys.argv[1], 'public/assets/audio')
out = os.path.join(root, 'assets/audio/spanish'); os.makedirs(os.path.join(out, 'en'), exist_ok=True)
man = lambda d: json.load(open(os.path.join(A, d, 'manifest.json'), encoding='utf-8'))
def cut(d, v, f, *more): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(v[0]), '-t', str(v[1]), '-i', os.path.join(A, d, 'sprite.mp3'), '-ac', '1', *more, '-map_metadata', '-1', os.path.join(out, f)], check=True)
said = json.load(open(os.path.join(root, 'game/data/strings.json'), encoding='utf-8'))['es']; clips, jobs, words = [], [], {}
for d, kind in (('words', 'word'), ('ui', 'ui')):
    for k, v in man(d)['es'].items():
        f = kind + '-' + re.sub('[^a-z0-9]+', '-', k.lower().translate(str.maketrans('áéíóúñ', 'aeioun'))) + '.mp3'
        clips.append(dict(kind=kind, id=k, file=f, es=k if kind == 'word' else said[k], dur=v[1])); jobs.append((d, v, f, '-b:a', '64k'))
for d in ('words', 'words2', 'words3'):
    for k, v in man(d)['en'].items(): words[k] = (d, v)
need = sorted({s['word'] for t in json.load(open(os.path.join(here, 'tip-steps.json'))).values() for s in t if 'word' in s})
jobs += [(*words[w], 'en/' + w + '.mp3', '-ar', '24000', '-b:a', '40k') for w in need if w in words]
with ThreadPoolExecutor(8) as p: list(p.map(lambda j: cut(*j), jobs))
json.dump(clips, open(os.path.join(here, 'recorded-clips.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(clips), 'Spanish clips,', len(need), 'English words, no clip for', [w for w in need if w not in words])
