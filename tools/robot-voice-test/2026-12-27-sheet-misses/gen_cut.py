import json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
man = json.load(open('../manifest.json')); jobs = []
for r in man:
    if r['voice'] not in (('rms-t', 'pico-t') if not r['rune'] else ('rms', 'awb')): continue
    for cut in (50, 90):
        jobs.append({**r, 'said': f"{r['target']} cut{cut}", 'rule': f'cut{cut}', 'cut': cut, 'src': '../' + r['file'], 'file': f"clips/{r['target']}_{r['voice']}_{cut}.wav"})
os.makedirs('clips', exist_ok=True)
def one(r):
    c = r['cut'] / 1000
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', r['src'], '-af', f'silenceremove=start_periods=1:start_threshold=-40dB,atrim=start={c},adelay=250', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True)
with ThreadPoolExecutor(8) as ex: list(ex.map(one, jobs))
json.dump(jobs, open('manifest.json', 'w')); print(len(jobs))
