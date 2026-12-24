"""Shifting Sands robot voice test for S-431 (Dec 24, 2026): a wrong vowel with r (expert for export), and the words the mic accepted from Mr. Scott.
python3 gen.py --list prints the plan. Run from a folder that holds voices/ (see ../README.md); writes clips/ and manifest.json."""
import json, os, subprocess, sys, wave, warnings
warnings.simplefilter("ignore")
SPK = (12, 87, 203, 415, 640)
# (target, what is said, espeak sounds, 1 = read right / 0 = planned wrong, the tile the slip sits in; END = the ending or the root itself)
P = [
("export","expert","ˈɛkspɜːt",0,"END"),("export","expart","ɛkspˈɑːɹt",0,"END"),
("report","report","ɹɪpˈɔːɹt",1,""),("report","repart","ɹɪpˈɑːɹt",0,"END"),("report","repert","ɹɪpˈɜːt",0,"END"),
("portable","portable","pˈɔːɹtəbəl",1,""),("portable","partable","pˈɑːɹtəbəl",0,"port"),("portable","pertable","pˈɜːtəbəl",0,"port"),
("perform","perform","pɚfˈɔːɹm",1,""),("perform","preform","pɹiːfˈɔːɹm",0,"per"),("perform","perfarm","pɚfˈɑːɹm",0,"END"),("perform","perfirm","pɚfˈɜːm",0,"END"),
("inform","inform","ɪnfˈɔːɹm",1,""),("inform","infarm","ɪnfˈɑːɹm",0,"END"),("inform","infirm","ɪnfˈɜːm",0,"END"),
("remarkable","remarkable","ɹɪmˈɑːɹkəbəl",1,""),("remarkable","remerkable","ɹɪmˈɜːkəbəl",0,"mark"),
("affordable","affirdable","ɐfˈɜːdəbəl",0,"ford"),
("departure","departure","dɪpˈɑːɹtʃɚ",1,""),("departure","deperture","dɪpˈɜːtʃɚ",0,"par"),
("version","version","vˈɜːʒən",1,""),("version","vorsion","vˈɔːɹʒən",0,"ver"),("version","varsion","vˈɑːɹʒən",0,"ver"),
("furniture","furniture","fˈɜːnɪtʃɚ",1,""),("furniture","farniture","fˈɑːɹnɪtʃɚ",0,"fur"),("furniture","forniture","fˈɔːɹnɪtʃɚ",0,"fur"),
("distract","distract","dɪstɹˈækt",1,""),("distract","district","dˈɪstɹɪkt",0,"END"),
("prediction","prediction","pɹɪdˈɪkʃən",1,""),("prediction","predaction","pɹɪdˈækʃən",0,"predic"),
("adventure","idventure","ɪdvˈɛntʃɚ",0,"ad"),
("predict","predict","pɹɪdˈɪkt",1,""),("predict","predact","pɹɪdˈækt",0,"END"),
("action","auction","ˈɔːkʃən",0,"ac"),("fracture","frocture","fɹˈɑːktʃɚ",0,"frac"),
]
if "--list" in sys.argv:
    for t in P: print(*t)
    n = len(P) * len(SPK); print(len(P), "readings,", len({t[0] for t in P}), "words,", n, "clips, about $%.2f" % (n * 2 / 3600)); sys.exit()
def pat(w): return "ture" if w.endswith("ture") else "able" if w[-4:] in ("able", "ible") else "tion_sion" if w[-4:] in ("tion", "sion") else "roots"
from piper import PiperVoice, SynthesisConfig
import glob
v = PiperVoice.load(glob.glob("voices/**/*.onnx", recursive=True)[0])
os.makedirs("clips", exist_ok=True); man = []
for spk in SPK:
    for tgt, said, ph, ok, want in P:
        out = f"clips/{tgt}__{said}__{spk}.wav"
        with wave.open("clips/raw.wav", "wb") as wf:
            v.synthesize_wav(f"[[ {ph} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","clips/raw.wav","-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out], check=True)
        m = dict(ref=tgt, target=tgt, said=said, ok=ok, voice=f"libri{spk}", file=out, phon=ph, level="w7-l4", world=7, pattern=pat(tgt), kind="word")
        if want: m["want"] = want
        man.append(m)
json.dump(man, open("manifest.json", "w"), ensure_ascii=False, indent=0)
print(len(man), "clips")
