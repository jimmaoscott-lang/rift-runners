"""Null Field robot voice test (S-465): makes the clips and manifest.json (Dec 26, 2026). See README.md.
Free offline voices from the Ubuntu package list: flite (rms, slt, awb) and libttspico-utils (pico). Every mistake is built by rule.
python3 gen.py --list prints the plan. Otherwise clips go to ./clips (scratch, never in the repo). send.py posts them."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = os.environ.get('REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')))
sys.path[:0] = [f'{R}/tools/studio-tests', f'{R}/tools', f'{R}/tools/robot-voice-test/w8l1']
import w8l2_list as W
from w7l2_list import sounds
from importlib import util
spec = util.spec_from_file_location('g1', f'{R}/tools/robot-voice-test/w8l1/gen.py'); G = util.module_from_spec(spec); spec.loader.exec_module(G)
IP, V, C, ARP, SAM, VOW = G.IP, dict(G.V), G.C, G.ARP, dict(G.SAM), G.VOW
V['ɔ'] = 'eɪ'; C = {**C, 'g': 'k', 'θ': 'f'}
FIRST = {'tele': 'tɛlə', 'auto': 'ɔtoʊ', 'photo': 'foʊtoʊ', 'micro': 'maɪkɹoʊ', 'bio': 'baɪoʊ', 'geo': 'dʒioʊ'}
OTHER = {'tele': ('micro', 'photo'), 'auto': ('photo', 'bio'), 'photo': ('auto', 'tele'), 'micro': ('tele', 'bio'), 'bio': ('geo', 'micro'), 'geo': ('bio', 'photo')}
# A second right way to say the word.
ALSO = {'kilometer': ('KIL-uh-mee-ter', 'kɪləmitɚ'), 'autopilot': ('aw-tuh', 'ɔtəpaɪlət'), 'photocopy': ('foe-tuh', 'foʊtəkɑpi'), 'microscope': ('my-crow', 'maɪkɹoʊskoʊp'),
        'ecology': ('ee-', 'ikɑlədʒi'), 'photoelectric': ('foe-toe-uh', 'foʊtoʊəlɛktɹɪk'), 'biodiversity': ('by-oh-dih', 'baɪoʊdɪvɝsɪti'), 'geometric': ('jee-oh', 'dʒioʊmɛtɹɪk'),
        'thermometer': ('full', 'θɝmɑmɪtɚ'), 'speedometer': ('speed-', 'spidɑmətɚ'), 'polygraph': ('pah-lee', 'pɑligɹæf'), 'automate': ('aw-toe', 'ɔtoʊmeɪt'),
        'microbiology': ('my-crow', 'maɪkɹəbaɪɑlədʒi'), 'centimeter': ('sen-ti', 'sɛntɪmitɚ'), 'millimeter': ('mil-i', 'mɪlɪmitɚ'), 'telepathic': ('tel-i', 'tɛlɪpæθɪk'),
        'geometry': ('jee-ah-mi', 'dʒiɑmɪtɹi'), 'perimeter': ('per-', 'pɝɪmɪtɚ'), 'auto': ('ah-toe', 'ɑtoʊ'), 'automatic': ('ah-', 'ɑtəmætɪk')}
REAL, RUNES = W.rows()
def ipa(w): return sounds(W.WORDS[w][4] if w in W.WORDS else W.NEW_IPA.get(w) or IP[w])
def tile_ipa(k):
    if k == 'a': return ['æ']
    if k.startswith('base:'): return ipa(k[5:])
    return sounds(W.SYL_NEW[k][0] if k in W.SYL_NEW else IP[k])
def plan():
    out = []
    for e in REAL:
        w, al = e['w'], ipa(e['w']); seen = {tuple(al)}
        def add(said, ph, ok, rule):
            if tuple(ph) in seen: return
            seen.add(tuple(ph)); out.append((w, said, list(ph), ok, rule))
        out.append((w, w, al, 1, 'right'))
        if w in ALSO: add(w + ' ' + ALSO[w][0], sounds(ALSO[w][1]), 1, 'other right way')
        clear = [x for k in W.part_keys(e) for x in tile_ipa(k)]
        add('clear parts', clear, 2, 'clear parts')
        p = e['part'] if e['target'] == 0 and w.startswith(e['part']) else None
        if e.get('base'): add('base ' + e['base'], ipa(e['base']), 3, 'first part left off')
        if p in OTHER and len(e['tiles']) > 1:
            rest = [x for k in W.part_keys(e)[1:] for x in tile_ipa(k)]
            n = sounds(W.WORDS[w][4]); tail = n[len(sounds(FIRST[p])):] if w not in W.SHIFT else rest
            for o in OTHER[p]:
                if o + w[len(p):] not in W.WORDS and o + w[len(p):] not in IP: add(o + '-' + w[len(p):], sounds(FIRST[o]) + tail, 0, 'other part')
        if e['pattern'] == 'graph_meter' and e['target'] > 0:
            add('no last part', clear[:len(clear) - len(ipa('graph' if 'graph' in w else 'meter')) - (2 if w.endswith('ic') else 0)], 0, 'last part dropped')
        elif len(e['tiles']) > 1: add('first part alone', tile_ipa(W.part_keys(e)[0]), 0, 'last part dropped')
        for i, o in enumerate(e['options']): add(o, ipa(o), 3 if o == e.get('base') else 0, 'near' if i == 0 else 'far')
        st = sounds(W.WORDS[w][4].split('ˈ')[0]) if 'ˈ' in W.WORDS[w][4] else []
        k = next(i for i in range(len(st), len(al)) if al[i] in V); b = list(al); b[k] = 'i' if w in W.SHIFT + ['technology', 'ecology'] and b[k] == 'ɑ' else V[b[k]]; add('vowel ' + ''.join(b), b, 0, 'loud vowel')
        # a consonant in the middle of the word swapped, and the last vowel beat dropped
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
        for v in ('rms', 'slt', 'awb', 'pico'):
            jobs.append((i, v, dict(target=w, said=said, ok=ok, rule=rule, voice=v, phon=' '.join(ph), pattern=e['pattern'], kind='word', file=f'clips/{i}_{v}.wav')))
        if rule in ('right', 'near', 'far') and all(c.isalpha() for c in said):   # plain text sounds the most human
            for v in ('slt-t', 'pico-t'): jobs.append((i, v, dict(target=w, said=said, ok=ok, rule=rule, voice=v, phon=' '.join(ph), pattern=e['pattern'], kind='word', file=f'clips/{i}_{v}.wav')))
    def one(j):
        i, v, r = j; raw = f'clips/raw_{i}_{v}.wav'; ph = r['phon'].split(' ')
        if v == 'pico': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, '<phoneme ph="%s"/>' % ''.join(SAM.get(x, x) for x in ph)], check=True)
        elif v == 'pico-t': subprocess.run(['pico2wave', '-l', 'en-US', '-w', raw, r['said']], check=True)
        elif v == 'slt-t': subprocess.run(['flite', '-voice', 'slt', '-t', r['said'], '-o', raw], check=True, stdout=subprocess.DEVNULL)
        else: subprocess.run(['flite', '-voice', v, '-p', ' '.join(['pau'] + [ARP.get(x, x) for x in ph] + ['pau']), '-o', raw], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'adelay=250,apad=pad_dur=0.35', '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', r['file']], check=True); os.remove(raw)
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, jobs))
    json.dump([j[2] for j in jobs], open('manifest.json', 'w'), ensure_ascii=False, indent=0); print(len(jobs), 'clips')
