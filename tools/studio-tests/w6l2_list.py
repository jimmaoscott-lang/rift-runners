"""W6-L2 Hangar Nine word list (Claude, Dec 19, stage 2, prompt S-303). Locks open, flex, y_i, y_e.
Pool from docs/word-plan.json (level w6-l2): 64 real words, 12 runes (all tap only).
Tiles: two-part words (open, flex, y_e) keep syllable tiles with the split before tile 1 (ro | bot). One-part y words
(fly) use sound tiles (fl | y) with the y as the target tile (it plays long i).
Tap choices are sound buttons (the spelling is only the clip's key). docs/DESIGN.md section 28:
  open word: near = the short reading of the first part (robot -> robbot), far = a consonant at the split changed;
  flex word: near = the long reading of the first part (cabin -> caibin), far = a consonant at the split changed;
  y long i word: near = y says long e (fly -> flee), far = a consonant changed (fly -> fry);
  y long e word: near = y says long i (happy -> happigh), far = a consonant at the split changed;
  the four Spanish swap sets come from the word plan (basic, broken, visit: b and v; finish: sh and ch).
  The Skyport Docks rules still hold: no choice that changes only a relaxed vowel, no t and d swap, no c before
  i, e or y unless the word has it.
Runes: near = first vowel changed, far = a consonant at the split changed (y runes: y says long e, then a consonant).
Clips: every word, rune and choice; every syl: part of a two-part word or rune that has no syl: clip yet. An open first
part is said with its long vowel (ro /roʊ/); a part that ends in y says long e (py /pi/); every other part is said the
way it is spelled with a short vowel (bot /bɑt/).
Run:  python3 -I tools/studio-tests/w6l2_list.py [--ts OUT.ts] [--gloss OUT.ts] [--ipa OUT.json] [--words OUT.txt]
      [--manifest STUDIO_WORD_MANIFEST.json]  (with --manifest: lists only syl: clips the Studio does not have yet)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# word: ([near, far], Spanish, English meaning, IPA of the word)
WORDS = {
 # open (28)
 'music': (['muzzic', 'mupic'], 'música', 'Sounds, songs and tunes.', 'ˈmjuzɪk'),
 'human': (['humman', 'huvan'], 'humano', 'A person.', 'ˈhjumən'),
 'open': (['oppen', 'olen'], 'abrir o abierto', 'Not shut.', 'ˈoʊpən'),
 'final': (['finnal', 'fimal'], 'final', 'The last one.', 'ˈfaɪnəl'),
 'local': (['loccal', 'lofal'], 'local', 'Close to where you live.', 'ˈloʊkəl'),
 'basic': (['vasic', 'bisic'], 'básico', 'Simple; the first and most needed part.', 'ˈbeɪsɪk'),
 'robot': (['robbot', 'romot'], 'robot', 'A machine that can move and do jobs.', 'ˈroʊbɑt'),
 'tiger': (['tigger', 'tiber'], 'tigre', 'A big wild cat with stripes.', 'ˈtaɪɡɚ'),
 'pilot': (['pillot', 'pifot'], 'piloto', 'A person who flies a plane.', 'ˈpaɪlət'),
 'hero': (['herro', 'hemo'], 'héroe', 'A brave person who helps others.', 'ˈhɪɹoʊ'),
 'zero': (['zerro', 'zemo'], 'cero', 'The number 0; none.', 'ˈzɪɹoʊ'),
 'focus': (['foccus', 'fopus'], 'enfocar o concentrarse', 'To pay close attention to one thing.', 'ˈfoʊkəs'),
 'student': (['studdent', 'stubent'], 'estudiante', 'A person who goes to school to learn.', 'ˈstudənt'),
 'secret': (['seccret', 'sepret'], 'secreto', 'Something that is kept hidden.', 'ˈsikɹət'),
 'protect': (['prottect', 'propect'], 'proteger', 'To keep safe.', 'pɹəˈtɛkt'),
 'defend': (['deffend', 'desend'], 'defender', 'To keep safe from an attack.', 'dɪˈfɛnd'),
 'begin': (['beggin', 'bemin'], 'empezar', 'To start.', 'bɪˈɡɪn'),
 'broken': (['vroken', 'briken'], 'roto', 'In pieces; not working.', 'ˈbɹoʊkən'),
 'bonus': (['bonnus', 'bomus'], 'bono o premio extra', 'Something extra you get.', 'ˈboʊnəs'),
 'moment': (['momment', 'mobent'], 'momento', 'A very short time.', 'ˈmoʊmənt'),
 'silent': (['sillent', 'sifent'], 'silencioso', 'With no sound.', 'ˈsaɪlənt'),
 'radar': (['raddar', 'rabar'], 'radar', 'A machine that finds things far away with radio waves.', 'ˈɹeɪdɑɹ'),
 'glider': (['glidder', 'gliper'], 'planeador', 'A plane with no engine that rides the wind.', 'ˈɡlaɪdɚ'),
 'program': (['proggram', 'probram'], 'programa', 'A plan, a show, or a set of steps for a computer.', 'ˈpɹoʊɡɹæm'),
 'tiny': (['tinny', 'timy'], 'diminuto', 'Very small.', 'ˈtaɪni'),
 'navy': (['navvy', 'naby'], 'marina', 'A country\'s ships and sailors.', 'ˈneɪvi'),
 'duty': (['dutty', 'dumy'], 'deber', 'A job you must do.', 'ˈduti'),
 'crazy': (['crazzy', 'cravy'], 'loco', 'Wild; not making sense.', 'ˈkɹeɪzi'),
 # flex (16)
 'never': (['neever', 'nemer'], 'nunca', 'Not at any time.', 'ˈnɛvɚ'),
 'second': (['seecond', 'sepond'], 'segundo', 'Next after the first; or a very short time.', 'ˈsɛkənd'),
 'level': (['leevel', 'lebel'], 'nivel', 'How high something is; one stage of a game.', 'ˈlɛvəl'),
 'seven': (['seeven', 'sefen'], 'siete', 'The number 7.', 'ˈsɛvən'),
 'river': (['ryver', 'riber'], 'río', 'A long stream of water.', 'ˈɹɪvɚ'),
 'visit': (['bisit', 'vasit'], 'visitar', 'To go to see a person or a place.', 'ˈvɪzɪt'),
 'model': (['moadel', 'mobel'], 'modelo', 'A small copy of something.', 'ˈmɑdəl'),
 'travel': (['traivel', 'trabel'], 'viajar', 'To go from place to place.', 'ˈtɹævəl'),
 'solid': (['sohlid', 'sobid'], 'sólido', 'Hard and firm, not a liquid.', 'ˈsɑlɪd'),
 'finish': (['finich', 'fanish'], 'terminar', 'To come to the end.', 'ˈfɪnɪʃ'),
 'limit': (['lymit', 'linit'], 'límite', 'The most there can be.', 'ˈlɪmɪt'),
 'planet': (['plainet', 'plamet'], 'planeta', 'A big round world that goes around a star.', 'ˈplænɪt'),
 'cabin': (['caibin', 'camin'], 'cabaña o cabina', 'A small house; or the room where people sit in a plane.', 'ˈkæbɪn'),
 'comet': (['coamet', 'conet'], 'cometa', 'A ball of ice and dust that flies through space.', 'ˈkɑmɪt'),
 'metal': (['meetal', 'mepal'], 'metal', 'A hard, shiny stuff like iron or steel.', 'ˈmɛtəl'),
 'sonic': (['soanic', 'somic'], 'sónico', 'Of sound.', 'ˈsɑnɪk'),
 # y says long i (8)
 'try': (['tree', 'bry'], 'intentar', 'To do your best to do something.', 'tɹaɪ'),
 'fly': (['flee', 'fry'], 'volar', 'To move through the air.', 'flaɪ'),
 'dry': (['dree', 'gry'], 'seco', 'With no water.', 'dɹaɪ'),
 'sky': (['skee', 'sly'], 'cielo', 'The space above the land, where you see clouds.', 'skaɪ'),
 'cry': (['cree', 'cly'], 'llorar o gritar', 'To shed tears; or to call out loud.', 'kɹaɪ'),
 'shy': (['shee', 'chy'], 'tímido', 'A little scared to talk to people.', 'ʃaɪ'),
 'spy': (['spee', 'sty'], 'espía', 'A person who watches in secret.', 'spaɪ'),
 'why': (['whee', 'hy'], 'por qué', 'For what reason.', 'waɪ'),
 # y says long e (12)
 'happy': (['happigh', 'haffy'], 'feliz', 'Glad; feeling good.', 'ˈhæpi'),
 'party': (['partigh', 'parky'], 'fiesta', 'A time when people get together for fun.', 'ˈpɑɹti'),
 'army': (['armigh', 'arny'], 'ejército', 'A big group of soldiers.', 'ˈɑɹmi'),
 'plenty': (['plentigh', 'plenky'], 'mucho o bastante', 'As much as you need, or more.', 'ˈplɛnti'),
 'twenty': (['twentigh', 'twenly'], 'veinte', 'The number 20.', 'ˈtwɛnti'),
 'heavy': (['heavigh', 'heaby'], 'pesado', 'Hard to lift.', 'ˈhɛvi'),
 'dirty': (['dirtigh', 'dirpy'], 'sucio', 'Not clean.', 'ˈdɝti'),
 'sunny': (['sunnigh', 'suppy'], 'soleado', 'With lots of sun.', 'ˈsʌni'),
 'sixty': (['sixtigh', 'sixly'], 'sesenta', 'The number 60.', 'ˈsɪksti'),
 'funny': (['funnigh', 'fubby'], 'gracioso', 'Makes you laugh.', 'ˈfʌni'),
 'windy': (['windigh', 'wingy'], 'ventoso', 'With lots of wind.', 'ˈwɪndi'),
 'fifty': (['fiftigh', 'fifky'], 'cincuenta', 'The number 50.', 'ˈfɪfti'),
}
# IPA of every tap choice (said whole; the part it shares with the word is said the way the word says it).
CHOICE_IPA = {
 'muzzic': 'ˈmʌzɪk', 'mupic': 'ˈmjupɪk', 'humman': 'ˈhʌmən', 'huvan': 'ˈhjuvən', 'oppen': 'ˈɑpən', 'olen': 'ˈoʊlən',
 'finnal': 'ˈfɪnəl', 'fimal': 'ˈfaɪməl', 'loccal': 'ˈlɑkəl', 'lofal': 'ˈloʊfəl', 'vasic': 'ˈveɪsɪk', 'bisic': 'ˈbaɪsɪk',
 'robbot': 'ˈɹɑbɑt', 'romot': 'ˈɹoʊmɑt', 'tigger': 'ˈtɪɡɚ', 'tiber': 'ˈtaɪbɚ', 'pillot': 'ˈpɪlət', 'pifot': 'ˈpaɪfət',
 'herro': 'ˈhɛɹoʊ', 'hemo': 'ˈhimoʊ', 'zerro': 'ˈzɛɹoʊ', 'zemo': 'ˈzimoʊ', 'foccus': 'ˈfɑkəs', 'fopus': 'ˈfoʊpəs',
 'studdent': 'ˈstʌdənt', 'stubent': 'ˈstubənt', 'seccret': 'ˈsɛkɹət', 'sepret': 'ˈsipɹət',
 'prottect': 'ˈpɹɑtɛkt', 'propect': 'pɹəˈpɛkt', 'deffend': 'ˈdɛfɛnd', 'desend': 'dɪˈsɛnd', 'beggin': 'ˈbɛɡɪn',
 'bemin': 'bɪˈmɪn', 'vroken': 'ˈvɹoʊkən', 'briken': 'ˈbɹaɪkən', 'bonnus': 'ˈbɑnəs', 'bomus': 'ˈboʊməs',
 'momment': 'ˈmɑmənt', 'mobent': 'ˈmoʊbənt', 'sillent': 'ˈsɪlənt', 'sifent': 'ˈsaɪfənt', 'raddar': 'ˈɹædɑɹ',
 'rabar': 'ˈɹeɪbɑɹ', 'glidder': 'ˈɡlɪdɚ', 'gliper': 'ˈɡlaɪpɚ', 'proggram': 'ˈpɹɑɡɹæm', 'probram': 'ˈpɹoʊbɹæm',
 'tinny': 'ˈtɪni', 'timy': 'ˈtaɪmi', 'navvy': 'ˈnævi', 'naby': 'ˈneɪbi', 'dutty': 'ˈdʌti', 'dumy': 'ˈdumi',
 'crazzy': 'ˈkɹæzi', 'cravy': 'ˈkɹeɪvi',
 'neever': 'ˈnivɚ', 'nemer': 'ˈnɛmɚ', 'seecond': 'ˈsikənd', 'sepond': 'ˈsɛpənd', 'leevel': 'ˈlivəl', 'lebel': 'ˈlɛbəl',
 'seeven': 'ˈsivən', 'sefen': 'ˈsɛfən', 'ryver': 'ˈɹaɪvɚ', 'riber': 'ˈɹɪbɚ', 'bisit': 'ˈbɪzɪt', 'vasit': 'ˈvæzɪt',
 'moadel': 'ˈmoʊdəl', 'mobel': 'ˈmɑbəl', 'traivel': 'ˈtɹeɪvəl', 'trabel': 'ˈtɹæbəl', 'sohlid': 'ˈsoʊlɪd',
 'sobid': 'ˈsɑbɪd', 'finich': 'ˈfɪnɪtʃ', 'fanish': 'ˈfænɪʃ', 'lymit': 'ˈlaɪmɪt', 'linit': 'ˈlɪnɪt',
 'plainet': 'ˈpleɪnɪt', 'plamet': 'ˈplæmɪt', 'caibin': 'ˈkeɪbɪn', 'camin': 'ˈkæmɪn', 'coamet': 'ˈkoʊmɪt',
 'conet': 'ˈkɑnɪt', 'meetal': 'ˈmitəl', 'mepal': 'ˈmɛpəl', 'soanic': 'ˈsoʊnɪk', 'somic': 'ˈsɑmɪk',
 'tree': 'tɹi', 'bry': 'bɹaɪ', 'flee': 'fli', 'fry': 'fɹaɪ', 'dree': 'dɹi', 'gry': 'ɡɹaɪ', 'skee': 'ski', 'sly': 'slaɪ',
 'cree': 'kɹi', 'cly': 'klaɪ', 'shee': 'ʃi', 'chy': 'tʃaɪ', 'spee': 'spi', 'sty': 'staɪ', 'whee': 'wi', 'hy': 'haɪ',
 'happigh': 'ˈhæpaɪ', 'haffy': 'ˈhæfi', 'partigh': 'ˈpɑɹtaɪ', 'parky': 'ˈpɑɹki', 'armigh': 'ˈɑɹmaɪ', 'arny': 'ˈɑɹni',
 'plentigh': 'ˈplɛntaɪ', 'plenky': 'ˈplɛnki', 'twentigh': 'ˈtwɛntaɪ', 'twenly': 'ˈtwɛnli', 'heavigh': 'ˈhɛvaɪ',
 'heaby': 'ˈhɛbi', 'dirtigh': 'ˈdɝtaɪ', 'dirpy': 'ˈdɝpi', 'sunnigh': 'ˈsʌnaɪ', 'suppy': 'ˈsʌpi',
 'sixtigh': 'ˈsɪkstaɪ', 'sixly': 'ˈsɪksli', 'funnigh': 'ˈfʌnaɪ', 'fubby': 'ˈfʌbi', 'windigh': 'ˈwɪndaɪ',
 'wingy': 'ˈwɪŋi', 'fiftigh': 'ˈfɪftaɪ', 'fifky': 'ˈfɪfki',
}
# Runes: ([near, far], IPA of the rune). Open runes say their first part long (pru /pru/).
RUNES = {
 'prufeg': (['profeg', 'prumeg'], 'ˈpɹufɛɡ'), 'glachab': (['glechab', 'glapab'], 'ˈɡleɪtʃæb'),
 'smojod': (['smajod', 'smobod'], 'ˈsmoʊdʒɑd'), 'plirimp': (['plarimp', 'plilimp'], 'ˈplaɪɹɪmp'),
 'lichib': (['lochib', 'lipib'], 'ˈlaɪtʃɪb'), 'vidramp': (['vodramp', 'vibramp'], 'ˈvaɪdɹæmp'),
 'zumep': (['zimep', 'zunep'], 'ˈzumɛp'), 'frodib': (['fridib', 'fromib'], 'ˈfɹoʊdɪb'),
 'gly': (['glee', 'gry'], 'ɡlaɪ'), 'sny': (['snee', 'sty'], 'snaɪ'), 'bly': (['blee', 'bry'], 'blaɪ'),
 'smy': (['smee', 'swy'], 'smaɪ'),
}
RUNE_CHOICE_IPA = {
 'profeg': 'ˈpɹoʊfɛɡ', 'prumeg': 'ˈpɹumɛɡ', 'glechab': 'ˈɡlitʃæb', 'glapab': 'ˈɡleɪpæb', 'smajod': 'ˈsmeɪdʒɑd',
 'smobod': 'ˈsmoʊbɑd', 'plarimp': 'ˈpleɪɹɪmp', 'plilimp': 'ˈplaɪlɪmp', 'lochib': 'ˈloʊtʃɪb', 'lipib': 'ˈlaɪpɪb',
 'vodramp': 'ˈvoʊdɹæmp', 'vibramp': 'ˈvaɪbɹæmp', 'zimep': 'ˈzaɪmɛp', 'zunep': 'ˈzunɛp', 'fridib': 'ˈfɹaɪdɪb',
 'fromib': 'ˈfɹoʊmɪb', 'glee': 'ɡli', 'snee': 'sni', 'blee': 'bli', 'smee': 'smi', 'swy': 'swaɪ',
 'gry': 'ɡɹaɪ', 'sty': 'staɪ', 'bry': 'bɹaɪ',  # also tap choices of real words (dry, spy, try): one clip each
}
# Every syllable part, said alone. Open first parts long; a part ending in y says long e; other parts short.
SYL_IPA = {
 'mu': 'mju', 'sic': 'sɪk', 'hu': 'hju', 'man': 'mæn', 'o': 'oʊ', 'pen': 'pɛn', 'fi': 'faɪ', 'nal': 'næl',
 'lo': 'loʊ', 'cal': 'kæl', 'ba': 'beɪ', 'ro': 'ɹoʊ', 'bot': 'bɑt', 'ti': 'taɪ', 'ger': 'ɡɝ', 'pi': 'paɪ',
 'lot': 'lɑt', 'he': 'hi', 'ze': 'zi', 'fo': 'foʊ', 'cus': 'kʌs', 'stu': 'stu', 'dent': 'dɛnt', 'se': 'si',
 'cret': 'kɹɛt', 'pro': 'pɹoʊ', 'tect': 'tɛkt', 'de': 'di', 'fend': 'fɛnd', 'be': 'bi', 'gin': 'ɡɪn', 'bro': 'bɹoʊ',
 'ken': 'kɛn', 'bo': 'boʊ', 'nus': 'nʌs', 'mo': 'moʊ', 'ment': 'mɛnt', 'si': 'saɪ', 'lent': 'lɛnt', 'ra': 'ɹeɪ',
 'dar': 'dɑɹ', 'gli': 'ɡlaɪ', 'der': 'dɝ', 'gram': 'ɡɹæm', 'ny': 'ni', 'na': 'neɪ', 'vy': 'vi', 'du': 'du',
 'ty': 'ti', 'cra': 'kɹeɪ', 'zy': 'zi',
 'nev': 'nɛv', 'er': 'ɝ', 'sec': 'sɛk', 'ond': 'ɑnd', 'lev': 'lɛv', 'el': 'ɛl', 'sev': 'sɛv', 'en': 'ɛn',
 'riv': 'ɹɪv', 'vis': 'vɪz', 'it': 'ɪt', 'mod': 'mɑd', 'trav': 'tɹæv', 'sol': 'sɑl', 'id': 'ɪd', 'fin': 'fɪn',
 'ish': 'ɪʃ', 'lim': 'lɪm', 'plan': 'plæn', 'et': 'ɛt', 'cab': 'kæb', 'in': 'ɪn', 'com': 'kɑm', 'met': 'mɛt',
 'al': 'æl', 'son': 'sɑn', 'ic': 'ɪk',
 'hap': 'hæp', 'py': 'pi', 'par': 'pɑɹ', 'ar': 'ɑɹ', 'my': 'mi', 'plen': 'plɛn', 'twen': 'twɛn', 'hea': 'hɛ',
 'dir': 'dɝ', 'sun': 'sʌn', 'six': 'sɪks', 'fun': 'fʌn', 'win': 'wɪn', 'dy': 'di', 'fif': 'fɪf',
 'pru': 'pɹu', 'feg': 'fɛɡ', 'gla': 'ɡleɪ', 'chab': 'tʃæb', 'smo': 'smoʊ', 'jod': 'dʒɑd', 'pli': 'plaɪ',
 'rimp': 'ɹɪmp', 'li': 'laɪ', 'chib': 'tʃɪb', 'vi': 'vaɪ', 'dramp': 'dɹæmp', 'zu': 'zu', 'mep': 'mɛp',
 'fro': 'fɹoʊ', 'dib': 'dɪb',
}
# The ones already recorded for Skyport Docks with the same sound (S-288): no new clip.
SYL_RECORDED = {'pen', 'bot', 'der', 'in', 'com', 'met', 'hap', 'win'}
COGNATE = {'music', 'human', 'final', 'local', 'basic', 'robot', 'tiger', 'pilot', 'hero', 'zero', 'student',
           'secret', 'protect', 'defend', 'bonus', 'moment', 'silent', 'radar', 'program', 'second', 'visit', 'model',
           'solid', 'limit', 'planet', 'cabin', 'comet', 'metal', 'sonic'}
SYLLABLE = {'open', 'flex', 'y_e'}


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w6-l2'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w = pe['w']; opts, es, _, _ = WORDS[w]
        assert ''.join(pe['tiles']) == w and len(pe['tiles']) == 2, w
        pat = 'flex' if pe['pattern'] == 'vcv_flex' else pe['pattern']  # the game's key is flex
        e = dict(w=w, kind='real', pattern=pat, tiles=pe['tiles'], targetTileIdx=1, options=opts, es=es)
        if w in COGNATE: e['cognate'] = True
        if pe.get('vowelSound'): e['vowelSound'] = pe['vowelSound']
        real.append(e)
    for pe in me['runes']:
        w = pe['w']
        assert ''.join(pe['tiles']) == w and pe.get('noSpeak'), w
        runes.append(dict(w=w, kind='rune', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1,
                          options=RUNES[w][0], azureRef=w, noSpeak=True))
    pool = {e['w'] for e in real + runes}
    for e in real + runes:
        assert len(set(e['options'])) == 2 and e['w'] not in e['options'], e['w']
        for o in e['options']: assert o not in pool, (e['w'], o)
    assert len(real) == 64 and len(runes) == 12, (len(real), len(runes))
    assert set(WORDS) == {e['w'] for e in real}
    cnt = {}
    for e in real: cnt[e['pattern']] = cnt.get(e['pattern'], 0) + 1
    assert cnt == {'open': 28, 'flex': 16, 'y_i': 8, 'y_e': 12}, cnt
    for s in me['swapSets']:
        e = [x for x in real if x['w'] == s['w']][0]
        assert e['options'] == s['options'], (s['w'], e['options'], s['options'])
    for e in real: assert all(o in CHOICE_IPA for o in e['options']), e['w']
    for e in runes: assert all(o in RUNE_CHOICE_IPA for o in e['options']), e['w']
    return real, runes


def syl_parts(real, runes):
    out = {}
    for e in real + runes:
        if e['pattern'] in SYLLABLE or (e['kind'] == 'rune' and e['pattern'] == 'open'):
            for t in e['tiles']: out[t] = SYL_IPA[t]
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
    return '\n'.join(['export const W6_L2_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W6_L2_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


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
