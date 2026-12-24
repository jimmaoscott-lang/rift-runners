"""Shifting Sands robot voice test for S-430 (Dec 24, 2026): slips before the ending, to see which tile the mic names.
python3 gen.py --list prints the plan. Run from a folder that holds voices/ (see ../README.md); writes clips/ and manifest.json."""
import json, os, subprocess, sys, wave, warnings
warnings.simplefilter("ignore")
SPK = (12, 87, 203, 415, 640)
# (target, what is said, espeak sounds, 1 = read right / 0 = planned wrong, the tile the slip sits in; END = the ending or the root itself)
P = [
("expansion","expansion","ɛkspˈænʃən",1,""),("expansion","espansion","ɛspˈænʃən",0,"ex"),("expansion","expunsion","ɛkspˈʌnʃən",0,"pan"),("expansion","expander","ɛkspˈændɚ",0,"END"),
("extension","extension","ɛkstˈɛnʃən",1,""),("extension","estension","ɛstˈɛnʃən",0,"ex"),("extension","extansion","ɛkstˈænʃən",0,"ten"),("extension","extend","ɛkstˈɛnd",0,"END"),
("explosion","esplosion","ɛsplˈoʊʒən",0,"ex"),("explosion","explozzhun","ɛksplˈɑːʒən",0,"plo"),
("invasion","unvasion","ʌnvˈeɪʒən",0,"in"),("invasion","invosion","ɪnvˈoʊʒən",0,"va"),
("protection","protection","pɹətˈɛkʃən",1,""),("protection","pretection","pɹiːtˈɛkʃən",0,"pro"),("protection","protaction","pɹətˈækʃən",0,"tec"),("protection","protector","pɹətˈɛktɚ",0,"END"),
("inspection","inspaction","ɪnspˈækʃən",0,"spec"),("inspection","unspection","ʌnspˈɛkʃən",0,"in"),
("construction","constriction","kənstɹˈɪkʃən",0,"struc"),("construction","instruction","ɪnstɹˈʌkʃən",0,"con"),
("information","information","ɪnfɚmˈeɪʃən",1,""),("information","inflamation","ɪnfləmˈeɪʃən",0,"for"),("information","informahtion","ɪnfɚmˈɑːʃən",0,"ma"),("information","conformation","kɑːnfɚmˈeɪʃən",0,"in"),
("adventure","adventure","ædvˈɛntʃɚ",1,""),("adventure","advanture","ædvˈæntʃɚ",0,"ven"),("adventure","inventure","ɪnvˈɛntʃɚ",0,"ad"),("adventure","advention","ædvˈɛnʃən",0,"END"),
("departure","deporture","dɪpˈɔːɹtʃɚ",0,"par"),
("enjoyable","enjayable","ɛndʒˈeɪəbəl",0,"joy"),
("predictable","predactable","pɹɪdˈæktəbəl",0,"dict"),
("affordable","affardable","ɐfˈɑːɹdəbəl",0,"ford"),
("remarkable","remorkable","ɹɪmˈɔːɹkəbəl",0,"mark"),
("dependable","dependable","dɪpˈɛndəbəl",1,""),("dependable","depandable","dɪpˈændəbəl",0,"pend"),("dependable","depender","dɪpˈɛndɚ",0,"END"),
("reasonable","rizzonable","ɹˈɪzənəbəl",0,"rea"),
("invisible","invisible","ɪnvˈɪzəbəl",1,""),("invisible","invosible","ɪnvˈɑːzəbəl",0,"vis"),("invisible","unvisible","ʌnvˈɪzəbəl",0,"in"),
("incredible","incrudible","ɪnkɹˈʌdəbəl",0,"cred"),
("tension","tansion","tˈænʃən",0,"ten"),("mixture","maxture","mˈækstʃɚ",0,"mix"),("capture","cupture","kˈʌptʃɚ",0,"cap"),
("washable","wishable","wˈɪʃəbəl",0,"wash"),("possible","passible","pˈæsəbəl",0,"poss"),("action","ection","ˈɛkʃən",0,"ac"),
("export","export","ɛkspˈɔːɹt",1,""),("export","esport","ɛspˈɔːɹt",0,"ex"),("export","expert","ˈɛkspɜːt",0,"END"),
("predict","perdict","pɚdˈɪkt",0,"pre"),("distract","destruct","dɪstɹˈʌkt",0,"END"),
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
