import json, os, subprocess, wave, warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load("voices/en-us-libritts-high/en-us-libritts-high.onnx")
FIX={'midle': 'mˈaɪdəl', 'finich': 'fˈɪnɪtʃ', 'happigh': 'hˈæpaɪ', 'dirtigh': 'dˈɜːɾaɪ', 'plentigh': 'plˈɛntaɪ', 'fiftigh': 'fˈɪftaɪ', 'symple': 'sˈaɪmpəl', 'romot': 'ɹˈoʊmɑːt', 'sepret': 'sˈiːpɹᵻt', 'caple': 'kˈeɪpəl', 'preblem': 'pɹˈɛbləm', 'escope': 'ɛskˈoʊp', 'repcue': 'ɹˈɛpkjuː', 'sotellite': 'sˈɑːɾəlˌaɪt', 'sabellite': 'sˈæbəlˌaɪt', 'diffipult': 'dˈɪfɪpəlt', 'hunbred': 'hˈʌnbɹɪd', 'inspant': 'ˈɪnspənt', 'reapt': 'ɹiˈæpt', 'riok': 'ɹˈaɪək', 'quiek': 'kwˈaɪək', 'downcown': 'dˈaʊnkaʊn'}
ph=lambda w: FIX.get(w) or ''.join(''.join(s) for s in v.phonemize(w))
sel=json.load(open('sel.json')); os.makedirs("clips",exist_ok=True); man=[]; secs=0
for s in sel:
    for said,ok in [(s['w'],1)]+[(o,0) for o in s['options']]:
        p=ph(said)
        for spk in (12,87,203,415,640):
            out=f"clips/{s['level']}__{s['w']}__{said}__{spk}.wav"
            if not os.path.exists(out):
                with wave.open("clips/raw.wav","wb") as wf:
                    v.synthesize_wav(f"[[ {p} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
                subprocess.run(["ffmpeg","-y","-loglevel","error","-i","clips/raw.wav","-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
            with wave.open(out) as w: secs+=w.getnframes()/16000
            man.append(dict(level=s['level'],world=s['world'],target=s['w'],ref=s['ref'],kind=s['kind'],pattern=s['pattern'],vowelSound=s['vowelSound'],noSpeak=s['noSpeak'],said=said,phon=p,ok=ok,voice=f"libri{spk}",file=out))
json.dump(man,open("manifest.json","w"),ensure_ascii=False,indent=0)
print(len(man),"clips",round(secs/60,1),"minutes of audio")
