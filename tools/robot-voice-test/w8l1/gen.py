"""Rift Edge robot voice test (S-447): makes the clips and manifest.json (Dec 25, 2026). See README.md.
Free offline voices from the Ubuntu package list: flite (rms, slt, awb) and libttspico-utils (pico). Every mistake is built by rule.
python3 gen.py --list prints the plan. Otherwise clips go to ./clips (scratch, never in the repo)."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = os.environ.get('REPO', os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
sys.path[:0] = [f'{R}/tools/studio-tests', f'{R}/tools']
import w8l1_list as W
from w7l2_list import sounds
IP = json.load(open(f'{R}/docs/word-ipa.json', encoding='utf8'))
PRE = {'con': ['k', 'ə', 'n'], 'com': ['k', 'ə', 'm'], 'in': ['ɪ', 'n'], 'im': ['ɪ', 'm'], 'ex': ['ɛ', 'k', 's'], 'sub': ['s', 'ʌ', 'b'],
       'inter': ['ɪ', 'n', 't', 'ɚ'], 'trans': ['t', 'ɹ', 'æ', 'n', 's']}
OTHER = {'con': ('in', 'ex'), 'com': ('im', 'ex'), 'in': ('con', 'ex'), 'im': ('com', 'sub'), 'ex': ('in', 'con'), 'sub': ('con', 'ex'),
         'inter': ('trans', 'in'), 'trans': ('inter', 'con')}
FULL = {'con': ['k', 'ɑ', 'n'], 'com': ['k', 'ɑ', 'm'], 'ex': ['ɪ', 'k', 's'], 'sub': ['s', 'ə', 'b'], 'inter': ['ɪ', 'n', 'ɚ'], 'trans': ['t', 'ɹ', 'æ', 'n', 'z']}
V = {'i': 'ɛ', 'u': 'ʌ', 'eɪ': 'æ', 'aɪ': 'ɪ', 'oʊ': 'ɑ', 'ɛ': 'i', 'æ': 'eɪ', 'ɪ': 'aɪ', 'ɑ': 'oʊ', 'ʌ': 'u', 'ɔɹ': 'ɑɹ', 'ɛɹ': 'ɑɹ', 'ɝ': 'ɔɹ'}
C = {'t': 'p', 'p': 't', 'd': 'b', 'b': 'd', 'k': 't', 'f': 'v', 'v': 'f', 's': 'ʃ', 'm': 'n', 'n': 'm', 'ɹ': 'l', 'l': 'ɹ', 'h': 'f', 'dʒ': 'tʃ', 'w': 'j', 'z': 'v'}
ARP = {'ə': 'ax', 'ɚ': 'er', 'ɝ': 'er', 'ɑ': 'aa', 'æ': 'ae', 'ʌ': 'ah', 'ɔ': 'ao', 'aʊ': 'aw', 'aɪ': 'ay', 'ɛ': 'eh', 'eɪ': 'ey', 'ɪ': 'ih', 'i': 'iy', 'oʊ': 'ow',
       'ɔɪ': 'oy', 'ʊ': 'uh', 'u': 'uw', 'tʃ': 'ch', 'ð': 'dh', 'g': 'g', 'h': 'hh', 'dʒ': 'jh', 'ŋ': 'ng', 'ɹ': 'r', 'ʃ': 'sh', 'θ': 'th', 'j': 'y', 'ʒ': 'zh',
       'ɔɹ': 'ao r', 'ɑɹ': 'aa r', 'ɛɹ': 'eh r', 'ɪɹ': 'ih r'}
SAM = {'ə': '@', 'ɚ': '@`', 'ɝ': '3`', 'ɑ': 'A', 'æ': '{', 'ʌ': 'V', 'ɔ': 'O', 'aʊ': 'aU', 'aɪ': 'aI', 'ɛ': 'E', 'eɪ': 'eI', 'ɪ': 'I', 'oʊ': 'oU', 'ɔɪ': 'OI',
       'ʊ': 'U', 'tʃ': 'tS', 'ð': 'D', 'dʒ': 'dZ', 'ŋ': 'N', 'ɹ': 'r\\', 'ʃ': 'S', 'θ': 'T', 'ʒ': 'Z', 'ɔɹ': 'Or\\', 'ɑɹ': 'Ar\\', 'ɛɹ': 'Er\\', 'ɪɹ': 'Ir\\'}
VOW = set(V) | {'ə', 'ɚ', 'aʊ', 'ɔɪ', 'ʊ', 'ɔ', 'ɑɹ', 'ɪɹ'}
def ipa(w): return sounds(W.WORDS[w][4] if w in W.WORDS else W.NEW_IPA.get(w) or IP[w])
def stressed(w):
    """Place of the loud vowel inside the base."""
    s = W.WORDS[w][4]; n = len(sounds(s.split('ˈ')[0])) if 'ˈ' in s else 0
    al = sounds(s); pre = len(al) - len(split(w)[1])
    at = next(i for i in range(n, len(al)) if al[i] in VOW)
    if at < pre: at = max(i for i in range(pre, len(al)) if al[i] in VOW and al[i] in V)
    return at - pre
def split(w):
    al = ipa(w); p = next(e['prefix'] for e in REAL if e['w'] == w)
    n = {'con': 3, 'com': 3, 'in': 2, 'im': 2, 'ex': 3, 'sub': 3, 'inter': 4, 'trans': 5}[p]
    if w in ('command', 'commit'): return al[:3], al[2:]    # one m for both letters
    if w == 'connect': return al[:3], al[2:]
    if w == 'transaction' : return al[:5], al[5:]
    return al[:n], al[n:]
REAL, RUNES = W.rows()
def plan():
    out = []
    for e in REAL:
        w, p = e['w'], e['prefix']; pre, base = split(w); seen = {tuple(ipa(w))}
        def add(said, ph, ok, rule):
            if tuple(ph) in seen: return
            seen.add(tuple(ph)); out.append((w, said, ph, ok, rule))
        out.append((w, w, ipa(w), 1, 'right'))
        shared = w in ('command', 'commit', 'connect')
        if p in FULL: add(w + ' (other right way)', (FULL[p][:-1] if shared else FULL[p]) + base, 1, 'other right way')
        add('base alone', base, 3, 'base alone')
        for o in OTHER[p]:
            if o + w[len(p):] not in W.WORDS and o + w[len(p):] not in IP: add(o + '-' + w[len(p):], PRE[o] + base, 0, 'other prefix')
        for o in e['options']: add(o, ipa(o), 3 if o == e.get('base') else 0, 'near' if o == e['options'][0] else 'far')
        k = stressed(w); b = list(base); b[k] = V[b[k]]; add('vowel ' + ''.join(b), pre[:2 if shared else 9] + b, 0, 'loud vowel')
        b = list(base)
        if b[0] not in VOW and b[1] not in VOW: b.pop(1 if len(b) > 1 and b[0] != 's' else 1); r = 'blend sound dropped'
        elif b[0] not in VOW: b[0] = C[b[0]]; r = 'first base sound swapped'
        else: b[1] = C.get(b[1], 't'); r = 'base sound swapped'
        add('sound ' + ''.join(b), pre[:2 if shared else 9] + b, 0, r)
        if base[-1] not in VOW and len(base) > 2: add('no last sound', ipa(w)[:-1], 0, 'last sound dropped')
        if len(e['tiles']) == 3: add('no last beat', pre + base[:base.index(next(x for x in base if x in VOW)) + 2], 0, 'last beat dropped')
    return out
if __name__ == '__main__':
    P = plan()
    if '--list' in sys.argv:
        for t in P: print(t[0], '|', t[1], '|', ' '.join(t[2]), '|', t[3], '|', t[4])
        print(len(P), 'readings,', len(P) * 4, 'clips, about $%.2f' % (len(P) * 4 / 1800)); sys.exit()
    os.makedirs('clips', exist_ok=True); jobs = []
    for i, (w, said, ph, ok, rule) in enumerate(P):
        for v in ('rms', 'slt', 'awb', 'pico'):
            jobs.append((i, v, dict(target=w, said=said, ok=ok, rule=rule, voice=v, phon=' '.join(ph), pattern=next(e['pattern'] for e in REAL if e['w'] == w), kind='word', file=f'clips/{i}_{v}.wav')))
    def one(j):
        i, v, r = j; raw = f'clips/raw_{i}_{v}.wav'; ph = r['phon'].split(' ')
        if v == 'pico': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, '<phoneme ph="%s"/>' % ''.join(SAM.get(x, x) for x in ph)], check=True)
        else: subprocess.run(['flite', '-voice', v, '-p', ' '.join(['pau'] + [ARP.get(x, x) for x in ph] + ['pau']), '-o', raw], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True); os.remove(raw)
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, jobs))
    json.dump([j[2] for j in jobs], open('manifest.json', 'w'), ensure_ascii=False, indent=0); print(len(jobs), 'clips')
