"""Sound spellings (IPA) for every W6-L1 clip: words, tap choices, runes, rune choices and syl: clips.
Run from the repo root:  python3 -I tools/studio-tests/w6l1_clips.py
Writes docs/drafts/w6l1-word-ipa.json (words, runes, syl: clips; S-288) and
docs/drafts/w6l1-choice-ipa.json (tap choices and rune choices; S-289). Two-part words carry a stress mark.

How a tap choice is spelled: the part it shares with the real word is said the way the real word says it,
and the changed part is said in full, read alone. So each choice sounds different from the word in one part.
syl: clips are said alone, in full (no weak vowels)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import w6l1_list as L

# Each real word, split at its tile break, as it is said in the word. The number is the stressed part.
REAL = {
 'outside': ('aʊt', 'saɪd', 0), 'inside': ('ɪn', 'saɪd', 0), 'sunset': ('sʌn', 'sɛt', 0),
 'airport': ('ɛɹ', 'pɔɹt', 0), 'network': ('nɛt', 'wɝk', 0), 'bedroom': ('bɛd', 'ɹuːm', 0),
 'railway': ('ɹeɪl', 'weɪ', 0), 'railroad': ('ɹeɪl', 'ɹoʊd', 0), 'midnight': ('mɪd', 'naɪt', 0),
 'laptop': ('læp', 'tɑp', 0), 'highway': ('haɪ', 'weɪ', 0), 'background': ('bæk', 'ɡɹaʊnd', 0),
 'downtown': ('daʊn', 'taʊn', 0), 'classroom': ('klæs', 'ɹuːm', 0), 'lighthouse': ('laɪt', 'haʊs', 0),
 'footprint': ('fʊt', 'pɹɪnt', 0), 'sunrise': ('sʌn', 'ɹaɪz', 0), 'playground': ('pleɪ', 'ɡɹaʊnd', 0),
 'spaceship': ('speɪs', 'ʃɪp', 0), 'shipwreck': ('ʃɪp', 'ɹɛk', 0), 'sunlight': ('sʌn', 'laɪt', 0),
 'airship': ('ɛɹ', 'ʃɪp', 0), 'lookout': ('lʊk', 'aʊt', 0), 'takeoff': ('teɪk', 'ɑf', 0),
 'sandstorm': ('sænd', 'stɔɹm', 0), 'moonlight': ('muːn', 'laɪt', 0), 'starlight': ('stɑɹ', 'laɪt', 0),
 'windmill': ('wɪnd', 'mɪl', 0), 'sunburn': ('sʌn', 'bɝn', 0),
 'public': ('pʌb', 'lɪk', 0), 'problem': ('pɹɑb', 'ləm', 0), 'market': ('mɑɹ', 'kɪt', 0),
 'common': ('kɑm', 'ən', 0), 'perfect': ('pɝ', 'fɪkt', 0), 'happen': ('hæp', 'ən', 0),
 'attack': ('ə', 'tæk', 1), 'forget': ('fɚ', 'ɡɛt', 1), 'normal': ('nɔɹ', 'məl', 0),
 'contact': ('kɑn', 'tækt', 0), 'insect': ('ɪn', 'sɛkt', 0), 'sister': ('sɪs', 'tɚ', 0),
 'impact': ('ɪm', 'pækt', 0), 'winter': ('wɪn', 'tɚ', 0), 'bottom': ('bɑt', 'əm', 0),
 'target': ('tɑɹ', 'ɡɪt', 0), 'silver': ('sɪl', 'vɚ', 0), 'garden': ('ɡɑɹ', 'dən', 0),
 'border': ('bɔɹ', 'dɚ', 0), 'chapter': ('tʃæp', 'tɚ', 0), 'signal': ('sɪɡ', 'nəl', 0),
 'button': ('bʌt', 'ən', 0), 'pattern': ('pæt', 'ɚn', 0), 'plastic': ('plæs', 'tɪk', 0),
 'shelter': ('ʃɛl', 'tɚ', 0), 'basket': ('bæs', 'kɪt', 0), 'magnet': ('mæɡ', 'nɪt', 0),
 'helmet': ('hɛl', 'mɪt', 0), 'cannon': ('kæn', 'ən', 0), 'contest': ('kɑn', 'tɛst', 0),
 'rescue': ('ɹɛs', 'kju', 0), 'escape': ('ɪ', 'skeɪp', 1), 'collect': ('kə', 'lɛkt', 1),
 'connect': ('kə', 'nɛkt', 1), 'follow': ('fɑl', 'oʊ', 0),
}
# Changed parts of tap choices, said alone in full. Real words keep their own sound (son, chip, lack).
CHOICE_SYL = {
 'am': 'æm', 'ap': 'æp', 'bab': 'bæb', 'ber': 'bɝ', 'bight': 'baɪt', 'bill': 'bɪl', 'bod': 'bɑd', 'bos': 'bɑs',
 'bup': 'bʌp', 'cam': 'kæm', 'cheg': 'tʃɛɡ', 'chel': 'tʃɛl', 'chob': 'tʃɑb', 'closs': 'klɑs', 'cope': 'koʊp',
 'cown': 'kaʊn', 'dact': 'dækt', 'deb': 'dɛb', 'dect': 'dɛkt', 'don': 'dɑn', 'dup': 'dʌp', 'gat': 'ɡæt',
 'gor': 'ɡɔɹ', 'hed': 'hɛd', 'hee': 'hiː', 'hip': 'hɪp', 'hol': 'hɑl', 'jon': 'dʒɑn', 'ken': 'kɛn', 'kog': 'kɑɡ',
 'lack': 'læk', 'lact': 'lækt', 'lat': 'læt', 'lise': 'laɪz', 'lop': 'lɑp', 'mog': 'mɑɡ', 'mor': 'mɔɹ',
 'nact': 'nækt', 'nar': 'nɑɹ', 'nek': 'nɛk', 'ot': 'ɑt', 'oup': 'aʊp', 'pac': 'pæk', 'pape': 'peɪp', 'pect': 'pɛkt',
 'plos': 'plɑs', 'pob': 'pɑb', 'pop': 'pɑp', 'preb': 'pɹɛb', 'pud': 'pʌd', 'rag': 'ɹæɡ', 'ras': 'ɹæs',
 'roil': 'ɹɔɪl', 'sen': 'sɛn', 'ses': 'sɛs', 'shap': 'ʃæp', 'shen': 'ʃɛn', 'shol': 'ʃɑl', 'sid': 'sɪd',
 'spice': 'spaɪs', 'sul': 'sʌl', 'tade': 'teɪd', 'tect': 'tɛkt', 'tike': 'taɪk', 'tur': 'tɝ', 'vack': 'væk',
 'vim': 'vɪm', 'vor': 'vɔɹ', 'vot': 'vɑt', 'wil': 'wɪl', 'seg': 'sɛɡ', 'sank': 'sæŋk', 'luct': 'lʌkt', 'per': 'pɚ', 'leb': 'lɛb',
 'son': 'sɑn',  # sonset: the o says /ɑ/ as a closed syllable, so the choice changes one vowel of sunset
}

# Words whose tile break falls inside a sound (common: com|mon, said kɑm|ən) or before a weak start
# (escape: es|cape, said ɪ|skeɪp) are spelled by hand.
CHOICE_FIX = {
 'cammon': 'ˈkæmən', 'cotmon': 'ˈkɑtmən', 'hoppen': 'ˈhɑpən', 'hapten': 'ˈhæptɛn', 'vottom': 'ˈvɑtəm',
 'bittom': 'ˈbɪtəm', 'bitton': 'ˈbɪtən', 'bupton': 'ˈbʌptɑn', 'connon': 'ˈkɑnən', 'candon': 'ˈkændɑn',
 'pottern': 'ˈpɑtɚn', 'pactern': 'ˈpæktɚn', 'fillow': 'ˈfɪloʊ', 'folrow': 'ˈfɑlɹoʊ',
 'attock': 'əˈtɑk', 'aptack': 'æpˈtæk', 'colluct': 'kəˈlʌkt', 'colpect': 'kəlˈpɛkt',
 'connact': 'kəˈnækt', 'condect': 'kənˈdɛkt', 'escope': 'ɪˈskoʊp', 'espape': 'ɪˈspeɪp', 'lattop': 'ˈlætɑp', 'wanter': 'ˈwɑntɚ',
}

def syl(s, ipa):
    for d in (CHOICE_SYL, L.SYL_IPA, ipa):
        if s in d: return d[s].replace('g', 'ɡ')
    raise KeyError(s)

def join(a, b, stress):
    return ('ˈ' + a + b) if stress == 0 else (a + 'ˈ' + b)

def build():
    ipa = json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8'))
    real, runes = L.rows()
    assert set(REAL) == {e['w'] for e in real}
    out = {}
    for e in real + runes:
        a, b = e['tiles']
        if e['kind'] == 'real':
            pa, pb, st = REAL[e['w']]
        else:
            pa, pb, st = syl(a, ipa), syl(b, ipa), 0
        out[e['w']] = join(pa, pb, st)
        for o in e['options']:
            if o.endswith(b) and o != e['w']:
                ca, cb = syl(o[:-len(b)], ipa), pb
            else:
                assert o.startswith(a), o
                ca, cb = pa, syl(o[len(a):], ipa)
            out[o] = CHOICE_FIX.get(o) or join(ca, cb, st)
    for k in ('fitsheg', 'fatsheg'):  # keep t and sh apart, so the rune does not sound like ch
        out[k] = out[k].replace('tʃ', 't.ʃ')
    for k, v in sorted(L.syllables(real, runes).items()):
        out['syl:' + k] = v
    vals = list(out.values())
    dup = {v for v in vals if vals.count(v) > 1}
    assert not dup, dup
    return out

if __name__ == '__main__':
    out = build()
    real, runes = L.rows()
    heads = {e['w'] for e in real + runes}
    for name, keep in (('w6l1-word-ipa.json', lambda k: k in heads or k.startswith('syl:')),
                       ('w6l1-choice-ipa.json', lambda k: k not in heads and not k.startswith('syl:'))):
        part = {k: v for k, v in out.items() if keep(k)}
        path = os.path.join(ROOT, 'docs', 'drafts', name)
        open(path, 'w', encoding='utf-8').write(
            '{\n' + ',\n'.join('%s: %s' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in part.items()) + '\n}\n')
        print(len(part), 'clips written to', path)
