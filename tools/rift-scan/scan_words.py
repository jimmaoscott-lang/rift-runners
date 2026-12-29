"""The 64 Rift Scan words (Claude, Dec 29, 2026; Mr. Scott's decision: real words the game never uses, no made-up words).
One place for the words, tap choices, mic keys and sounds. docs/RIFT-SCAN.md explains the choices; studio-code/S-535 holds the game code.

Checks (no flags wanted):
  1. every word appears nowhere in the Studio: not in any word list, tap choice, order, card, passage, clip key, or any other text in src/
  2. every word is a real word in the pronouncing dictionary with one accepted reading, uses only patterns its group's world has taught,
     and is not on (and does not sound like) the classroom-safe list; the same safe check on every tap choice
  3. no tap choice sounds like its word, no two choices of a word sound alike, and no scan word is a tap choice of another scan word
  4. no scan word is in the scan's own stories and questions, or in the cutscene scripts
Run: python3 -I tools/rift-scan/scan_words.py STUDIO_FOLDER [--ts] [--clips]
  --ts prints the GROUP_WORDS rows for riftScan.ts. --clips prints the clips that are still missing, with their sounds.
Use a Studio folder from before S-535 (e979713), or the words will be found in the scan itself (riftScan.ts is skipped).
"""
import glob, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'tools', 'word_plan')]

