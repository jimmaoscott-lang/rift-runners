import json, os, subprocess, wave, warnings
warnings.simplefilter("ignore")
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load("voices/en-us-libritts-high/en-us-libritts-high.onnx")
SPK=(12,87,203,415,640)
P=[
("faster","faster","fˈæstɚ",1),("faster","fastest","fˈæstɪst",0),("faster","fast","fˈæst",0),("faster","fasta","fˈæstə",1),
("bigger","bigger","bˈɪɡɚ",1),("bigger","biggest","bˈɪɡɪst",0),("bigger","big","bˈɪɡ",0),
("teacher","teacher","tˈiːtʃɚ",1),("teacher","teaching","tˈiːtʃɪŋ",0),("teacher","teach","tˈiːtʃ",0),
("happier","happier","hˈæpiɚ",1),("happier","happy","hˈæpi",0),("happier","happiest","hˈæpiɪst",0),
("safer","safer","sˈeɪfɚ",1),("safer","safest","sˈeɪfɪst",0),("safer","saffer","sˈæfɚ",0),("safer","safe","sˈeɪf",0),
("biggest","biggest","bˈɪɡɪst",1),("biggest","bigger","bˈɪɡɚ",0),("biggest","big","bˈɪɡ",0),("biggest","bigges","bˈɪɡɪs",1),
("strongest","strongest","stɹˈɔːŋɡɪst",1),("strongest","stronger","stɹˈɔːŋɡɚ",0),("strongest","strong","stɹˈɔːŋ",0),
("quickly","quickly","kwˈɪkli",1),("quickly","quick","kwˈɪk",0),("quickly","quicker","kwˈɪkɚ",0),("quickly","quicklie","kwˈɪklaɪ",0),
("happily","happily","hˈæpɪli",1),("happily","happy","hˈæpi",0),("happily","happiness","hˈæpinəs",0),
("careful","careful","kˈɛɹfəl",1),("careful","careless","kˈɛɹləs",0),("careful","care","kˈɛɹ",0),
("helpless","helpless","hˈɛlpləs",1),("helpless","helpful","hˈɛlpfəl",0),("helpless","help","hˈɛlp",0),
("darkness","darkness","dˈɑːɹknəs",1),("darkness","darker","dˈɑːɹkɚ",0),("darkness","dark","dˈɑːɹk",0),("darkness","darkest","dˈɑːɹkɪst",0),
("kindness","kindness","kˈaɪndnəs",1),("kindness","kineness","kˈaɪnnəs",1),("kindness","kind","kˈaɪnd",0),
("payment","payment","pˈeɪmənt",1),("payment","pay","pˈeɪ",0),("payment","paymen","pˈeɪmən",1),
("exactly","exactly","ɪɡzˈæktli",1),("exactly","exackly","ɪɡzˈækli",1),("exactly","exact","ɪɡzˈækt",0),
("development","development","dɪvˈɛləpmənt",1),("development","develop","dɪvˈɛləp",0),
("zumpest","zumpest","zˈʌmpɪst",1),("zumpest","zumper","zˈʌmpɚ",0),("zumpest","zump","zˈʌmp",0),
("flimper","flimper","flˈɪmpɚ",1),("flimper","flimpest","flˈɪmpɪst",0),("flimper","flimp","flˈɪmp",0),
("shogly","shogly","ʃˈɑːɡli",1),("shogly","shog","ʃˈɑːɡ",0),
]
os.makedirs("clips",exist_ok=True); man=[]; secs=0
for spk in SPK:
    for tgt,said,ph,ok in P:
        out=f"clips/{tgt}__{said}__{spk}.wav"
        with wave.open("clips/raw.wav","wb") as wf:
            v.synthesize_wav(f"[[ {ph} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","clips/raw.wav","-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out],check=True)
        with wave.open(out) as w: secs+=w.getnframes()/16000
        man.append(dict(target=tgt,said=said,ok=ok,voice=f"libri{spk}",file=out))
json.dump(man,open("manifest.json","w"),ensure_ascii=False,indent=0)
print(len(man),"clips",round(secs/60,1),"minutes of audio")
