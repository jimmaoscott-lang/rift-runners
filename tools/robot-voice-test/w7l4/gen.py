"""Shifting Sands robot voice test (S-415): makes the clips and manifest.json (Dec 24, 2026). See README.md.
python3 gen.py --list prints the plan and the time it would use, with no voice needed."""
import json, os, subprocess, sys, wave, warnings
warnings.simplefilter("ignore")
SPK = (12, 87, 203, 415, 640)
# (target, what is said, espeak sounds, 1 = read right / 0 = planned wrong / 2 = look only, either answer is fine)
P = [
("action","action","ˈækʃən",1),("action","act","ˈækt",0),("action","acting","ˈæktɪŋ",0),("action","actee-on","ˈæktiɑːn",0),
("station","station","stˈeɪʃən",1),("station","state","stˈeɪt",0),("station","stashun","stˈæʃən",0),("station","stay-see-on","steɪsiˈoʊn",0),
("motion","motion","mˈoʊʃən",1),("motion","motor","mˈoʊɾɚ",0),
("direction","direction","dɚɹˈɛkʃən",1),("direction","dye-rection","daɪɹˈɛkʃən",1),("direction","direct","dɚɹˈɛkt",0),
("inspection","inspection","ɪnspˈɛkʃən",1),("inspection","inspect","ɪnspˈɛkt",0),("inspection","inspector","ɪnspˈɛktɚ",0),("inspection","insection","ɪnsˈɛkʃən",0),
("construction","construction","kənstɹˈʌkʃən",1),("construction","construct","kənstɹˈʌkt",0),("construction","contraction","kəntɹˈækʃən",0),
("information","information","ɪnfɚmˈeɪʃən",1),("information","inform","ɪnfˈɔːɹm",0),("information","infomation","ɪnfəmˈeɪʃən",2),
("tension","tension","tˈɛnʃən",1),("tension","tense","tˈɛns",0),("tension","tenzhun","tˈɛnʒən",2),
("invasion","invasion","ɪnvˈeɪʒən",1),("invasion","invashun","ɪnvˈeɪʃən",2),("invasion","invade","ɪnvˈeɪd",0),("invasion","invazzhun","ɪnvˈæʒən",0),
("explosion","explosion","ɛksplˈoʊʒən",1),("explosion","explode","ɛksplˈoʊd",0),
("version","version","vˈɜːʒən",1),("version","vershun","vˈɜːʃən",1),("version","verse","vˈɜːs",0),
("picture","picture","pˈɪktʃɚ",1),("picture","pick","pˈɪk",0),("picture","pictoor","pˈɪktʊɹ",0),("picture","pitcher","pˈɪtʃɚ",0),
("future","future","fjˈuːtʃɚ",1),("future","few","fjˈuː",0),("future","futter","fˈʌtɚ",0),
("nature","nature","nˈeɪtʃɚ",1),("nature","natter","nˈætɚ",0),("nature","nation","nˈeɪʃən",0),
("structure","structure","stɹˈʌktʃɚ",1),("structure","struct","stɹˈʌkt",0),("structure","stricture","stɹˈɪktʃɚ",0),
("fracture","fracture","fɹˈæktʃɚ",1),("fracture","fraction","fɹˈækʃən",0),("fracture","facture","fˈæktʃɚ",0),
("departure","departure","dɪpˈɑːɹtʃɚ",1),("departure","depart","dɪpˈɑːɹt",0),
("furniture","furniture","fˈɜːnɪtʃɚ",1),("furniture","furnish","fˈɜːnɪʃ",0),
("readable","readable","ɹˈiːdəbəl",1),("readable","read-able","ɹˌiːdˈeɪbəl",1),("readable","read","ɹˈiːd",0),("readable","reader","ɹˈiːdɚ",0),
("fixable","fixable","fˈɪksəbəl",1),("fixable","fix","fˈɪks",0),("fixable","foxable","fˈɑːksəbəl",0),
("predictable","predictable","pɹɪdˈɪktəbəl",1),("predictable","predict","pɹɪdˈɪkt",0),
("affordable","affordable","ɐfˈɔːɹdəbəl",1),("affordable","afford","ɐfˈɔːɹd",0),
("reasonable","reasonable","ɹˈiːzənəbəl",1),("reasonable","reason","ɹˈiːzən",0),
("visible","visible","vˈɪzəbəl",1),("visible","visit","vˈɪzɪt",0),("visible","vye-sible","vˈaɪzəbəl",0),
("flexible","flexible","flˈɛksəbəl",1),("flexible","flex","flˈɛks",0),
("report","report","ɹɪpˈɔːɹt",1),("report","reject","ɹɪdʒˈɛkt",0),("report","port","pˈɔːɹt",0),
("construct","construct","kənstɹˈʌkt",1),("construct","contract","kəntɹˈækt",0),("construct","instruct","ɪnstɹˈʌkt",0),
("inject","inject","ɪndʒˈɛkt",1),("inject","inspect","ɪnspˈɛkt",0),("inject","reject","ɹɪdʒˈɛkt",0),
("erupt","erupt","ɪɹˈʌpt",1),("erupt","eject","ɪdʒˈɛkt",0),("erupt","interrupt","ɪntɚɹˈʌpt",0),
("respect","respect","ɹɪspˈɛkt",1),("respect","inspect","ɪnspˈɛkt",0),("respect","report","ɹɪpˈɔːɹt",0),
("contradict","contradict","kɑːntɹədˈɪkt",1),("contradict","contrast","kˈɑːntɹæst",0),("contradict","predict","pɹɪdˈɪkt",0),
("subtract","subtract","səbtɹˈækt",1),("subtract","subject","sˈʌbdʒɛkt",0),("subtract","distract","dɪstɹˈækt",0),
("perform","perform","pɚfˈɔːɹm",1),("perform","permit","pɚmˈɪt",0),("perform","inform","ɪnfˈɔːɹm",0),
]
RUNES = set()  # made-up words are tap only on this level
def pat(w): return "ture" if w.endswith("ture") else "able" if w[-4:] in ("able", "ible") else "tion_sion" if w[-4:] in ("tion", "sion") else "roots"
if "--list" in sys.argv:
    for t in P: print(*t)
    print(len(P), "readings,", len({t[0] for t in P}), "words,", len(P) * len(SPK), "clips, about", round(len(P) * len(SPK) * 1.3 / 60, 1), "minutes"); sys.exit()
K = int(os.environ.get("K", 0)); SPK = SPK if "K" not in os.environ else SPK[K:K + 1]  # one voice a process
from piper import PiperVoice, SynthesisConfig
v = PiperVoice.load("voices/en-us-libritts-high/en-us-libritts-high.onnx")
os.makedirs("clips", exist_ok=True); man = []; secs = 0
for spk in SPK:
    for tgt, said, ph, ok in P:
        out = f"clips/{tgt}__{said}__{spk}.wav"
        with wave.open(f"clips/raw{K}.wav", "wb") as wf:
            v.synthesize_wav(f"[[ {ph} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"clips/raw{K}.wav","-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out], check=True)
        with wave.open(out) as w: secs += w.getnframes() / 16000
        man.append(dict(ref=tgt, target=tgt, said=said, ok=ok, voice=f"libri{spk}", file=out, phon=ph, level="w7-l4", world=7, pattern=pat(tgt), kind="rune" if tgt in RUNES else "word"))
json.dump(man, open(f"manifest{K}.json", "w"), ensure_ascii=False, indent=0)
print(len(man), "clips", round(secs / 60, 1), "minutes of audio")
if secs > 600: print("STOP: over 10 minutes. Ask Mr. Scott before running run.py.")
