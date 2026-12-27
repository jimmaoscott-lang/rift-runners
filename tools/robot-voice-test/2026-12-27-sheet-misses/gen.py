import json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
W = json.load(open('words.json'))
PH = dict(blast='b l ae s t', blend='b l eh n d', blush='b l ah sh', blip='b l ih p', thin='th ih n', math='m ae th', bath='b ae th', thip='th ih p', whum='w ah m', which='w ih ch', vope='v ow p', vote='v ow t', grab='g r ae b', grin='g r ih n', frung='f r ah ng', cling='k l ih ng', price='p r ay s', plince='p l ih n s', frock='f r aa k', clock='k l aa k', kib='k ih b', jut='jh ah t', sun='s ah n', cash='k ae sh', stun='s t ah n', pump='p ah m p', zump='z ah m p', hube='hh y uw b', spell='s p eh l', strap='s t r ae p', plunge='p l ah n jh', cab='k ae b', notch='n aa ch')
BASE = dict(kib=('rune', 'i'), jut=('real', 'u'), sun=('real', 'u'), cab=('real', 'a'))
jobs = []
for w, ph in PH.items():
    e = W[w][0] if W[w] else dict(kind=BASE[w][0], pattern=BASE[w][1])
    vs = ['rms', 'slt', 'awb'] + (['slt-t', 'rms-t', 'pico-t'] if e['kind'] == 'real' else [])
    for v in vs: jobs.append(dict(target=w, ref=e.get('azureRef') or w, said=w, ok=1, rule='right', voice=v, phon=ph, pattern=e['pattern'], rune=e['kind'] == 'rune', vowelSound=e.get('vowelSound'), file=f'clips/{w}_{v}.wav'))
os.makedirs('clips', exist_ok=True)
def one(r):
    v = r['voice']; raw = r['file'] + '.raw.wav'
    if v == 'pico-t': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, r['said']], check=True)
    elif v.endswith('-t'): subprocess.run(['flite', '-voice', v[:-2], '-t', r['said'], '-o', raw], check=True, stdout=subprocess.DEVNULL)
    else: subprocess.run(['flite', '-voice', v, '-p', 'pau ' + r['phon'] + ' pau', '-o', raw], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True); os.remove(raw)
with ThreadPoolExecutor(8) as ex: list(ex.map(one, jobs))
json.dump(jobs, open('manifest.json', 'w')); print(len(jobs), 'clips')