# group id: (level that has taught every pattern in it, [(word, IPA, mic pattern key, vowelSound or None, near choice, far choice)])
GROUPS = [
 ('short-a-i', 'w1', [('nab', 'næb', 'a', None, 'nib', 'nub'), ('nix', 'nɪks', 'i', None, 'nax', 'nox'),
                      ('lax', 'læks', 'a', None, 'locks', 'looks'), ('biz', 'bɪz', 'i', None, 'buzz', 'bows')]),
 ('short-o-u-e', 'w1', [('jog', 'dʒɑg', 'o', None, 'jug', 'jag'), ('med', 'mɛd', 'e', None, 'mad', 'mud'),
                        ('dub', 'dʌb', 'u', None, 'dab', 'dob'), ('hex', 'hɛks', 'e', None, 'hax', 'hox')]),
 ('digraphs', 'w2', [('posh', 'pɑʃ', 'sh', None, 'pot', 'pog'), ('chock', 'tʃɑk', 'ch', None, 'shock', 'chop'),
                     ('goth', 'gɑθ', 'th', None, 'got', 'gol'), ('wick', 'wɪk', 'ck', None, 'wig', 'wish')]),
 ('blends', 'w2', [('blimp', 'blɪmp', 'bl', None, 'blip', 'limp'), ('jest', 'dʒɛst', 'st', None, 'jet', 'just'),
                   ('pond', 'pɑnd', 'nd', None, 'pod', 'pot'), ('grim', 'gɹɪm', 'gr', None, 'rim', 'grip')]),
 ('ng-nk-tch-floss', 'w3-l4', [('ping', 'pɪŋ', 'ng', None, 'pin', 'pig'), ('yank', 'jæŋk', 'nk', None, 'yak', 'yam'),
                               ('hutch', 'hʌtʃ', 'tch', None, 'hut', 'hatch'), ('buff', 'bʌf', 'floss', None, 'bug', 'buzz')]),
 ('silent-e-a-i', 'w3-l4', [('rake', 'ɹeɪk', 'a_e', None, 'rack', 'rock'), ('spite', 'spaɪt', 'i_e', None, 'spit', 'spot'),
                            ('haze', 'heɪz', 'a_e', None, 'has', 'his'), ('gripe', 'gɹaɪp', 'i_e', None, 'grip', 'grape')]),
 ('silent-e-o-u', 'w3-l4', [('cope', 'koʊp', 'o_e', None, 'cop', 'cape'), ('jute', 'dʒut', 'u_e', 'u_e_oo', 'jut', 'jot'),
                            ('hone', 'hoʊn', 'o_e', None, 'hon', 'hen'), ('muse', 'mjuz', 'u_e', None, 'muzz', 'maze')]),
 ('soft-c-g-3-blends', 'w3-l5', [('spice', 'spaɪs', 'soft_c', None, 'spike', 'spit'), ('shrub', 'ʃɹʌb', 'blend3', None, 'grub', 'shrug'),
                                 ('sludge', 'slʌdʒ', 'soft_g', None, 'slug', 'slush'), ('strobe', 'stɹoʊb', 'blend3', None, 'robe', 'stove')]),
 ('ee-ea-ai-ay', 'w4-l1', [('greed', 'gɹid', 'ee', 'e_e', 'grid', 'grade'), ('bait', 'beɪt', 'ai', 'a_e', 'bat', 'boat'),
                           ('heap', 'hip', 'ea', 'e_e', 'hip', 'hope'), ('bray', 'bɹeɪ', 'ay', 'a_e', 'bree', 'bry')]),
 ('igh-oa-ow-ou', 'w4-l2', [('blight', 'blaɪt', 'igh', 'i_e', 'blit', 'blot'), ('croak', 'kɹoʊk', 'oa', 'o_e', 'crack', 'crook'),
                            ('scowl', 'skaʊl', 'ow', 'ow_cow', 'scole', 'scale'), ('trout', 'tɹaʊt', 'ou', 'ou', 'trot', 'treat')]),
 ('oi-oy-aw-au', 'w4-l3', [('toil', 'tɔɪl', 'oi', 'oi', 'toal', 'tell'), ('fawn', 'fɔn', 'aw', 'aw', 'fan', 'fine'),
                           ('droid', 'dɹɔɪd', 'oi', 'oi', 'drode', 'dread'), ('jaunt', 'dʒɔnt', 'au', 'aw', 'joint', 'jaint')]),
 ('oo-ew-ue', 'w4-l4', [('snoop', 'snup', 'oo', 'u_e_oo', 'snop', 'snap'), ('shrewd', 'ʃɹud', 'ew', 'u_e_oo', 'shrud', 'shred'),
                        ('nook', 'nʊk', 'oo', 'oo_book', 'knock', 'knack'), ('rue', 'ɹu', 'ue', 'u_e_oo', 'row', 'ray')]),
 ('r-vowels', 'w5-l4', [('snarl', 'snɑɹl', 'ar', 'ar', 'snorl', 'snal'), ('sworn', 'swɔɹn', 'or', 'or', 'swan', 'swore'),
                        ('lurch', 'lɝtʃ', 'ur', 'er', 'latch', 'lunch'), ('blare', 'blɛɹ', 'are', 'air', 'blar', 'blur')]),
 ('syllables', 'w6-l4', [('velvet', 'ˈvɛlvət', 'vccv', None, 'valvet', 'velket'), ('raven', 'ˈɹeɪvən', 'open', None, 'ravven', 'ranen'),
                         ('pebble', 'ˈpɛbəl', 'cle', None, 'pubble', 'peddle'), ('carnival', 'ˈkɑɹnəvəl', 'multi3', None, 'cornival', 'carsival')]),
 ('endings-prefixes', 'w7-l4', [('scrubbed', 'skɹʌbd', 'ed', None, 'scrub', 'scrubbing'), ('spotless', 'ˈspɑtləs', 'ful_less', None, 'spotted', 'spot'),
                                ('unload', 'ənˈloʊd', 'un', None, 'load', 'reload'), ('donation', 'doʊˈneɪʃən', 'tion_sion', None, 'donate', 'station')]),
 ('greek-latin-parts', 'w8-l4', [('conform', 'kənˈfɔɹm', 'con_com', None, 'confirm', 'inform'), ('microfiber', 'ˈmaɪkɹoʊfaɪbɚ', 'photo_micro', None, 'fiber', 'microfilm'),
                                 ('transpose', 'tɹænsˈpoʊz', 'inter_trans', None, 'compose', 'transport'), ('geomagnetic', 'dʒioʊmæɡˈnɛtɪk', 'bio_geo', None, 'magnetic', 'geothermal')]),
]
# Sounds of the tap choices that have no clip yet.
CHOICE_IPA = {'nub': 'nʌb', 'nax': 'næks', 'nox': 'nɑks', 'jag': 'dʒæg', 'hax': 'hæks', 'hox': 'hɑks', 'limp': 'lɪmp', 'yak': 'jæk', 'yam': 'jæm',
              'grape': 'gɹeɪp', 'muzz': 'mʌz', 'maze': 'meɪz', 'slush': 'slʌʃ', 'hip': 'hɪp', 'scole': 'skoʊl', 'shred': 'ʃɹɛd', 'snorl': 'snɔɹl',
              'valvet': 'ˈvælvət', 'velket': 'ˈvɛlkət', 'ravven': 'ˈɹævən', 'ranen': 'ˈɹeɪnən', 'cornival': 'ˈkɔɹnəvəl', 'carsival': 'ˈkɑɹsəvəl',
              'peddle': 'ˈpɛdəl', 'scrub': 'skɹʌb', 'scrubbing': 'ˈskɹʌbɪŋ', 'reload': 'ɹiˈloʊd', 'donate': 'ˈdoʊneɪt', 'fiber': 'ˈfaɪbɚ'}
