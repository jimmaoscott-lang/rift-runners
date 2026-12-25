import json,subprocess,sys,wave,warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
W={"fan":"f~n","wham":"w~m","clam":"kl~m","span":"sp~n","hand":"h~nd","sand":"s~nd","land":"l~nd","band":"b~nd","camp":"k~mp","lamp":"l~mp","ramp":"ɹ~mp","hang":"h~ŋ","fang":"f~ŋ","thank":"θ~ŋk","bank":"b~ŋk","tank":"t~ŋk","rank":"ɹ~ŋk","blank":"bl~ŋk","sank":"s~ŋk","hands":"h~ndz","plans":"pl~nz","plan":"pl~n","stamp":"st~mp","grand":"ɡɹ~nd"}
spk=int(sys.argv[1]); v=PiperVoice.load("/home/claude/voices/v/en-us-libritts-high.onnx"); man=[]
for w,b in W.items():
    for s,x,ok in((w,"ˈæ",1),(w+" (long a)","ˈeɪ",0)):
        raw=f"clips/raw{spk}.wav"; out=f"clips/{spk}_{w}_{ok}.wav"; ph=b.replace("~",x)
        with wave.open(raw,"wb") as wf: v.synthesize_wav(f"[[ {ph} ]]",wf,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
        man.append(dict(ref=w,target=w,said=s,ok=ok,voice=f"libri{spk}",file=out,phon=ph,kind="word"))
json.dump(man,open(f"m{spk}.json","w"))
