"""W6-L3 Cloud Deck word list (Claude, Dec 20, stage 2, prompt S-313). Locks cle (consonant-le), vcccv (three
consonants in the middle). Pool from docs/word-plan.json (level w6-l3): 64 real words, 12 runes (all tap only).
Tiles: every word is a two-part word with syllable tiles and the split mark before tile 1 (can | dle, hun | dred).
Tap choices are sound buttons (the spelling is only the clip's key). docs/DESIGN.md section 29:
  consonant-le word: near = the other reading of the first part (closed with a double letter: drop one, so the first
    part is open and long, little -> litle; closed with two letters: a long vowel, candle -> caindle; open: double
    the consonant, table -> tabble; r or a vowel team: another vowel sound, marble -> morble), far = the consonant in
    the le part changed (candle -> canble);
  three middle consonants: near = the first vowel changed (hundred -> hondred), far = a consonant in the blend
    changed (hundred -> hunbred);
  the four Spanish swap sets come from the word plan (children, sandwich: sh and ch; battle, bottle: b and v).
  The Skyport Docks rules still hold: no choice that changes only a relaxed vowel, no t and d swap, no c before
  i, e or y unless the word has it, no short i and short e pair before m or n.
Runes: near = first vowel changed, far = the le consonant or a blend consonant changed.
Clips: every word, rune and choice; every syl: part that has no syl: clip yet. An open first part is said with its
long vowel (ta /teɪ/); the le part is said the way it sounds in a word (dle /dəl/, like "dul"); every other part is
said the way it is spelled.
Run:  python3 -I tools/studio-tests/w6l3_list.py [--ts OUT.ts] [--gloss OUT.ts] [--ipa OUT.json] [--words OUT.txt]
      [--manifest STUDIO_WORD_MANIFEST.json]  (with --manifest: lists only syl: clips the Studio does not have yet)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# word: ([near, far], Spanish, English meaning, IPA of the word)
WORDS = {
 # consonant-le, closed first part (21)
 'little': (['litle', 'lipple'], 'pequeño', 'Small; not big.', 'ˈlɪtəl'),
 'middle': (['midle', 'mibble'], 'medio o centro', 'The part in the center.', 'ˈmɪdəl'),
 'battle': (['vattle', 'buttle'], 'batalla', 'A fight between two sides.', 'ˈbætəl'),
 'bottle': (['vottle', 'bettle'], 'botella', 'A glass or plastic holder for drinks.', 'ˈbɑtəl'),
 'settle': (['setle', 'seggle'], 'acomodarse o resolver', 'To come to rest; or to end a fight.', 'ˈsɛtəl'),
 'puzzle': (['puzle', 'pubble'], 'rompecabezas', 'A game or problem you think hard to solve.', 'ˈpʌzəl'),
 'simple': (['symple', 'simkle'], 'simple o sencillo', 'Easy; not hard.', 'ˈsɪmpəl'),
 'single': (['syngle', 'sindle'], 'solo o único', 'Just one.', 'ˈsɪŋɡəl'),
 'handle': (['haindle', 'hanble'], 'manija o manejar', 'The part you hold; or to take care of something.', 'ˈhændəl'),
 'candle': (['caindle', 'canble'], 'vela', 'A stick of wax that burns to give light.', 'ˈkændəl'),
 'jungle': (['joongle', 'jundle'], 'jungla o selva', 'A thick, wet forest.', 'ˈdʒʌŋɡəl'),
 'temple': (['teemple', 'temkle'], 'templo', 'A building for worship.', 'ˈtɛmpəl'),
 'angle': (['aingle', 'andle'], 'ángulo', 'The space between two lines that meet.', 'ˈæŋɡəl'),
 'tumble': (['toomble', 'tumple'], 'caer rodando', 'To fall and roll over.', 'ˈtʌmbəl'),
 'humble': (['hoomble', 'humdle'], 'humilde', 'Not proud; plain and modest.', 'ˈhʌmbəl'),
 'scramble': (['scraimble', 'scrample'], 'trepar deprisa o revolver', 'To move fast in a messy way.', 'ˈskɹæmbəl'),
 'struggle': (['strugle', 'strubble'], 'luchar o esforzarse', 'To try very hard at something tough.', 'ˈstɹʌɡəl'),
 'shuttle': (['shutle', 'shubble'], 'transbordador', 'A craft that goes back and forth.', 'ˈʃʌtəl'),
 'throttle': (['throtle', 'throbble'], 'acelerador', 'The part that sets how fast an engine runs.', 'ˈθɹɑtəl'),
 'topple': (['tople', 'tobble'], 'derribar o caerse', 'To fall over.', 'ˈtɑpəl'),
 'huddle': (['hudle', 'hupple'], 'acurrucarse o amontonarse', 'To crowd close together.', 'ˈhʌdəl'),
 # consonant-le, open first part (7)
 'table': (['tabble', 'tagle'], 'mesa', 'A flat top on legs.', 'ˈteɪbəl'),
 'cable': (['cabble', 'caple'], 'cable', 'A thick wire.', 'ˈkeɪbəl'),
 'stable': (['stabble', 'stagle'], 'estable o establo', 'Steady; or a barn for horses.', 'ˈsteɪbəl'),
 'noble': (['nobble', 'nodle'], 'noble', 'Good and brave; or from a ruling family.', 'ˈnoʊbəl'),
 'title': (['tittle', 'tible'], 'título', 'The name of a book, a song or a level.', 'ˈtaɪtəl'),
 'able': (['abble', 'agle'], 'capaz', 'Can do it.', 'ˈeɪbəl'),
 'idle': (['iddle', 'ible'], 'inactivo', 'Not working; doing nothing.', 'ˈaɪdəl'),
 # consonant-le, r or a vowel team in the first part (8)
 'marble': (['morble', 'marple'], 'mármol o canica', 'A hard, smooth stone; or a small glass ball.', 'ˈmɑɹbəl'),
 'circle': (['sarcle', 'cirple'], 'círculo', 'A round shape.', 'ˈsɝkəl'),
 'purple': (['parple', 'purble'], 'morado', 'A color made of red and blue.', 'ˈpɝpəl'),
 'startle': (['stortle', 'starkle'], 'asustar o sobresaltar', 'To give a sudden scare.', 'ˈstɑɹtəl'),
 'sparkle': (['sporkle', 'sparple'], 'brillar o destellar', 'To shine with little flashes of light.', 'ˈspɑɹkəl'),
 'eagle': (['aigle', 'eable'], 'águila', 'A big bird that hunts.', 'ˈiɡəl'),
 'needle': (['naidle', 'neeble'], 'aguja', 'A thin, sharp piece of metal for sewing.', 'ˈnidəl'),
 'beetle': (['baitle', 'beeple'], 'escarabajo', 'A bug with a hard shell.', 'ˈbitəl'),
 # three consonants in the middle (28)
 'hundred': (['hondred', 'hunbred'], 'cien', 'The number 100.', 'ˈhʌndɹəd'),
 'children': (['shildren', 'chaldren'], 'niños', 'Kids; more than one child.', 'ˈtʃɪldɹən'),
 'monster': (['manster', 'monsker'], 'monstruo', 'A big, scary creature.', 'ˈmɑnstɚ'),
 'complete': (['camplete', 'comflete'], 'completo o completar', 'Whole; or to finish.', 'kəmˈplit'),
 'complex': (['cumplex', 'comflex'], 'complejo', 'Has many parts; not simple.', 'ˈkɑmplɛks'),
 'district': (['dastrict', 'disprict'], 'distrito', 'One part of a city or a state.', 'ˈdɪstɹɪkt'),
 'extra': (['oxtra', 'expra'], 'extra', 'More than you need.', 'ˈɛkstɹə'),
 'address': (['oddress', 'adbress'], 'dirección', 'Where a home or a building is.', 'ˈædɹɛs'),
 'explain': (['oxplain', 'exblain'], 'explicar', 'To tell how or why.', 'ɪkˈspleɪn'),
 'conflict': (['canflict', 'conplict'], 'conflicto', 'A fight or a clash.', 'ˈkɑnflɪkt'),
 'extreme': (['oxtreme', 'expreme'], 'extremo', 'Very great; at the far end.', 'ɪkˈstɹim'),
 'empty': (['ampty', 'embty'], 'vacío', 'With nothing inside.', 'ˈɛmpti'),
 'instant': (['anstant', 'inspant'], 'instante o instantáneo', 'A very short time; right away.', 'ˈɪnstənt'),
 'contrast': (['cantrast', 'conprast'], 'contraste', 'A big difference between two things.', 'ˈkɑntɹæst'),
 'hungry': (['hingry', 'hunbry'], 'hambriento', 'Wanting food.', 'ˈhʌŋɡɹi'),
 'angry': (['ongry', 'anbry'], 'enojado', 'Mad; very upset.', 'ˈæŋɡɹi'),
 'explore': (['oxplore', 'exflore'], 'explorar', 'To travel to find out about a place.', 'ɪkˈsplɔɹ'),
 'explode': (['oxplode', 'exflode'], 'explotar', 'To burst with a loud bang.', 'ɪkˈsploʊd'),
 'inspect': (['anspect', 'instect'], 'inspeccionar', 'To look at closely.', 'ɪnˈspɛkt'),
 'fortress': (['furtress', 'forpress'], 'fortaleza', 'A strong building that keeps people safe.', 'ˈfɔɹtɹəs'),
 'sentry': (['santry', 'senpry'], 'centinela', 'A guard on watch.', 'ˈsɛntɹi'),
 'entry': (['antry', 'enpry'], 'entrada', 'A way in.', 'ˈɛntɹi'),
 'transmit': (['trensmit', 'transbit'], 'transmitir', 'To send a message or a signal.', 'tɹænzˈmɪt'),
 'instruct': (['anstruct', 'inscruct'], 'instruir', 'To teach or tell how.', 'ɪnˈstɹʌkt'),
 'construct': (['canstruct', 'conscruct'], 'construir', 'To build.', 'kənˈstɹʌkt'),
 'partner': (['portner', 'parkner'], 'compañero', 'A person you work or play with.', 'ˈpɑɹtnɚ'),
 'surprise': (['sarprise', 'surbrise'], 'sorpresa', 'Something you did not expect.', 'sɚˈpɹaɪz'),
 'sandwich': (['sandwish', 'sindwich'], 'sándwich', 'Food between two slices of bread.', 'ˈsænwɪtʃ'),
}
# IPA of every tap choice (said whole; stress as in the word).
CHOICE_IPA = {
 'litle': 'ˈlaɪtəl', 'lipple': 'ˈlɪpəl', 'midle': 'ˈmaɪdəl', 'mibble': 'ˈmɪbəl', 'vattle': 'ˈvætəl', 'buttle': 'ˈbʌtəl',
 'vottle': 'ˈvɑtəl', 'bettle': 'ˈbɛtəl', 'setle': 'ˈsitəl', 'seggle': 'ˈsɛɡəl', 'puzle': 'ˈpjuzəl', 'pubble': 'ˈpʌbəl',
 'symple': 'ˈsaɪmpəl', 'simkle': 'ˈsɪmkəl', 'syngle': 'ˈsaɪŋɡəl', 'sindle': 'ˈsɪndəl', 'haindle': 'ˈheɪndəl',
 'hanble': 'ˈhænbəl', 'caindle': 'ˈkeɪndəl', 'canble': 'ˈkænbəl', 'joongle': 'ˈdʒuŋɡəl', 'jundle': 'ˈdʒʌndəl',
 'teemple': 'ˈtimpəl', 'temkle': 'ˈtɛmkəl', 'aingle': 'ˈeɪŋɡəl', 'andle': 'ˈændəl', 'toomble': 'ˈtumbəl',
 'tumple': 'ˈtʌmpəl', 'hoomble': 'ˈhumbəl', 'humdle': 'ˈhʌmdəl', 'scraimble': 'ˈskɹeɪmbəl', 'scrample': 'ˈskɹæmpəl',
 'strugle': 'ˈstɹuɡəl', 'strubble': 'ˈstɹʌbəl', 'shutle': 'ˈʃutəl', 'shubble': 'ˈʃʌbəl', 'throtle': 'ˈθɹoʊtəl',
 'throbble': 'ˈθɹɑbəl', 'tople': 'ˈtoʊpəl', 'tobble': 'ˈtɑbəl', 'hudle': 'ˈhudəl', 'hupple': 'ˈhʌpəl',
 'tabble': 'ˈtæbəl', 'tagle': 'ˈteɪɡəl', 'cabble': 'ˈkæbəl', 'caple': 'ˈkeɪpəl', 'stabble': 'ˈstæbəl',
 'stagle': 'ˈsteɪɡəl', 'nobble': 'ˈnɑbəl', 'nodle': 'ˈnoʊdəl', 'tittle': 'ˈtɪtəl', 'tible': 'ˈtaɪbəl',
 'abble': 'ˈæbəl', 'agle': 'ˈeɪɡəl', 'iddle': 'ˈɪdəl', 'ible': 'ˈaɪbəl',
 'morble': 'ˈmɔɹbəl', 'marple': 'ˈmɑɹpəl', 'sarcle': 'ˈsɑɹkəl', 'cirple': 'ˈsɝpəl', 'parple': 'ˈpɑɹpəl',
 'purble': 'ˈpɝbəl', 'stortle': 'ˈstɔɹtəl', 'starkle': 'ˈstɑɹkəl', 'sporkle': 'ˈspɔɹkəl', 'sparple': 'ˈspɑɹpəl',
 'aigle': 'ˈeɪɡəl', 'eable': 'ˈibəl', 'naidle': 'ˈneɪdəl', 'neeble': 'ˈnibəl', 'baitle': 'ˈbeɪtəl', 'beeple': 'ˈbipəl',
 'hondred': 'ˈhɑndɹəd', 'hunbred': 'ˈhʌnbɹəd', 'shildren': 'ˈʃɪldɹən', 'chaldren': 'ˈtʃældɹən',
 'manster': 'ˈmænstɚ', 'monsker': 'ˈmɑnskɚ', 'camplete': 'kæmˈplit', 'comflete': 'kəmˈflit',
 'cumplex': 'ˈkʌmplɛks', 'comflex': 'ˈkɑmflɛks', 'dastrict': 'ˈdæstɹɪkt', 'disprict': 'ˈdɪspɹɪkt',
 'oxtra': 'ˈɑkstɹə', 'expra': 'ˈɛkspɹə', 'oddress': 'ˈɑdɹɛs', 'adbress': 'ˈædbɹɛs', 'oxplain': 'ɑkˈspleɪn',
 'exblain': 'ɛksˈbleɪn', 'canflict': 'ˈkænflɪkt', 'conplict': 'ˈkɑnplɪkt', 'oxtreme': 'ɑkˈstɹim',
 'expreme': 'ɛkˈspɹim', 'ampty': 'ˈæmpti', 'embty': 'ˈɛmbti', 'anstant': 'ˈænstənt', 'inspant': 'ˈɪnspənt',
 'cantrast': 'ˈkæntɹæst', 'conprast': 'ˈkɑnpɹæst', 'hingry': 'ˈhɪŋɡɹi', 'hunbry': 'ˈhʌnbɹi', 'ongry': 'ˈɑŋɡɹi',
 'anbry': 'ˈænbɹi', 'oxplore': 'ɑkˈsplɔɹ', 'exflore': 'ɛkˈsflɔɹ', 'oxplode': 'ɑkˈsploʊd', 'exflode': 'ɛkˈsfloʊd',
 'anspect': 'ænˈspɛkt', 'instect': 'ɪnˈstɛkt', 'furtress': 'ˈfɝtɹəs', 'forpress': 'ˈfɔɹpɹəs', 'santry': 'ˈsæntɹi',
 'senpry': 'ˈsɛnpɹi', 'antry': 'ˈæntɹi', 'enpry': 'ˈɛnpɹi', 'trensmit': 'tɹɛnzˈmɪt', 'transbit': 'tɹænzˈbɪt',
 'anstruct': 'ænˈstɹʌkt', 'inscruct': 'ɪnˈskɹʌkt', 'canstruct': 'kænˈstɹʌkt', 'conscruct': 'kənˈskɹʌkt',
 'portner': 'ˈpɔɹtnɚ', 'parkner': 'ˈpɑɹknɚ', 'sarprise': 'sɑɹˈpɹaɪz', 'surbrise': 'sɚˈbɹaɪz',
 'sandwish': 'ˈsænwɪʃ', 'sindwich': 'ˈsɪnwɪtʃ',
}
# Runes: ([near, far], IPA of the rune). Open runes say their first part long (fla /fleɪ/).
RUNES = {
 'blupple': (['blapple', 'blubble'], 'ˈblʌpəl'), 'pruggle': (['praggle', 'pruddle'], 'ˈpɹʌɡəl'),
 'plapple': (['plipple', 'plabble'], 'ˈplæpəl'), 'fluddle': (['fliddle', 'flubble'], 'ˈflʌdəl'),
 'blibble': (['blobble', 'bliddle'], 'ˈblɪbəl'), 'fladle': (['flidle', 'flable'], 'ˈfleɪdəl'),
 'smible': (['smoble', 'smidle'], 'ˈsmaɪbəl'), 'temfrop': (['tamfrop', 'temprop'], 'ˈtɛmfɹɑp'),
 'snindrid': (['snondrid', 'sninbrid'], 'ˈsnɪndɹɪd'), 'trilstot': (['tralstot', 'trilspot'], 'ˈtɹɪlstɑt'),
 'crunblen': (['cranblen', 'crunflen'], 'ˈkɹʌnblɛn'), 'minplim': (['monplim', 'minclim'], 'ˈmɪnplɪm'),
}
RUNE_CHOICE_IPA = {
 'blapple': 'ˈblæpəl', 'blubble': 'ˈblʌbəl', 'praggle': 'ˈpɹæɡəl', 'pruddle': 'ˈpɹʌdəl', 'plipple': 'ˈplɪpəl',
 'plabble': 'ˈplæbəl', 'fliddle': 'ˈflɪdəl', 'flubble': 'ˈflʌbəl', 'blobble': 'ˈblɑbəl', 'bliddle': 'ˈblɪdəl',
 'flidle': 'ˈflaɪdəl', 'flable': 'ˈfleɪbəl', 'smoble': 'ˈsmoʊbəl', 'smidle': 'ˈsmaɪdəl', 'tamfrop': 'ˈtæmfɹɑp',
 'temprop': 'ˈtɛmpɹɑp', 'snondrid': 'ˈsnɑndɹɪd', 'sninbrid': 'ˈsnɪnbɹɪd', 'tralstot': 'ˈtɹælstɑt',
 'trilspot': 'ˈtɹɪlspɑt', 'cranblen': 'ˈkɹænblɛn', 'crunflen': 'ˈkɹʌnflɛn', 'monplim': 'ˈmɑnplɪm',
 'minclim': 'ˈmɪnklɪm',
}
# Every syllable part, said alone. Open first parts long; an le part said as in a word (dle /dəl/); others as spelled.
SYL_IPA = {
 'lit': 'lɪt', 'tle': 'təl', 'mid': 'mɪd', 'dle': 'dəl', 'bat': 'bæt', 'bot': 'bɑt', 'set': 'sɛt', 'puz': 'pʌz',
 'zle': 'zəl', 'sim': 'sɪm', 'ple': 'pəl', 'sin': 'sɪn', 'gle': 'ɡəl', 'han': 'hæn', 'can': 'kæn', 'jun': 'dʒʌn',
 'tem': 'tɛm', 'an': 'æn', 'tum': 'tʌm', 'ble': 'bəl', 'hum': 'hʌm', 'scram': 'skɹæm', 'strug': 'stɹʌɡ',
 'shut': 'ʃʌt', 'throt': 'θɹɑt', 'top': 'tɑp', 'hud': 'hʌd', 'ta': 'teɪ', 'ca': 'keɪ', 'sta': 'steɪ', 'no': 'noʊ',
 'ti': 'taɪ', 'a': 'eɪ', 'i': 'aɪ', 'mar': 'mɑɹ', 'cir': 'sɝ', 'cle': 'kəl', 'pur': 'pɝ', 'star': 'stɑɹ',
 'spar': 'spɑɹ', 'kle': 'kəl', 'ea': 'i', 'nee': 'ni', 'bee': 'bi',
 'hun': 'hʌn', 'dred': 'dɹɛd', 'chil': 'tʃɪl', 'dren': 'dɹɛn', 'mon': 'mɑn', 'ster': 'stɝ', 'com': 'kɑm',
 'plete': 'plit', 'plex': 'plɛks', 'dis': 'dɪs', 'trict': 'tɹɪkt', 'ex': 'ɛks', 'tra': 'tɹə', 'ad': 'æd',
 'dress': 'dɹɛs', 'plain': 'pleɪn', 'con': 'kɑn', 'flict': 'flɪkt', 'treme': 'tɹim', 'emp': 'ɛmp', 'ty': 'ti',
 'in': 'ɪn', 'stant': 'stænt', 'trast': 'tɹæst', 'gry': 'ɡɹi', 'plore': 'plɔɹ', 'plode': 'ploʊd', 'spect': 'spɛkt',
 'for': 'fɔɹ', 'tress': 'tɹɛs', 'sen': 'sɛn', 'try': 'tɹi', 'en': 'ɛn', 'trans': 'tɹæns', 'mit': 'mɪt',
 'struct': 'stɹʌkt', 'part': 'pɑɹt', 'ner': 'nɚ', 'sur': 'sɝ', 'prise': 'pɹaɪz', 'sand': 'sænd', 'wich': 'wɪtʃ',
 'blup': 'blʌp', 'prug': 'pɹʌɡ', 'plap': 'plæp', 'flud': 'flʌd', 'blib': 'blɪb', 'fla': 'fleɪ', 'smi': 'smaɪ',
 'frop': 'fɹɑp', 'snin': 'snɪn', 'drid': 'dɹɪd', 'tril': 'tɹɪl', 'stot': 'stɑt', 'crun': 'kɹʌn', 'blen': 'blɛn',
 'min': 'mɪn', 'plim': 'plɪm',
}
# Already recorded for Skyport Docks or Hangar Nine with the same sound (S-288, S-304): no new clip.
SYL_RECORDED = {'mid', 'bot', 'can', 'jun', 'ti', 'mar', 'mon', 'com', 'con', 'ty', 'in', 'for', 'en', 'min'}
COGNATE = {'battle', 'bottle', 'simple', 'temple', 'angle', 'jungle', 'cable', 'stable', 'noble', 'title', 'circle',
           'eagle', 'humble', 'monster', 'complete', 'complex', 'district', 'extra', 'conflict', 'extreme', 'instant',
           'contrast', 'explore', 'explode', 'inspect', 'fortress', 'entry', 'transmit', 'instruct', 'construct',
           'surprise'}
SYLLABLE = {'cle', 'vcccv'}


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w6-l3'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w = pe['w']; opts, es, _, _ = WORDS[w]
        assert ''.join(pe['tiles']) == w and len(pe['tiles']) == 2, w
        assert bool(pe.get('cognate')) == (w in COGNATE), w
        # the split mark sits before tile 1 for every two-part word (the plan's targetTileIdx 0 for vcccv is not used)
        e = dict(w=w, kind='real', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1, options=opts, es=es)
        if w in COGNATE: e['cognate'] = True
        real.append(e)
    for pe in me['runes']:
        w = pe['w']
        assert ''.join(pe['tiles']) == w and pe.get('noSpeak'), w
        runes.append(dict(w=w, kind='rune', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1,
                          options=RUNES[w][0], azureRef=w, noSpeak=True))
    pool = {e['w'] for e in real + runes}
    allopts = [o for e in real + runes for o in e['options']]
    for e in real + runes:
        assert len(set(e['options'])) == 2 and e['w'] not in e['options'], e['w']
        for o in e['options']: assert o not in pool, (e['w'], o)
    assert len(real) == 64 and len(runes) == 12, (len(real), len(runes))
    assert set(WORDS) == {e['w'] for e in real}
    cnt = {}
    for e in real: cnt[e['pattern']] = cnt.get(e['pattern'], 0) + 1
    assert cnt == {'cle': 36, 'vcccv': 28}, cnt
    for s in me['swapSets']:
        e = [x for x in real if x['w'] == s['w']][0]
        assert e['options'] == s['options'], (s['w'], e['options'], s['options'])
    for e in real: assert all(o in CHOICE_IPA for o in e['options']), e['w']
    for e in runes: assert all(o in RUNE_CHOICE_IPA for o in e['options']), e['w']
    assert set(CHOICE_IPA) == {o for e in real for o in e['options']}
    assert set(RUNE_CHOICE_IPA) == {o for e in runes for o in e['options']}
    return real, runes


def syl_parts(real, runes):
    out = {}
    for e in real + runes:
        if e['pattern'] in SYLLABLE:
            for t in e['tiles']: out[t] = SYL_IPA[t]
    assert set(out) == set(SYL_IPA), set(SYL_IPA) ^ set(out)
    return out


def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def row(e):
    p = ['w: %s' % q(e['w']), "kind: '%s'" % e['kind'], "pattern: '%s'" % e['pattern'],
         'tiles: [%s]' % ', '.join(q(t) for t in e['tiles']), 'targetTileIdx: %d' % e['targetTileIdx'],
         'options: [%s]' % ', '.join(q(t) for t in e['options'])]
    if 'es' in e: p.append('es: %s' % q(e['es']))
    if e.get('cognate'): p.append('cognate: true')
    if e.get('vowelSound'): p.append('vowelSound: %s' % q(e['vowelSound']))
    if 'azureRef' in e: p.append('azureRef: %s' % q(e['azureRef']))
    if e.get('noSpeak'): p.append('noSpeak: true')
    return '  { ' + ', '.join(p) + ' },'


def ts(real, runes):
    return '\n'.join(['export const W6_L3_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W6_L3_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[1]), q(v[2])) for w, v in WORDS.items())


def ipa(real, runes, have=None):
    syl = syl_parts(real, runes)
    new_syl = {k: v for k, v in syl.items() if k not in SYL_RECORDED and (have is None or 'syl:' + k not in have)}
    return {
        'words': {w: v[3] for w, v in WORDS.items()},
        'runes': {w: v[1] for w, v in RUNES.items()},
        'syl': {'syl:' + k: v for k, v in sorted(new_syl.items())},
        'choices': {o: CHOICE_IPA[o] for e in real for o in e['options']},
        'runeChoices': {o: RUNE_CHOICE_IPA[o] for e in runes for o in e['options']},
    }


if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    have = None
    if '--manifest' in sys.argv:
        have = json.load(open(sys.argv[sys.argv.index('--manifest') + 1], encoding='utf-8'))['en']
    out('--ts', ts(real, runes))
    out('--gloss', gloss() + '\n')
    out('--words', ' '.join(sorted({w for e in real + runes for w in [e['w'], *e['options']]})))
    i = ipa(real, runes, have)
    out('--ipa', json.dumps(i, ensure_ascii=False, indent=1) + '\n')
    print(len(real), 'words,', len(runes), 'runes,', len(i['syl']), 'new syl clips,', len(i['choices']), 'choices,',
          len(i['runeChoices']), 'rune choices ok')
