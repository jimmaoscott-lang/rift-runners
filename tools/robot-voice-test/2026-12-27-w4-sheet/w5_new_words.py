"""Dec 27: the 24 real words that take the place of World 5 made-up words (prompt S-513), read right by nine voices.
Usage, from a scratch folder with voice/*.onnx: python3 w5_new_words.py -> clips/, manifest.json. Then send.py and score.mts."""
import json, os, subprocess, wave, glob
W = dict(ar='sparse starve shard barge bark yarn', or_='ford', er='verge terse', ir='girth quirk mirth', ur='purge lurch blurt spurt urn spurn', ore='pore fore', oar='hoarse', are='blare pare', ear='rear')
VS = dict(ar='ar', or_='or', er='er', ir='er', ur='er', ore='or', oar='or', are='air', ear='ear')
from piper import PiperVoice, SynthesisConfig
pv = PiperVoice.load(glob.glob('voice/**/*.onnx', recursive=True)[0]); os.makedirs('clips', exist_ok=True); jobs = []
for p, ws in W.items():
    for w in ws.split():
        for v in ['rms', 'slt', 'awb', 'lib12', 'lib87', 'lib203', 'lib415', 'lib640', 'lib300']:
            f = f'clips/{w}_{v}.wav'; raw = f + '.raw.wav'
            if v.startswith('lib'):
                with wave.open(raw, 'wb') as fh: pv.synthesize_wav(w.capitalize() + '.', fh, syn_config=SynthesisConfig(speaker_id=int(v[3:]), length_scale=1.15))
            else: subprocess.run(['flite', '-voice', v, '-t', w, '-o', raw], check=True, stdout=subprocess.DEVNULL)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True); os.remove(raw)
            jobs.append(dict(target=w, ref=w, said=w, ok=1, rule='right', voice=v, pattern=p.strip('_'), rune=False, vowelSound=VS[p], missed=0, file=f))
json.dump(jobs, open('manifest.json', 'w')); print(len(jobs), 'clips')
