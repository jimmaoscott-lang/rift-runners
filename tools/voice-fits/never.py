"""Which game words would one close sound (a voice fit, src/lib/voiceFits.ts) turn into a rude or hurtful word?
Writes the NEVER list for voiceFits.ts: word, then the swaps never allowed on it. The rude words are kept as fingerprints, never spelled out.
Run it again when words are added:  python3 -I tools/voice-fits/never.py STUDIO_WORDS.json VOICEFITS.ts [--write]
STUDIO_WORDS.json comes from tools/studio-tests/dump_words.ts. Needs the cmudict package."""
import hashlib, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..'))
from check_decodable import blocked
import cmudict
MORE = {
    "0391a1e58f", "08bc5beda7", "0f2ca3909b", "22bf5d4a65", "35ed540678", "3852a12677",
    "38d0f91a99", "3a24983b16", "46e6f40549", "4b8cfc115a", "54c44266d6", "55d3893c8c",
    "6e35b4466a", "71bcdde688", "7c8a961e37", "819d7c152e", "84346135c7", "85d7d01276",
    "867268472c", "926dee3922", "9a2ebb7f5c", "9a76a857ad", "9dbb71a0ac", "9ee1a1f1f1",
    "a7a9e7e595", "c177922cb7", "d64a57b064", "eccbad6466", "ef43e05603",
    "f0b5bcedce", "f1ca6ecc68", "f8a17e958f", "f9c8390832"}
rude = lambda w: blocked(w) or hashlib.sha1(w.encode()).hexdigest()[:10] in MORE
IPA = dict(CH='tʃ', SH='ʃ', S='s', Z='z', TH='θ', DH='ð', T='t', D='d', F='f', V='v', B='b', P='p', K='k', G='g', JH='dʒ', Y='j', R='ɹ', L='l', W='w', NG='ŋ', N='n', M='m', HH='h', ZH='ʒ',
           IH='ɪ', IY='i', UH='ʊ', UW='u', EH='ɛ', AE='æ', AA='ɑ', AO='ɔ', AH='ʌ', ER='ɝ', EY='eɪ', AY='aɪ', OW='oʊ', AW='aʊ', OY='ɔɪ')
D = cmudict.dict(); ipa = lambda p: tuple(IPA[re.sub(r'\d', '', x)] for x in p)
bad = {}
for w, ps in D.items():
    if rude(w):
        for p in ps: bad[ipa(p)] = w
ENDS = [(), ('s',), ('z',), ('ɪ', 'ŋ'), ('ʌ', 'z'), ('ɪ', 'z'), ('d',), ('t',), ('ɝ',), ('i',)]
def is_bad(q): return any(q[:len(q) - len(e)] in bad for e in ENDS if (not e or q[-len(e):] == e) and len(q) > len(e))
src = open(sys.argv[2], encoding='utf-8').read()
close = {a: re.findall(r"'([^']+)'", b) for a, b in re.findall(r"^  (\S+): \[([^\]]*)\],$", src[src.index('const CLOSE'):src.index('const NEVER')], re.M)}
words = sorted({e['w'] for l in json.load(open(sys.argv[1], encoding='utf-8'))['levels'].values() for e in l['realWords']})
out, missing = {}, []
for w in words:
    if w not in D: missing.append(w); continue
    for p in D[w]:
        p = ipa(p)
        for s in set(p):
            for t in close.get(s, []):
                spots = [i for i, x in enumerate(p) if x == s]
                for one in [spots] + [[i] for i in spots]:
                    if is_bad(tuple(t if i in one else x for i, x in enumerate(p))): out.setdefault(w, set()).add(f'{s}>{t}')
text = '\n'.join(f"  {w}: [{', '.join(repr(x) for x in sorted(k))}]," for w, k in sorted(out.items()))
print(f'{len(words)} words, {sum(map(len, close.values()))} close swaps, {len(bad)} rude sounds known, {len(out)} words with a swap never allowed; not in the dictionary: {missing}')
print(text)
if '--write' in sys.argv:
    a = src.index('const NEVER'); b = src.index('{', a) + 1; c = src.index('\n};', b)
    open(sys.argv[2], 'w', encoding='utf-8').write(src[:b] + '\n' + text + src[c:])
