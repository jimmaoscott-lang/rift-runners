import json, os, subprocess, wave, sys, warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
V="../voices/"
VOICES=[("lessac","en-us-lessac-medium",None),("ryan","en-us-ryan-medium",None),("amy","en-us-amy-low",None)]+[("libri%d"%s,"en-us-libritts-high",s) for s in (12,87,203,415,640)]
# target, said label, phonemes, should the game accept?
P=[
("jab","jab","dʒˈæb",1),("jab","job","dʒˈɑːb",0),("jab","jib","dʒˈɪb",0),
("next","next","nˈɛkst",1),("next","nest","nˈɛst",0),("next","net","nˈɛt",0),
("moth","moth","mˈɑːθ",1),("moth","mot","mˈɑːt",0),("moth","moss","mˈɑːs",0),
("peg","peg","pˈɛɡ",1),("peg","pig","pˈɪɡ",0),("peg","beg","bˈɛɡ",0),
("bike","bike","bˈaɪk",1),("bike","bake","bˈeɪk",0),("bike","bick","bˈɪk",0),
("flerth","flerth","flˈɜːθ",1),("flerth","florth","flˈɔːɹθ",0),("flerth","flarth","flˈɑːɹθ",0),("flerth","fleth","flˈɛθ",0),
("sherl","sherl","ʃˈɜːl",1),("sherl","shorl","ʃˈɔːɹl",0),("sherl","sharl","ʃˈɑːɹl",0),("sherl","shell","ʃˈɛl",0),
("zess","zess","zˈɛs",1),("zess","sess","sˈɛs",0),("zess","zet","zˈɛt",0),
("chib","chib","tʃˈɪb",1),("chib","shib","ʃˈɪb",0),("chib","cheb","tʃˈɛb",0),
("veng","veng","vˈɛŋ",1),("veng","ven","vˈɛn",0),("veng","vang","vˈæŋ",0),
]
os.makedirs("clips",exist_ok=True); man=[]
loaded={}
for vn,vf,spk in VOICES:
    if vf not in loaded: loaded[vf]=PiperVoice.load(f"{V}{vf}/{vf}.onnx")
    v=loaded[vf]
    for tgt,said,ph,ok in P:
        raw=f"clips/raw.wav"; out=f"clips/{tgt}__{said}__{vn}.wav"
        with wave.open(raw,"wb") as wf:
            v.synthesize_wav(f"[[ {ph} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
        man.append(dict(target=tgt,said=said,ok=ok,voice=vn,file=out))
json.dump(man,open("manifest.json","w"),ensure_ascii=False,indent=0)
print(len(man),"clips")
