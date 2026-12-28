"""Every made-up word of the game, read right by three piper voices from the sounds in docs/word-ipa.json.
Finds spellings the speech checker reads another way (houn as "hoon", thoab as "tho-ab").
Usage, from a scratch folder with voice/*.onnx: python3 sweep.py STUDIO_DIR  -> sweep/, sweep-manifest.json. Then send.py."""
import json, os, re, subprocess, sys, wave, glob, collections
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
ipa = json.load(open(R + '/docs/word-ipa.json'))
src = open(sys.argv[1] + '/src/data/level1.ts').read()
ws = {}
for w, p, rest in re.findall(r"\{ w: '([a-z]+)', kind: 'rune', pattern: '(\w+)'([^\n]*)", src):
    g = lambda k: (re.search(k + r": '([^']+)'", rest) or [None, None])[1]
    ws.setdefault(w, dict(pattern=p, azureRef=g('azureRef'), vowelSound=g('vowelSound')))
if len(sys.argv) > 2: print(collections.Counter(''.join(ipa[w] for w in ws))); sys.exit()
def esp(s):
    s = s.replace('.', '').replace('g', 'ɡ').replace('ɝ', 'ɜː').replace('ɚ', 'ɚ')
    s = re.sub(r'i(?!ː)', 'iː', s.replace('eɪ', 'E').replace('aɪ', 'A').replace('ɔɪ', 'O')); s = re.sub(r'u(?!ː)', 'uː', s.replace('aʊ', 'W').replace('oʊ', 'U'))
    s = s.replace('ɑ', 'ɑː').replace('ɔ', 'ɔː').replace('ɑːː', 'ɑː').replace('ɔːː', 'ɔː')
    return s.replace('E', 'eɪ').replace('A', 'aɪ').replace('O', 'ɔɪ').replace('W', 'aʊ').replace('U', 'oʊ')
from piper import PiperVoice, SynthesisConfig
pv = PiperVoice.load(glob.glob('voice/**/*.onnx', recursive=True)[0]); os.makedirs('sweep', exist_ok=True); jobs = []
for w, e in ws.items():
    for sp in (203, 300, 12):
        f = f'sweep/{w}_{sp}.wav'; raw = f + '.raw.wav'
        jobs.append(dict(target=w, ref=e['azureRef'] or w, said=w, ok=1, rule='right', voice=f'lib{sp}', ipa=ipa[w], pattern=e['pattern'], rune=True, vowelSound=e['vowelSound'], file=f))
        if os.path.exists(f): continue
        with wave.open(raw, 'wb') as fh: pv.synthesize_wav('[[ %s ]].' % esp(ipa[w]), fh, syn_config=SynthesisConfig(speaker_id=sp, length_scale=1.15))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True); os.remove(raw)
json.dump(jobs, open('sweep-manifest.json', 'w')); print(len(jobs), 'clips')
