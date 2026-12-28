"""Tries other checker spellings (azureRef) for made-up words the checker reads another way. Nine voices say each word right
and as its wrong readings; every clip goes to the checker once per spelling. Usage, from a scratch folder with voice/*.onnx:
python3 refs.py STUDIO_DIR -> replies-refs2.jsonl"""
import json, os, re, subprocess, sys, wave, glob
from concurrent.futures import ThreadPoolExecutor
SRC = open(sys.argv[1] + '/src/data/level1.ts').read()
# word: refs to try, then readings: (said, flite sounds, piper IPA, ok)
T = dict(
 houn=(['houn', 'howne'], [('houn', 'hh aw n', 'hˈaʊn', 1), ('hoon', 'hh uw n', 'hˈuːn', 0), ('hone', 'hh ow n', 'hˈoʊn', 0), ('hon', 'hh aa n', 'hˈɑːn', 0), ('han', 'hh ae n', 'hˈæn', 0)]),
 thoab=(['thoab', 'thobe'], [('thoab', 'th ow b', 'θˈoʊb', 1), ('thob', 'th aa b', 'θˈɑːb', 0), ('thab', 'th ae b', 'θˈæb', 0), ('thoob', 'th uw b', 'θˈuːb', 0)]),
 rupe=(['rupe', 'roop', 'roupe'], [('rupe', 'r uw p', 'ɹˈuːp', 1), ('rup', 'r ah p', 'ɹˈʌp', 0), ('rope', 'r ow p', 'ɹˈoʊp', 0)]),
 doip=(['doip', 'doyp', 'doipe'], [('doip', 'd oy p', 'dˈɔɪp', 1), ('dop', 'd aa p', 'dˈɑːp', 0), ('dope', 'd ow p', 'dˈoʊp', 0), ('dip', 'd ih p', 'dˈɪp', 0)]),
 stug=(['stugg', 'stug', 'stuhg'], [('stug', 's t ah g', 'stˈʌɡ', 1), ('stog', 's t aa g', 'stˈɑːɡ', 0), ('stig', 's t ih g', 'stˈɪɡ', 0), ('stag', 's t ae g', 'stˈæɡ', 0)]),
 theng=(['theng', 'thehng', 'thengg'], [('theng', 'th eh ng', 'θˈɛŋ', 1), ('thing', 'th ih ng', 'θˈɪŋ', 0), ('thang', 'th ae ng', 'θˈæŋ', 0), ('thung', 'th ah ng', 'θˈʌŋ', 0)]),
 lufe=(['lufe', 'loof'], [('lufe', 'l uw f', 'lˈuːf', 1), ('luff', 'l ah f', 'lˈʌf', 0), ('loaf', 'l ow f', 'lˈoʊf', 0)]),
 plaip=(['plaip', 'plape'], [('plaip', 'p l ey p', 'plˈeɪp', 1), ('plap', 'p l ae p', 'plˈæp', 0), ('plep', 'p l eh p', 'plˈɛp', 0)]),
 grob=(['grahb', 'grob', 'grobb'], [('grob', 'g r aa b', 'ɡɹˈɑːb', 1), ('grab', 'g r ae b', 'ɡɹˈæb', 0), ('grub', 'g r ah b', 'ɡɹˈʌb', 0), ('grobe', 'g r ow b', 'ɡɹˈoʊb', 0)]),
 vede=(['vede', 'veed'], [('vede', 'v iy d', 'vˈiːd', 1), ('ved', 'v eh d', 'vˈɛd', 0), ('vade', 'v ey d', 'vˈeɪd', 0), ('vid', 'v ih d', 'vˈɪd', 0)]))
def entry(w):
    m = re.search(r"\{ w: '%s', kind: '(\w+)', pattern: '(\w+)'[^\n]*" % w, SRC); line = m.group(0)
    return dict(pattern=m.group(2), vowelSound=(re.search(r"vowelSound: '([^']+)'", line) or [None, None])[1])
from piper import PiperVoice, SynthesisConfig
pv = PiperVoice.load(glob.glob('voice/**/*.onnx', recursive=True)[0]); os.makedirs('clips', exist_ok=True); jobs = []
for w, (refs, reads) in T.items():
    e = entry(w)
    for said, fl, ipa, ok in reads:
        for v in ['rms', 'slt', 'awb', 'lib12', 'lib87', 'lib203', 'lib415', 'lib640', 'lib300']:
            f = f'clips/{w}_{said}_{v}.wav'; raw = f + '.raw.wav'
            if not os.path.exists(f):
                if v.startswith('lib'):
                    with wave.open(raw, 'wb') as fh: pv.synthesize_wav('[[ %s ]].' % ipa, fh, syn_config=SynthesisConfig(speaker_id=int(v[3:]), length_scale=1.15))
                else: subprocess.run(['flite', '-voice', v, '-p', 'pau ' + fl + ' pau', '-o', raw], check=True, stdout=subprocess.DEVNULL)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True); os.remove(raw)
            for ref in refs: jobs.append(dict(target=w, ref=ref, said=said, ok=ok, voice=v, pattern=e['pattern'], rune=True, vowelSound=e['vowelSound'], file=f))
print(len(jobs), 'sends')
def one(m):
    j = {}
    for a in range(4):
        p = subprocess.run(['curl', '-sS', '-m', '40', '-X', 'POST', '-H', 'Origin: https://jimmaoscott-lang.github.io', '-H', 'Content-Type: audio/wav', '--data-binary', '@' + m['file'], 'https://rift-runners-speech.jimmaoscott.workers.dev/check?ref=' + m['ref']], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except Exception: j = {}
        if j.get('status'): break
    return {**{k: v for k, v in m.items() if k != 'file'}, 'json': j}
with ThreadPoolExecutor(8) as ex: out = list(ex.map(one, jobs))
open('replies-refs2.jsonl', 'w').write('\n'.join(json.dumps(o, ensure_ascii=False) for o in out) + '\n')
