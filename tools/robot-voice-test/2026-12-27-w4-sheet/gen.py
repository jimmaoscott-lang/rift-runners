"""Dec 27: the 17 words Mr. Scott missed on the first try in World 4 on Hard, plus three he did not miss (paif, glaim, train).
Right readings only. flite rms, slt, awb from sounds; piper libritts speakers from sounds (made-up) or text (real).
Usage, from a scratch folder with voice/*.onnx: python3 gen.py STUDIO_DIR  -> clips/, manifest.json"""
import json, os, re, subprocess, sys, wave, glob
from concurrent.futures import ThreadPoolExecutor
SRC = open(sys.argv[1] + '/src/data/level1.ts').read()
# word: (flite sounds, espeak IPA for piper)
PH = dict(praif=('p r ey f', 'pɹˈeɪf'), thaid=('th ey d', 'θˈeɪd'), thoab=('th ow b', 'θˈoʊb'), glooch=('g l uw ch', 'ɡlˈuːtʃ'), smue=('s m uw', 'smˈuː'),
  houn=('hh aw n', 'hˈaʊn'), clouch=('k l aw ch', 'klˈaʊtʃ'), speeth=('s p iy th', 'spˈiːθ'), dreesh=('d r iy sh', 'dɹˈiːʃ'),
  grain=('g r ey n', ''), mouth=('m aw th', ''), brown=('b r aw n', ''), shawl=('sh ao l', ''), true=('t r uw', ''), health=('hh eh l th', ''),
  reef=('r iy f', ''), gloom=('g l uw m', ''), paif=('p ey f', 'pˈeɪf'), glaim=('g l ey m', 'ɡlˈeɪm'), train=('t r ey n', ''))
MISSED = dict(praif=5, glooch=2, houn=2)
def entry(w):
    m = re.search(r"\{ w: '%s', kind: '(\w+)', pattern: '(\w+)'[^\n]*" % w, SRC); line = m.group(0)
    g = lambda k: (re.search(k + r": '([^']+)'", line) or [None, None])[1]
    return dict(kind=m.group(1), pattern=m.group(2), azureRef=g('azureRef'), vowelSound=g('vowelSound'))
jobs = []
for w, (fl, ipa) in PH.items():
    e = entry(w)
    for v in ['rms', 'slt', 'awb', 'lib12', 'lib87', 'lib203', 'lib415', 'lib640', 'lib300']:
        jobs.append(dict(target=w, ref=e['azureRef'] or w, said=w, ok=1, rule='right', voice=v, phon=fl, ipa=ipa, pattern=e['pattern'], rune=e['kind'] == 'rune', vowelSound=e['vowelSound'], missed=MISSED.get(w, 0 if w in ('paif', 'glaim', 'train') else 1), file=f'clips/{w}_{v}.wav'))
os.makedirs('clips', exist_ok=True)
from piper import PiperVoice, SynthesisConfig
pv = PiperVoice.load(glob.glob('voice/**/*.onnx', recursive=True)[0])
def fin(raw, out):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', out], check=True); os.remove(raw)
for r in jobs:
    v = r['voice']; raw = r['file'] + '.raw.wav'
    if v.startswith('lib'):
        text = ('[[ %s ]].' % r['ipa']) if r['ipa'] else r['said'].capitalize() + '.'
        with wave.open(raw, 'wb') as f: pv.synthesize_wav(text, f, syn_config=SynthesisConfig(speaker_id=int(v[3:]), length_scale=1.15))
    else: subprocess.run(['flite', '-voice', v, '-p', 'pau ' + r['phon'] + ' pau', '-o', raw], check=True, stdout=subprocess.DEVNULL)
    fin(raw, r['file'])
json.dump(jobs, open('manifest.json', 'w')); print(len(jobs), 'clips')
