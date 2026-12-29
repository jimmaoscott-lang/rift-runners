"""Finds bad new voice clips after a Words batch (Dec 25, Test 201: "dispute" was six seconds of the voice refusing to read).
Usage: python3 clip_scan.py STUDIO OLD_STUDIO [--hear]     (OLD_STUDIO = the build before the batch; needs ffmpeg and numpy)
Prints, for words2, words3 and ui: did any older clip change, and the new clips that are far too long, start late, end cut off or are quiet.
--hear also writes down what a small offline listener hears in each clip over 1.6 s (one word) or 3 s (a phrase): pip install pocketsphinx
in a venv. That listener is poor on single words: use it to catch extra talking, never to judge a sound."""
import json, os, subprocess, sys
import numpy as np
S, B = sys.argv[1:3]; SR = 16000
def pcm(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, dtype=np.int16)
for pk in ('words2', 'words3', 'ui'):  # words3 since S-525 (Dec 29); a pack the older build does not have counts as empty
    d = f'/public/assets/audio/{pk}/'
    if not os.path.exists(S + d): continue
    a, b = (pcm(r + d + 'sprite.mp3') if os.path.exists(r + d) else np.zeros(1, np.int16) for r in (B, S))
    M, N = (json.load(open(r + d + 'manifest.json', encoding='utf-8'))['en'] if os.path.exists(r + d) else {} for r in (B, S))
    cut = lambda x, v: x[int(v[0] * SR):int((v[0] + v[1]) * SR)]
    changed = [k for k, v in M.items() if k not in N or len(cut(a, v)) != len(cut(b, N[k])) or np.abs(cut(a, v).astype(int) - cut(b, N[k])).max() > 300]
    new = [k for k in N if k not in M]; print(f'{pk}: {len(new)} new clips; older clips changed: {changed or "none"}'); long = []
    for k in new:
        x = cut(b, N[k]).astype(np.float32) / 32768; n = len(x) // 160; e = 20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-7); on = np.where(e > e.max() - 30)[0]; w = len(k.split()); f = []
        if pk != 'ui' and N[k][1] > (1.6 if w == 1 else 3): f.append('LONG'); long.append(k)
        if on[0] > 12: f.append(f'starts {on[0] * 10} ms in')
        if n - 1 - on[-1] < 5: f.append('end cut')
        if 20 * np.log10(np.abs(x).max() + 1e-9) < -9: f.append('quiet')
        if f: print(f'  {k}  {N[k][1]:.2f} s  {", ".join(f)}')
    if '--hear' in sys.argv:
        from pocketsphinx import Decoder
        dec = Decoder(samprate=SR)
        for k in long:
            dec.start_utt(); dec.process_raw(b'\0' * 6400 + cut(b, N[k]).tobytes() + b'\0' * 6400, full_utt=True); dec.end_utt(); print(f'  heard in "{k}":', dec.hyp() and dec.hyp().hypstr)
