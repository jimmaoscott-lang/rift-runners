# Short e and short i before n or m: right, and with a long e. Then short e words: right, and with a short u.
import json,subprocess,sys,wave,warnings,os
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
E={"pen":"p~n","hem":"h~m","den":"d~n","then":"ð~n","when":"w~n","stem":"st~m","bend":"b~nd","send":"s~nd","blend":"bl~nd"}
I={"win":"w~n","pin":"p~n","fin":"f~n","shin":"ʃ~n","chin":"tʃ~n","thin":"θ~n","whim":"w~m","grin":"ɡɹ~n","spin":"sp~n"}
U={"net":"n~t","bed":"b~d","peg":"p~ɡ","step":"st~p","deck":"d~k","jet":"dʒ~t","fed":"f~d"}
rows=[(w,b,"ˈɛ","ˈiː","long e") for w,b in E.items()]+[(w,b,"ˈɪ","ˈiː","long e") for w,b in I.items()]+[(w,b,"ˈɛ","ˈʌ","short u") for w,b in U.items()]
v=PiperVoice.load(sys.argv[1])
for spk in map(int,sys.argv[2:]):
    man=[]
    for w,b,r,x,n in rows:
        for s,q,ok in((w,r,1),(f"{w} ({n})",x,0)):
            raw=f"clips/raw{spk}.wav"; out=f"clips/{spk}_{w}_{ok}.wav"; ph=b.replace("~",q)
            with wave.open(raw,"wb") as wf: v.synthesize_wav(f"[[ {ph} ]]",wf,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.15))
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
            man.append(dict(ref=w,target=w,said=s,ok=ok,voice=f"libri{spk}",file=out,phon=ph,kind="word"))
    json.dump(man,open(f"m{spk}.json","w"))
