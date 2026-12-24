import json, os, subprocess, wave, warnings, re
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load("voices/x/en-us-libritts-high.onnx")
ON={'j':'dʒ','ch':'tʃ','sh':'ʃ','y':'j'}; V={'a':'æ','e':'ɛ','i':'ɪ','o':'ɑː','u':'ʌ'}
CO={'b':'b','t':'t','p':'p','d':'d','g':'ɡ','m':'m','n':'n','mp':'mp','ll':'l','nk':'ŋk','ff':'f','tch':'tʃ','ck':'k','sh':'ʃ','ch':'tʃ','th':'θ','ng':'ŋ','ss':'s','x':'ks','s':'s','k':'k','l':'l','f':'f','zz':'z','z':'z','st':'st','nt':'nt','lf':'lf','nd':'nd','ft':'ft','lk':'lk','lp':'lp','sk':'sk','lt':'lt','pt':'pt','ct':'kt','sp':'sp','mb':'m'}
def ph(w):
    m=re.match(r'(j|ch|sh|y)([aeiou])(.+)$',w); return ON[m.group(1)]+'ˈ'+V[m.group(2)]+CO[m.group(3)]
sel=json.load(open('sel-pal.json')); man=[]; secs=0
for s in sel:
    for said,ok in [(s['w'],1)]+[(o,0) for o in s['options']]:
        p=ph(said)
        for spk in (12,87,203,415,640):
            out=f"clips/pal__{s['w']}__{said}__{spk}.wav"
            if not os.path.exists(out):
                raw=f"clips/raw{os.getpid()}.wav"
                with wave.open(raw,"wb") as wf:
                    v.synthesize_wav(f"[[ {p} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
                subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
            with wave.open(out) as w: secs+=w.getnframes()/16000
            man.append(dict(level=s['level'],world=s['world'],target=s['w'],ref=s['ref'],kind=s['kind'],pattern=s['pattern'],vowelSound=s['vowelSound'],noSpeak=s['noSpeak'],said=said,phon=p,ok=ok,voice=f"libri{spk}",file=out,set='pal'))
json.dump(man,open("manifest-pal.json","w"),ensure_ascii=False,indent=0)
print(len(man),"clips",round(secs/60,1),"minutes of audio")