# Story 4 and its questions (docs/RIFT-SCAN.md, "Written Dec 26"). Any word here with no clip is recorded too.
STORY4_IPA = {'began': 'bɪˈɡæn', 'captain': 'ˈkæptən', 'detect': 'dɪˈtɛkt', 'faint': 'feɪnt', 'inspected': 'ɪnˈspɛktəd', 'instructed': 'ɪnˈstɹʌktəd', 'lights': 'laɪts',
              'morning': 'ˈmɔɹnɪŋ', 'picked': 'pɪkt', 'printed': 'ˈpɹɪntəd', 'silence': 'ˈsaɪləns', 'switched': 'swɪtʃt', 'tracked': 'tɹækt', 'trench': 'tɹɛntʃ',
              'visited': 'ˈvɪzətəd', 'whispers': 'ˈwɪspɚz', 'years': 'jɪɹz'}
PARTS = 'con com in im ex sub inter trans tele auto photo micro bio geo'.split()
W1, W2 = set('aeiou'), set('aeiou') | set('sh ch th wh ck bl cl fr gr sp st nd mp'.split())
STORY4 = """Kit, the one biologist on the submarine, had tracked the same faint pulse for three days. Her microphone picked it up from the bottom of the trench, where no ship had visited in ten years. The pulse began at ten each morning and stopped at exactly ten each night, and no whale is that exact. Kit printed a graph of the pattern and took it to the captain, who inspected it in silence. Then he switched off the lights, stopped the submarine, and instructed the crew to speak in whispers.
When did the pulse stop? at ten each night. at ten each morning. at midnight. What did the captain think made the pulse? a crew that could detect them. a whale in the trench. a broken microphone."""


def words_in(t): return {x.lower() for x in re.findall(r'[A-Za-z]+', t)}
def strip(i): return re.sub('[ˈˌ ]', '', i).replace('ɡ', 'g')


def clips(studio):
    out = set()
    for p in ('words', 'words2', 'words3'):
        out |= {k.lower() for k in json.load(open(f'{studio}/public/assets/audio/{p}/manifest.json', encoding='utf-8'))['en']}
    return out


