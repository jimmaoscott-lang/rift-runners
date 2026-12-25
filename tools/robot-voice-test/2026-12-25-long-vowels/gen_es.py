import json,subprocess,sys,wave,warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
W={"matches":"mˈætʃ","boxes":"bˈɑːks","wishes":"wˈɪʃ","branches":"bɹˈæntʃ","classes":"klˈæs","flashes":"flˈæʃ","torches":"tˈɔːɹtʃ","establishes":"ɪstˈæblɪʃ"}
spk=int(sys.argv[1]); v=PiperVoice.load("/home/claude/voices/v/en-us-libritts-high.onnx"); man=[]
for w,b in W.items():
    for s,e,ok in((w,"ɪz",1),(w+" (uhz)","əz",1),(w[:-2]+"ees","iːz",0)):
        raw=f"clips/raw{spk}.wav"; out=f"clips/{spk}_{w}_{e[0]}.wav"
        with wave.open(raw,"wb") as wf: v.synthesize_wav(f"[[ {b}{e} ]]",wf,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
        man.append(dict(ref=w,target=w,said=s,ok=ok,voice=f"libri{spk}",file=out,phon=b+e,pattern="s_es",kind="word"))
json.dump(man,open(f"m{spk}.json","w"))
