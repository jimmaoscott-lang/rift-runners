"""Gilded Crypt robot voice test (S-404): makes the clips and manifest.json. NOT RUN YET (written Dec 23, 2026). See README.md.
python3 gen.py --list prints the plan and the time it would use, with no voice needed."""
import json, os, subprocess, sys, wave, warnings
warnings.simplefilter("ignore")
SPK = (12, 87, 203, 415, 640)
# (target, what is said, espeak sounds, 1 = read right / 0 = planned wrong / 2 = look only, either answer is fine)
P = [
("unlock","unlock","ʌnlˈɑːk",1),("unlock","lock","lˈɑːk",0),("unlock","relock","ɹiːlˈɑːk",0),("unlock","onlock","ɑːnlˈɑːk",2),("unlock","unlike","ʌnlˈaɪk",0),
("unsafe","unsafe","ʌnsˈeɪf",1),("unsafe","safe","sˈeɪf",0),("unsafe","unseen","ʌnsˈiːn",0),
("unfinished","unfinished","ʌnfˈɪnɪʃt",1),("unfinished","unfinish","ʌnfˈɪnɪʃ",2),("unfinished","finished","fˈɪnɪʃt",0),
("restart","restart","ɹiːstˈɑːɹt",1),("restart","ristart","ɹɪstˈɑːɹt",1),("restart","start","stˈɑːɹt",0),("restart","raystart","ɹeɪstˈɑːɹt",0),("restart","ryestart","ɹaɪstˈɑːɹt",0),
("replay","replay","ɹiːplˈeɪ",1),("replay","play","plˈeɪ",0),("replay","display","dɪsplˈeɪ",0),
("return","return","ɹɪtˈɜːn",1),("return","turn","tˈɜːn",0),
("prepaid","prepaid","pɹiːpˈeɪd",1),("prepaid","repaid","ɹiːpˈeɪd",0),("prepaid","paid","pˈeɪd",0),
("prevent","prevent","pɹɪvˈɛnt",1),("prevent","vent","vˈɛnt",0),("prevent","revent","ɹɪvˈɛnt",0),
("dislike","dislike","dɪslˈaɪk",1),("dislike","mislike","mɪslˈaɪk",0),("dislike","like","lˈaɪk",0),("dislike","thislike","ðɪslˈaɪk",0),
("disagree","disagree","dɪsɐɡɹˈiː",1),("disagree","agree","ɐɡɹˈiː",0),
("mistake","mistake","mɪstˈeɪk",1),("mistake","take","tˈeɪk",0),("mistake","mistook","mɪstˈʊk",0),
("misspell","misspell","mɪsspˈɛl",1),("misspell","mispell","mɪspˈɛl",1),("misspell","spell","spˈɛl",0),
("unzump","unzump","ʌnzˈʌmp",1),("unzump","zump","zˈʌmp",0),
("rechib","rechib","ɹiːtʃˈɪb",1),("rechib","chib","tʃˈɪb",0),
("prevump","prevump","pɹiːvˈʌmp",1),("prevump","revump","ɹiːvˈʌmp",0),
("misplish","misplish","mɪsplˈɪʃ",1),("misplish","displish","dɪsplˈɪʃ",0),("misplish","plish","plˈɪʃ",0),
]
RUNES = {"unzump", "rechib", "prevump", "misplish"}
def pat(w): return next(p for p, k in (("un", "un"), ("pre", "pre"), ("re", "re"), ("dis_mis", "dis"), ("dis_mis", "mis")) if w.startswith(k))
if "--list" in sys.argv:
    for t in P: print(*t)
    print(len(P), "readings,", len({t[0] for t in P}), "words,", len(P) * len(SPK), "clips, about", round(len(P) * len(SPK) * 1.3 / 60, 1), "minutes"); sys.exit()
from piper import PiperVoice, SynthesisConfig
v = PiperVoice.load("voices/en-us-libritts-high/en-us-libritts-high.onnx")
os.makedirs("clips", exist_ok=True); man = []; secs = 0
for spk in SPK:
    for tgt, said, ph, ok in P:
        out = f"clips/{tgt}__{said}__{spk}.wav"
        with wave.open("clips/raw.wav", "wb") as wf:
            v.synthesize_wav(f"[[ {ph} ]]", wf, syn_config=SynthesisConfig(speaker_id=spk, length_scale=1.15))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","clips/raw.wav","-af","adelay=250,apad=pad_dur=0.35","-ar","16000","-ac","1","-c:a","pcm_s16le",out], check=True)
        with wave.open(out) as w: secs += w.getnframes() / 16000
        man.append(dict(ref=tgt, target=tgt, said=said, ok=ok, voice=f"libri{spk}", file=out, phon=ph, level="w7-l3", world=7, pattern=pat(tgt), kind="rune" if tgt in RUNES else "word"))
json.dump(man, open("manifest.json", "w"), ensure_ascii=False, indent=0)
print(len(man), "clips", round(secs / 60, 1), "minutes of audio")
if secs > 600: print("STOP: over 10 minutes. Ask Mr. Scott before running run.py.")
