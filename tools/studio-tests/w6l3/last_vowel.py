# Last vowel meter (Dec 20, Test 146). Cut clips first, for example:
#   ffmpeg -ss START -t LEN -i sprite.mp3 -ac 1 -ar 22050 clips/KEY.wav
# Then: python3 last_vowel.py KEY ... (pip install praat-parselmouth). Reads clips/KEY.wav.
# A final "eye" starts with F1 well above 600 Hz and falls; a flat "ee" stays near 300 to 450 Hz.
# Rough: the voiced-run finder can miss on long clips with breath at the end; trust it only when it agrees with the ear.
import parselmouth, sys, numpy as np
for k in sys.argv[1:]:
    s=parselmouth.Sound(f'clips/{k}.wav')
    p=s.to_pitch_ac(time_step=0.005,pitch_floor=120,voicing_threshold=0.35)
    fm=s.to_formant_burg(time_step=0.005,max_number_of_formants=5,maximum_formant=5500)
    it=s.to_intensity(time_step=0.005)
    ts=p.xs(); f0=p.selected_array['frequency']
    v=[t for t,f in zip(ts,f0) if f>0 and it.get_value(t)>it.values.max()-25]
    v=np.array(v)
    # final voiced run allowing 30ms gaps
    run=[v[-1]]
    for t in v[::-1][1:]:
        if run[-1]-t<0.03: run.append(t)
        else: break
    run=run[::-1]
    F1=np.array([fm.get_value_at_time(1,t) for t in run]); F2=np.array([fm.get_value_at_time(2,t) for t in run])
    n=len(run); q=lambda a,x,y: np.nanmedian(a[int(n*x):max(int(n*y),int(n*x)+1)])
    print(f'{k:9s} final voiced {run[-1]-run[0]:.2f}s  first third F1 {q(F1,0,.33):4.0f} F2 {q(F2,0,.33):4.0f} | last third F1 {q(F1,.67,1):4.0f} F2 {q(F2,.67,1):4.0f} | F1 max {np.nanpercentile(F1,90):4.0f}')
