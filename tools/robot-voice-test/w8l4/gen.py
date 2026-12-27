"""Blackout Hollow robot voice test (S-500): makes the clips and manifest.json (Dec 27, 2026). The 24 new words only; the 40 that come back
were tested on their own levels. Free offline voices: flite (rms, slt, awb) and libttspico-utils (pico).
python3 gen.py --list prints the plan. Otherwise clips go to ./clips (scratch, never in the repo). send.py posts them."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from importlib import util
R = os.environ.get('REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')))
sys.path[:0] = [f'{R}/tools/studio-tests', f'{R}/tools']
import w8l4_list as W
from w7l2_list import sounds
def load(p, n):
    s = util.spec_from_file_location(n, f'{R}/tools/robot-voice-test/{p}/gen.py'); m = util.module_from_spec(s); s.loader.exec_module(m); return m
G1, G2 = load('w8l1', 'g1'), load('w8l2', 'g2')
IP, V, C, ARP, SAM, VOW = G2.IP, G2.V, G2.C, G2.ARP, G2.SAM, G2.VOW
_, REAL, RUNES = W.rows()
SAY = {k: v[0] for k, v in W.SYL_NEW.items()}
# A second right way to say the word.
ALSO = {'construct': 'kɑnstɹʌkt', 'consider': 'kɑnsɪdɚ', 'communicate': 'kɑmjunɪkeɪt', 'imprint': 'ɪmpɹɪnt', 'immigrate': 'ɪmɪgɹeɪt', 'explore': 'ɛksplɔɹ', 'expect': 'ɛkspɛkt', 'inhabit': 'ɪnhæbɪt',
        'intersection': 'ɪnɚsɛkʃən', 'translucent': 'tɹænzlusənt', 'telepathy': 'tɛlɛpəθi', 'autofocus': 'ɑtoʊfoʊkəs', 'photocopies': 'foʊtəkɑpiz', 'microplastic': 'maɪkɹəplæstɪk', 'biofuel': 'baɪoʊfjul',
        'biodegradable': 'baɪoʊdigɹeɪdəbəl', 'geoscience': 'dʒioʊsaɪɛns', 'topographic': 'tɑpoʊgɹæfɪk', 'altimeter': 'æltɪmitɚ', 'graphed': 'gɹæft'}
def ipa(w):
    try: return sounds(W.ipa_of(w))
    except KeyError: return sounds(SAY[w])
def tile_ipa(k): return [k] if len(k) == 1 else ipa(k[5:]) if k.startswith('base:') else sounds(SAY.get(k) or IP[k])
def plan():
    out = []
    for e in REAL:
        w, al = e['w'], ipa(e['w']); seen = {tuple(al)}; p = e['part']
        def add(said, ph, ok, rule):
            if len(ph) < 2 or tuple(ph) in seen: return
            seen.add(tuple(ph)); out.append((w, said, list(ph), ok, rule))
        out.append((w, w, al, 1, 'right'))
        if w in ALSO: add(w + ' again', sounds(ALSO[w]), 1, 'other right way')
        if not e['latin']: add('clear parts', [x for k in W.part_keys(e) for x in tile_ipa(k)], 2, 'clear parts')
        if e.get('base'): add('base ' + e['base'], ipa(e['base']), 3, 'first part left off')
        if e['latin']:
            n = len(G1.PRE[p]) - (1 if w in W.SHARED else 0)
            for o in G1.OTHER[p]:
                if o + w[len(p):] not in IP and o + w[len(p):] not in W.WORDS: add(o + '-' + w[len(p):], G1.PRE[o] + al[n:], 0, 'other part')
        elif p in G2.OTHER and e['target'] == 0 and len(tile_ipa(W.part_keys(e)[0])) == len(sounds(G2.FIRST[p])):
            rest = [x for k in W.part_keys(e)[1:] for x in tile_ipa(k)]
            for o in G2.OTHER[p]:
                if o + w[len(p):] not in IP and o + w[len(p):] not in W.WORDS: add(o + '-' + w[len(p):], sounds(G2.FIRST[o]) + rest, 0, 'other part')
        for i, o in enumerate(e['options']): add(o, ipa(o), 3 if o == e.get('base') else 0, 'near' if i == 0 else 'far')
        ipas = W.WORDS[w][4]; st = len(sounds(ipas.split('ˈ')[0])); k = next((i for i in range(st, len(al)) if al[i] in V), None)
        if k is not None: b = list(al); b[k] = 'i' if w in W.SHIFT and b[k] == 'ɑ' else V[b[k]]; add('vowel ' + ''.join(b), b, 0, 'loud vowel')
        mid = [i for i in range(2, len(al) - 1) if al[i] in C]
        if mid: b = list(al); j = mid[len(mid) // 2]; b[j] = C[b[j]]; add('sound ' + ''.join(b), b, 0, 'middle sound swapped')
        vs = [i for i, x in enumerate(al) if x in VOW]
        if len(vs) > 2: add('no last beat ' + ''.join(al[:vs[-1] - 1]), al[:vs[-1] - 1], 0, 'last beat dropped')
        if al[-1] not in VOW and len(al) > 3: add('no last sound', al[:-1], 0, 'last sound dropped')
    return out
if __name__ == '__main__':
    P = plan()
    if '--list' in sys.argv:
        for t in P: print(t[0], '|', t[1], '|', ' '.join(t[2]), '|', t[3], '|', t[4])
        print(len(P), 'readings,', len(P) * 4, 'clips, about $%.2f' % (len(P) * 4 / 1800)); sys.exit()
    os.makedirs('clips', exist_ok=True); jobs = []
    for i, (w, said, ph, ok, rule) in enumerate(P):
        e = next(e for e in REAL if e['w'] == w)
        vs = ['rms', 'slt', 'awb', 'pico'] + (['slt-t', 'pico-t'] if rule in ('right', 'near', 'far') and said.isalpha() else [])  # plain text sounds the most human
        for v in vs: jobs.append((i, v, dict(target=w, said=said, ok=ok, rule=rule, voice=v, phon=' '.join(ph), pattern=e['pattern'], kind='word', file=f'clips/{i}_{v}.wav')))
    def one(j):
        i, v, r = j; raw = f'clips/raw_{i}_{v}.wav'; ph = r['phon'].split(' ')
        if v == 'pico': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, '<phoneme ph="%s"/>' % ''.join(SAM.get(x, x) for x in ph)], check=True)
        elif v == 'pico-t': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, r['said']], check=True)
        elif v == 'slt-t': subprocess.run(['flite', '-voice', 'slt', '-t', r['said'], '-o', raw], check=True, stdout=subprocess.DEVNULL)
        else: subprocess.run(['flite', '-voice', v, '-p', ' '.join(['pau'] + [ARP.get(x, x) for x in ph] + ['pau']), '-o', raw], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True); os.remove(raw)
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, jobs))
    json.dump([j[2] for j in jobs], open('manifest.json', 'w'), ensure_ascii=False, indent=0); print(len(jobs), 'clips')
