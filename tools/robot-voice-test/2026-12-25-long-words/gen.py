import json,subprocess,sys,wave,warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
P=[("explorer","explaner","ɪksplˈænɚ",0),("explorer","exploder","ɪksplˈoʊdɚ",0),("misunderstand","misunderstand","mˌɪsʌndɚstˈænd",1),("misunderstand","misunnerstand","mˌɪsʌnɚstˈænd",1),("misunderstand","misunderstan (soft d)","mˌɪsʌndɚstˈæn",1),("misunderstand","miss-understand (slow)","mˈɪs ʌndɚstˈænd",1),
("misunderstand","understand","ˌʌndɚstˈænd",0),("misunderstand","misinform","mˌɪsɪnfˈɔːɹm",0),
("explorer","explorer","ɪksplˈɔːɹɚ",1),("explorer","explainer","ɪksplˈeɪnɚ",0),("explorer","explore","ɪksplˈɔːɹ",0),]
spk=int(sys.argv[1]); v=PiperVoice.load("/home/claude/voices/v/en-us-libritts-high.onnx"); man=[]
for i,(t,s,ph,ok) in enumerate(P):
    raw=f"clips/raw{spk}.wav"; out=f"clips/{spk}_{i}.wav"
    with wave.open(raw,"wb") as wf: v.synthesize_wav(f"[[ {ph} ]]",wf,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.15))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
    man.append(dict(ref=t,target=t,said=s,ok=ok,voice=f"libri{spk}",file=out,phon=ph))
json.dump(man,open(f"m{spk}.json","w"))