def main():
    studio = sys.argv[1]
    import phonics as P, check_passages as C
    from check_decodable import blocked, sounds_blocked
    ipa = json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8')); have = clips(studio)
    used = {}
    for f in glob.glob(f'{studio}/src/**/*.ts*', recursive=True):
        if os.path.basename(f) == 'riftScan.ts': continue
        for w in words_in(open(f, encoding='utf-8').read()): used.setdefault(w, os.path.relpath(f, studio))
    # the scan's own stories 1 to 3 and questions (its old word list is not counted: S-535 replaces it)
    old = words_in(open(f'{studio}/src/lib/riftScan.ts', encoding='utf-8').read().split('export const SCAN_PASSAGES')[1].split('export const PASSAGE_STOP_BELOW')[0])
    cut = words_in(open(os.path.join(ROOT, 'docs', 'CUTSCENE-SCRIPTS.md'), encoding='utf-8').read())
    flags, all_words, all_opts, need = [], [w[0] for _, _, ws in GROUPS for w in ws], set(), {}
    if len(all_words) != 64 or len(set(all_words)) != 64: flags.append('not 64 different words')
    for gid, lv, ws in GROUPS:
        if len(ws) != 4: flags.append(f'{gid}: {len(ws)} words')
        taught, world = (W1, 1) if lv == 'w1' else (W2, 2) if lv == 'w2' else C.taught_at(lv)
        for w, i, key, vs, near, far in ws:
            if w in used: flags.append(f'{w}: already in {used[w]}')
            if w in have: flags.append(f'{w}: already has a clip')
            if w in cut: flags.append(f'{w}: in the cutscene scripts')
            if w in words_in(STORY4) | old: flags.append(f'{w}: in a scan story')
            r = C.check_word(w, taught, world, set())
            # A taught World 8 part on a word that passes (microfiber = micro + fiber), the rule of tools/word_plan/w8l5_wordcheck.py.
            if r and lv == 'w8-l4' and any(w.startswith(p) and C.check_word(w[len(p):], taught, world, set()) is None for p in PARTS): r = None
            if r: flags.append(f'{w} ({gid}): {r}')
            prons = {tuple(re.sub(r'\d', '', x) for x in p) for p in P.cmu().get(w, [])}
            if len(prons) > 1: flags.append(f'{w}: more than one reading in the dictionary {prons}')
            sounds = {w: strip(i)}
            for o in (near, far):
                all_opts.add(o)
                if blocked(o) or sounds_blocked(o): flags.append(f'{w}: choice {o} is not classroom safe')
                s = CHOICE_IPA.get(o) or ipa.get(o)
                if not s: flags.append(f'{w}: no sounds for choice {o}'); continue
                if strip(s) in sounds.values(): flags.append(f'{w}: {o} sounds like another choice')
                sounds[o] = strip(s)
                if o not in have: need[o] = s
                elif o in CHOICE_IPA: flags.append(f'{o}: has a clip already; drop it from CHOICE_IPA')
    flags += [f'{w}: is a tap choice of another scan word' for w in set(all_words) & all_opts]
    story = {w: STORY4_IPA.get(w) for w in sorted(words_in(STORY4)) if w not in have}
    flags += [f'story 4: no sounds for {w}' for w, s in story.items() if not s]
    if '--ts' in sys.argv:
        for gid, _, ws in GROUPS:
            print(f"  {{\n    id: '{gid}',\n    words: [")
            for w, i, key, vs, near, far in ws: print(f"      ['{w}', '{near}', '{far}', '{key}'" + (f", '{vs}'" if vs else '') + '],')
            print('    ],\n  },')
        return
    if '--clips' in sys.argv:
        print(json.dumps({'words': {w[0]: w[1] for _, _, ws in GROUPS for w in ws}, 'choices': need, 'story4': story}, ensure_ascii=False, indent=1)); return
    print(len(all_words), 'words,', len(all_opts), 'choices,', len(need), 'choices with no clip,', len(story), 'story 4 words with no clip:', ' '.join(story))
    print(len(flags), 'flags'); [print('  -', f) for f in flags]
    return 1 if flags else 0


if __name__ == '__main__': sys.exit(main())
