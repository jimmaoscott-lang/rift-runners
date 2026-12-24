import json, os, subprocess, wave, warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load("voices/x/en-us-libritts-high.onnx")
FIX=json.load(open('fix.json')) if os.path.exists('fix.json') else {}
ph=lambda w: FIX.get(w) or ''.join(''.join(s) for s in v.phonemize(w))
sel=json.load(open('sel.json')); os.makedirs("clips",exist_ok=True); man=[]; secs=0
import sys
if len(sys.argv)>1:
    for s in sel: print(s['world'],s['kind'][:2],s['w'],ph(s['w']),'|',' '.join(f"{o}={ph(o)}" for o in s['options']))
    sys.exit()
for s in sel:
    for said,ok in [(s['w'],1)]+[(o,0) for o in s['options']]:
        p=ph(said)
        for spk in (12,87,203,415,640):
            out=f"clips/{s['level']}__{s['w']}__{said}__{spk}.wav"
            if not os.path.exists(out):
                raw=f"clips/raw{os.getpid()}.wav"
                with wave.open(raw,"wb") as wf:
                    v.synthesize_wav(f"[[ {p} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
                subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
            with wave.open(out) as w: secs+=w.getnframes()/16000
            man.append(dict(level=s['level'],world=s['world'],target=s['w'],ref=s['ref'],kind=s['kind'],pattern=s['pattern'],vowelSound=s['vowelSound'],noSpeak=s['noSpeak'],said=said,phon=p,ok=ok,voice=f"libri{spk}",file=out))
json.dump(man,open("manifest.json","w"),ensure_ascii=False,indent=0)
print(len(man),"clips",round(secs/60,1),"minutes of audio")
