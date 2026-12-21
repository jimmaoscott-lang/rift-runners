"""W6-L4 Storm Gantry word list (Claude, Dec 20, stage 2, prompt S-327). Locks multi3 (long words of three or four
parts) and v_v (two vowels that split). Pool from docs/word-plan.json (level w6-l4): 64 real words, 12 runes (all
tap only). telescope replaces asteroid and thunderstorm replaces disaster at stage 2 (the part "as" said alone is caught by
the classroom-safe check). Dec 21 (S-355): the rune crundofesp replaces cruntifesp and the choice onergy
replaces anergy (the voice could not say either). Tiles: the plan's parts, with the first split mark before tile 1 (targetTileIdx 1) and one before every
later part (S-326). Tap choices are sound buttons (the spelling is only the clip's key). docs/DESIGN.md section 30:
  long word: near = a vowel changed in one part (the strong part where it can be), far = a consonant changed at a
    split (fantastic -> fantostic, fanpastic);
  two vowels that split: near = the pair read as a team or a vowel dropped (quiet -> quite, lion -> lin), far = a
    consonant changed (lion -> fion);
  the four Spanish swap sets come from the word plan (establish: sh and ch; benefit, video, violin: b and v).
  The Skyport Docks and Cloud Deck rules still hold: no choice that changes only a relaxed vowel, no voicing-only
  change (t and d, p and b, k and g), no short i and short e pair before m or n.
Runes: near = first vowel changed (or a vowel dropped for two vowels), far = a consonant changed.
Clips: every word, rune and choice; every part that has no syl: clip yet. Parts are said as spelled (an open part
long: gi /dʒaɪ/, a part that ends in y long e: my /mi/), except the soft and "ee" parts in S-326's PART_SOUNDS
(syl:i_soft and the rest), said the way they sound in the word.
Run:  python3 -I tools/studio-tests/w6l4_list.py [--ts OUT.ts] [--gloss OUT.ts] [--ipa OUT.json] [--words OUT.txt]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# word: ([near, far], Spanish, English meaning, IPA of the word)
WORDS = {
 # long words, closed and r parts (18)
 'fantastic': (['fantostic', 'fanpastic'], 'fantástico', 'Very, very good.', 'fænˈtæstɪk'),
 'magnetic': (['magnatic', 'magmetic'], 'magnético', 'Pulls iron toward it, like a magnet.', 'mæɡˈnɛtɪk'),
 'electric': (['elactric', 'elecpric'], 'eléctrico', 'Runs on power from a wire or a battery.', 'ɪˈlɛktɹɪk'),
 'intercept': (['intercipt', 'interfept'], 'interceptar', 'To stop something on its way.', 'ˌɪntɚˈsɛpt'),
 'interrupt': (['interrapt', 'interlupt'], 'interrumpir', 'To break in while someone is talking or working.', 'ˌɪntəˈɹʌpt'),
 'internet': (['anternet', 'intermet'], 'internet', 'The network that links computers around the world.', 'ˈɪntɚnɛt'),
 'thunderstorm': (['thunderstarm', 'thunberstorm'], 'tormenta eléctrica', 'A storm with thunder and lightning.', 'ˈθʌndɚstɔɹm'),
 'establish': (['establich', 'ostablish'], 'establecer', 'To set up or start something that lasts.', 'ɪˈstæblɪʃ'),
 'different': (['dafferent', 'dillerent'], 'diferente', 'Not the same.', 'ˈdɪfɚənt'),
 'difficult': (['dafficult', 'diffipult'], 'difícil', 'Hard to do.', 'ˈdɪfɪkəlt'),
 'important': (['impartant', 'imfortant'], 'importante', 'It matters a lot.', 'ɪmˈpɔɹtənt'),
 'understand': (['understond', 'underspand'], 'entender', 'To know what something means.', 'ˌʌndɚˈstænd'),
 'underground': (['undergrund', 'underbround'], 'subterráneo', 'Below the ground.', 'ˈʌndɚɡɹaʊnd'),
 'remember': (['remamber', 'renember'], 'recordar', 'To keep in mind; not forget.', 'ɹɪˈmɛmbɚ'),
 'propeller': (['propaller', 'proteller'], 'hélice', 'Spinning blades that push a ship or a plane.', 'pɹəˈpɛlɚ'),
 'afternoon': (['afternoan', 'aftermoon'], 'tarde', 'The time from noon to evening.', 'ˌæftɚˈnun'),
 'telescope': (['talescope', 'telestope'], 'telescopio', 'A tube with lenses that makes far things look close.', 'ˈtɛləskoʊp'),
 'helicopter': (['helicapter', 'helitopter'], 'helicóptero', 'A craft that flies with blades spinning on top.', 'ˈhɛlɪkɑptɚ'),
 # long words with an open part (17)
 'gigantic': (['gigontic', 'gibantic'], 'gigantesco', 'Very, very big.', 'dʒaɪˈɡæntɪk'),
 'robotic': (['robatic', 'rogotic'], 'robótico', 'Like a robot; run by machine.', 'ɹoʊˈbɑtɪk'),
 'volcano': (['volcono', 'volpano'], 'volcán', 'A mountain that can blow out hot rock and fire.', 'vɑlˈkeɪnoʊ'),
 'tornado': (['tornodo', 'tormado'], 'tornado', 'A storm of wind that spins very fast.', 'tɔɹˈneɪdoʊ'),
 'skyscraper': (['skyscroper', 'skyscrater'], 'rascacielos', 'A very tall building.', 'ˈskaɪskɹeɪpɚ'),
 'overload': (['overlood', 'overnoad'], 'sobrecarga', 'Too much for a machine to hold.', 'ˈoʊvɚloʊd'),
 'overhead': (['overhid', 'overfead'], 'por encima', 'Up above your head.', 'ˌoʊvɚˈhɛd'),
 'animal': (['onimal', 'anigal'], 'animal', 'A living thing that can move, like a dog or a bird.', 'ˈænɪməl'),
 'enemy': (['anemy', 'enely'], 'enemigo', 'Someone who fights against you.', 'ˈɛnəmi'),
 'family': (['fomily', 'fasily'], 'familia', 'The people you are related to.', 'ˈfæmɪli'),
 'energy': (['onergy', 'enerby'], 'energía', 'The power to move or to work.', 'ˈɛnɚdʒi'),
 'president': (['prasident', 'presibent'], 'presidente', 'The leader of a country or a club.', 'ˈpɹɛzɪdənt'),
 'document': (['dacument', 'dopument'], 'documento', 'A paper or a file with facts on it.', 'ˈdɑkjəmənt'),
 'benefit': (['venefit', 'bonefit'], 'beneficio', 'Something good you get.', 'ˈbɛnəfɪt'),
 'capital': (['copital', 'casital'], 'capital', 'The main city of a country or a state.', 'ˈkæpɪtəl'),
 'hospital': (['haspital', 'hosfital'], 'hospital', 'A place where sick people get help.', 'ˈhɑspɪtəl'),
 'generate': (['generote', 'gemerate'], 'generar', 'To make or produce, like power.', 'ˈdʒɛnəɹeɪt'),
 # long words that end in silent e, a team or r (7), and with consonant-le (1)
 'satellite': (['sotellite', 'sabellite'], 'satélite', 'A machine that circles the earth in space.', 'ˈsætəlaɪt'),
 'altitude': (['oltitude', 'alkitude'], 'altitud', 'How high up something is.', 'ˈæltɪtud'),
 'hurricane': (['harricane', 'hurlicane'], 'huracán', 'A huge storm with strong winds and rain.', 'ˈhɝɪkeɪn'),
 'navigate': (['novigate', 'naligate'], 'navegar', 'To find the way and steer.', 'ˈnævɪɡeɪt'),
 'calculate': (['colculate', 'calpulate'], 'calcular', 'To work out with numbers.', 'ˈkælkjəleɪt'),
 'engineer': (['enginair', 'engimeer'], 'ingeniero', 'A person who plans and builds machines.', 'ˌɛndʒəˈnɪɹ'),
 'volunteer': (['voluntair', 'volunpeer'], 'voluntario', 'A person who offers to help.', 'ˌvɑlənˈtɪɹ'),
 'example': (['exomple', 'examkle'], 'ejemplo', 'One thing that shows what the rest are like.', 'ɪɡˈzæmpəl'),
 # two vowels that split, two parts (14)
 'lion': (['lin', 'fion'], 'león', 'A big wild cat with a mane.', 'ˈlaɪən'),
 'diet': (['dite', 'liet'], 'dieta', 'The food you eat each day.', 'ˈdaɪət'),
 'quiet': (['quite', 'quiek'], 'silencioso', 'With little or no sound.', 'ˈkwaɪət'),
 'giant': (['gint', 'giast'], 'gigante', 'Very big; or a very big person.', 'ˈdʒaɪənt'),
 'poem': (['poom', 'poen'], 'poema', 'Words written in lines, often with a beat.', 'ˈpoʊəm'),
 'poet': (['poot', 'poek'], 'poeta', 'A person who writes poems.', 'ˈpoʊət'),
 'cruel': (['crel', 'cruen'], 'cruel', 'Mean; likes to hurt.', 'ˈkɹuəl'),
 'fuel': (['fel', 'fuet'], 'combustible', 'What an engine burns to run, like gas.', 'ˈfjuəl'),
 'duel': (['del', 'duem'], 'duelo', 'A fight between two people.', 'ˈduəl'),
 'neon': (['nen', 'neot'], 'neón', 'A gas that glows in bright signs.', 'ˈniɑn'),
 'riot': (['rot', 'riok'], 'disturbio', 'A wild, angry crowd out of control.', 'ˈɹaɪət'),
 'ruin': (['roon', 'ruim'], 'ruina o arruinar', 'To wreck; or what is left of a wrecked building.', 'ˈɹuɪn'),
 'fluid': (['flude', 'fluip'], 'fluido', 'Something that flows, like water.', 'ˈfluɪd'),
 'react': (['rect', 'reapt'], 'reaccionar', 'To act back when something happens.', 'ɹiˈækt'),
 # two vowels that split inside a long word (7)
 'video': (['bideo', 'vadeo'], 'video', 'Moving pictures on a screen.', 'ˈvɪdioʊ'),
 'idea': (['idoa', 'ibea'], 'idea', 'A thought or a plan.', 'aɪˈdiə'),
 'violin': (['biolin', 'vaolin'], 'violín', 'A small music maker with strings, played with a bow.', 'ˌvaɪəˈlɪn'),
 'pioneer': (['pionair', 'piomeer'], 'pionero', 'One of the first people to go somewhere or do something.', 'ˌpaɪəˈnɪɹ'),
 'radio': (['rodio', 'rabio'], 'radio', 'A machine that plays sound sent through the air.', 'ˈɹeɪdioʊ'),
 'studio': (['stadio', 'stubio'], 'estudio', 'A room where art, music or shows are made.', 'ˈstudioʊ'),
 'audio': (['oidio', 'aubio'], 'audio', 'Sound that is recorded or played.', 'ˈɔdioʊ'),
}
CHOICE_IPA = {
 'fantostic': 'fænˈtɑstɪk', 'fanpastic': 'fænˈpæstɪk', 'magnatic': 'mæɡˈnætɪk', 'magmetic': 'mæɡˈmɛtɪk',
 'elactric': 'ɪˈlæktɹɪk', 'elecpric': 'ɪˈlɛkpɹɪk', 'intercipt': 'ˌɪntɚˈsɪpt', 'interfept': 'ˌɪntɚˈfɛpt',
 'interrapt': 'ˌɪntəˈɹæpt', 'interlupt': 'ˌɪntəˈlʌpt', 'anternet': 'ˈæntɚnɛt', 'intermet': 'ˈɪntɚmɛt',
 'thunderstarm': 'ˈθʌndɚstɑɹm', 'thunberstorm': 'ˈθʌnbɚstɔɹm', 'establich': 'ɪˈstæblɪtʃ', 'ostablish': 'ɑˈstæblɪʃ',
 'dafferent': 'ˈdæfɚənt', 'dillerent': 'ˈdɪlɚənt', 'dafficult': 'ˈdæfɪkəlt', 'diffipult': 'ˈdɪfɪpəlt',
 'impartant': 'ɪmˈpɑɹtənt', 'imfortant': 'ɪmˈfɔɹtənt', 'understond': 'ˌʌndɚˈstɑnd', 'underspand': 'ˌʌndɚˈspænd',
 'undergrund': 'ˈʌndɚɡɹʌnd', 'underbround': 'ˈʌndɚbɹaʊnd', 'remamber': 'ɹɪˈmæmbɚ', 'renember': 'ɹɪˈnɛmbɚ',
 'propaller': 'pɹəˈpælɚ', 'proteller': 'pɹəˈtɛlɚ', 'afternoan': 'ˌæftɚˈnoʊn', 'aftermoon': 'ˌæftɚˈmun',
 'talescope': 'ˈtæləskoʊp', 'telestope': 'ˈtɛləstoʊp', 'helicapter': 'ˈhɛlɪkæptɚ', 'helitopter': 'ˈhɛlɪtɑptɚ',
 'gigontic': 'dʒaɪˈɡɑntɪk', 'gibantic': 'dʒaɪˈbæntɪk', 'robatic': 'ɹoʊˈbætɪk', 'rogotic': 'ɹoʊˈɡɑtɪk',
 'volcono': 'vɑlˈkoʊnoʊ', 'volpano': 'vɑlˈpeɪnoʊ', 'tornodo': 'tɔɹˈnoʊdoʊ', 'tormado': 'tɔɹˈmeɪdoʊ',
 'skyscroper': 'ˈskaɪskɹoʊpɚ', 'skyscrater': 'ˈskaɪskɹeɪtɚ', 'overlood': 'ˈoʊvɚlud', 'overnoad': 'ˈoʊvɚnoʊd',
 'overhid': 'ˌoʊvɚˈhɪd', 'overfead': 'ˌoʊvɚˈfɛd', 'onimal': 'ˈɑnɪməl', 'anigal': 'ˈænɪɡəl',
 'anemy': 'ˈænəmi', 'enely': 'ˈɛnəli', 'fomily': 'ˈfɑmɪli', 'fasily': 'ˈfæsɪli', 'onergy': 'ˈɑnɚdʒi',
 'enerby': 'ˈɛnɚbi', 'prasident': 'ˈpɹæzɪdənt', 'presibent': 'ˈpɹɛzɪbənt', 'dacument': 'ˈdækjəmənt',
 'dopument': 'ˈdɑpjəmənt', 'venefit': 'ˈvɛnəfɪt', 'bonefit': 'ˈbɑnəfɪt', 'copital': 'ˈkɑpɪtəl',
 'casital': 'ˈkæsɪtəl', 'haspital': 'ˈhæspɪtəl', 'hosfital': 'ˈhɑsfɪtəl', 'generote': 'ˈdʒɛnəɹoʊt',
 'gemerate': 'ˈdʒɛməɹeɪt', 'sotellite': 'ˈsɑtəlaɪt', 'sabellite': 'ˈsæbəlaɪt', 'oltitude': 'ˈɑltɪtud',
 'alkitude': 'ˈælkɪtud', 'harricane': 'ˈhæɹɪkeɪn', 'hurlicane': 'ˈhɝlɪkeɪn', 'novigate': 'ˈnɑvɪɡeɪt',
 'naligate': 'ˈnælɪɡeɪt', 'colculate': 'ˈkɑlkjəleɪt', 'calpulate': 'ˈkælpjəleɪt', 'enginair': 'ˌɛndʒəˈnɛɹ',
 'engimeer': 'ˌɛndʒəˈmɪɹ', 'voluntair': 'ˌvɑlənˈtɛɹ', 'volunpeer': 'ˌvɑlənˈpɪɹ', 'exomple': 'ɪɡˈzɑmpəl',
 'examkle': 'ɪɡˈzæmkəl',
 'lin': 'lɪn', 'fion': 'ˈfaɪən', 'dite': 'daɪt', 'liet': 'ˈlaɪət', 'quite': 'kwaɪt', 'quiek': 'ˈkwaɪək',
 'gint': 'dʒɪnt', 'giast': 'ˈdʒaɪəst', 'poom': 'pum', 'poen': 'ˈpoʊən', 'poot': 'put', 'poek': 'ˈpoʊək',
 'crel': 'kɹɛl', 'cruen': 'ˈkɹuən', 'fel': 'fɛl', 'fuet': 'ˈfjuət', 'del': 'dɛl', 'duem': 'ˈduəm',
 'nen': 'nɛn', 'neot': 'ˈniɑt', 'rot': 'ɹɑt', 'riok': 'ˈɹaɪək', 'roon': 'ɹun', 'ruim': 'ˈɹuɪm',
 'flude': 'flud', 'fluip': 'ˈfluɪp', 'rect': 'ɹɛkt', 'reapt': 'ɹiˈæpt',
 'bideo': 'ˈbɪdioʊ', 'vadeo': 'ˈvædioʊ', 'idoa': 'aɪˈdoʊə', 'ibea': 'aɪˈbiə', 'biolin': 'ˌbaɪəˈlɪn',
 'vaolin': 'ˌveɪəˈlɪn', 'pionair': 'ˌpaɪəˈnɛɹ', 'piomeer': 'ˌpaɪəˈmɪɹ', 'rodio': 'ˈɹoʊdioʊ', 'rabio': 'ˈɹeɪbioʊ',
 'stadio': 'ˈsteɪdioʊ', 'stubio': 'ˈstubioʊ', 'oidio': 'ˈɔɪdioʊ', 'aubio': 'ˈɔbioʊ',
}
# Runes: ([near, far], IPA of the rune). An open part says its long vowel (fa /feɪ/).
RUNES = {
 'blinfatep': (['blanfatep', 'blinpatep'], 'ˈblɪnfeɪtɛp'), 'mostivun': (['mastivun', 'mospivun'], 'ˈmɑstaɪvʌn'),
 'fradmulesh': (['fredmulesh', 'fradnulesh'], 'ˈfɹædmjulɛʃ'), 'zinkodeb': (['zankodeb', 'zintodeb'], 'ˈzɪnkoʊdɛb'),
 'trelbazom': (['trolbazom', 'trelfazom'], 'ˈtɹɛlbeɪzɑm'), 'crundofesp': (['crandofesp', 'crunlofesp'], 'ˈkɹʌndoʊfɛsp'),
 'skentivap': (['skantivap', 'skenlivap'], 'ˈskɛntaɪvæp'), 'plomperist': (['plamperist', 'plomkerist'], 'ˈplɑmpiɹɪst'),
 'voem': (['vom', 'voen'], 'ˈvoʊəm'), 'fliad': (['flid', 'fliab'], 'ˈflaɪæd'), 'griom': (['grom', 'griop'], 'ˈɡɹaɪɑm'),
 'druen': (['dren', 'druet'], 'ˈdɹuɛn'),
}
RUNE_CHOICE_IPA = {
 'blanfatep': 'ˈblænfeɪtɛp', 'blinpatep': 'ˈblɪnpeɪtɛp', 'mastivun': 'ˈmæstaɪvʌn', 'mospivun': 'ˈmɑspaɪvʌn',
 'fredmulesh': 'ˈfɹɛdmjulɛʃ', 'fradnulesh': 'ˈfɹædnulɛʃ', 'zankodeb': 'ˈzænkoʊdɛb', 'zintodeb': 'ˈzɪntoʊdɛb',
 'trolbazom': 'ˈtɹɑlbeɪzɑm', 'trelfazom': 'ˈtɹɛlfeɪzɑm', 'crandofesp': 'ˈkɹændoʊfɛsp', 'crunlofesp': 'ˈkɹʌnloʊfɛsp',
 'skantivap': 'ˈskæntaɪvæp', 'skenlivap': 'ˈskɛnlaɪvæp', 'plamperist': 'ˈplæmpiɹɪst', 'plomkerist': 'ˈplɑmkiɹɪst',
 'vom': 'vɑm', 'voen': 'ˈvoʊən', 'flid': 'flɪd', 'fliab': 'ˈflaɪæb', 'grom': 'ɡɹɑm', 'griop': 'ˈɡɹaɪɑp',
 'dren': 'dɹɛn', 'druet': 'ˈdɹuɛt',
}
# Every syllable part, said alone: as spelled (open part long, closed part short, a part that ends in y long e).
SYL_IPA = {
 'fan': 'fæn', 'tas': 'tæs', 'tic': 'tɪk', 'gi': 'dʒaɪ', 'gan': 'ɡæn', 'mag': 'mæɡ', 'net': 'nɛt', 'ic': 'ɪk',
 'e': 'i', 'lec': 'lɛk', 'tric': 'tɹɪk', 'ro': 'ɹoʊ', 'bot': 'bɑt', 'in': 'ɪn', 'ter': 'tɝ', 'cept': 'sɛpt',
 're': 'ɹi', 'mem': 'mɛm', 'ber': 'bɝ', 'gen': 'dʒɛn', 'er': 'ɝ', 'ate': 'eɪt', 'rupt': 'ɹʌpt', 'cap': 'kæp',
 'i': 'aɪ', 'tal': 'tæl', 'hel': 'hɛl', 'cop': 'kɑp', 'pro': 'pɹoʊ', 'pel': 'pɛl', 'ler': 'lɝ', 'sky': 'skaɪ',
 'scra': 'skɹeɪ', 'per': 'pɝ', 'sat': 'sæt', 'el': 'ɛl', 'lite': 'laɪt', 'tel': 'tɛl', 'scope': 'skoʊp', 'thun': 'θʌn', 'storm': 'stɔɹm', 'al': 'æl',
 'ti': 'taɪ', 'tude': 'tud', 'hur': 'hɝ', 'ri': 'ɹaɪ', 'cane': 'keɪn', 'tor': 'tɔɹ', 'na': 'neɪ', 'do': 'doʊ',
 'vol': 'vɑl', 'ca': 'keɪ', 'no': 'noʊ', 'un': 'ʌn', 'der': 'dɝ', 'stand': 'stænd', 'ground': 'ɡɹaʊnd',
 'o': 'oʊ', 'ver': 'vɝ', 'load': 'loʊd', 'head': 'hɛd', 'af': 'æf', 'noon': 'nun', 'an': 'æn', 'mal': 'mæl',
 'en': 'ɛn', 'my': 'mi', 'fam': 'fæm', 'ly': 'li', 'gy': 'dʒi', 'dif': 'dɪf', 'fer': 'fɝ', 'ent': 'ɛnt',
 'fi': 'faɪ', 'cult': 'kʌlt', 'im': 'ɪm', 'por': 'pɔɹ', 'tant': 'tænt', 'pres': 'pɹɛs', 'dent': 'dɛnt',
 'doc': 'dɑk', 'ment': 'mɛnt', 'ben': 'bɛn', 'fit': 'fɪt', 'es': 'ɛs', 'tab': 'tæb', 'lish': 'lɪʃ',
 'ex': 'ɛks', 'am': 'æm', 'ple': 'pəl', 'hos': 'hɑs', 'pit': 'pɪt', 'nav': 'næv', 'gate': 'ɡeɪt', 'cal': 'kæl',
 'cu': 'kju', 'late': 'leɪt', 'neer': 'nɪɹ', 'teer': 'tɪɹ', 'li': 'laɪ', 'on': 'ɑn', 'di': 'daɪ',
 'et': 'ɛt', 'qui': 'kwaɪ', 'ant': 'ænt', 'po': 'poʊ', 'em': 'ɛm', 'cru': 'kɹu', 'fu': 'fju', 'du': 'du',
 'ne': 'ni', 'ot': 'ɑt', 'ru': 'ɹu', 'flu': 'flu', 'id': 'ɪd', 'act': 'ækt', 'vid': 'vɪd', 'de': 'di',
 'vi': 'vaɪ', 'lin': 'lɪn', 'pi': 'paɪ', 'ra': 'ɹeɪ', 'stu': 'stu', 'au': 'ɔ',
 'blin': 'blɪn', 'fa': 'feɪ', 'tep': 'tɛp', 'mos': 'mɑs', 'vun': 'vʌn', 'frad': 'fɹæd', 'mu': 'mju', 'lesh': 'lɛʃ',
 'zin': 'zɪn', 'ko': 'koʊ', 'deb': 'dɛb', 'trel': 'tɹɛl', 'ba': 'beɪ', 'zom': 'zɑm', 'crun': 'kɹʌn', 'fesp': 'fɛsp',
 'sken': 'skɛn', 'vap': 'væp', 'plom': 'plɑm', 'pe': 'pi', 'rist': 'ɹɪst', 'vo': 'voʊ', 'fli': 'flaɪ', 'ad': 'æd',
 'gri': 'ɡɹaɪ', 'om': 'ɑm', 'dru': 'dɹu',
}
# The parts said as in the word (S-326 PART_SOUNDS), each its own clip.
SOFT_IPA = {'i_soft': 'ɪ', 'e_soft': 'ə', 'u_soft': 'jə', 'o_soft': 'ə', 'a_soft': 'ə', 'di_ee': 'di'}
PART_SOUNDS = {
 'animal': {1: 'i_soft'}, 'capital': {1: 'i_soft'}, 'family': {1: 'i_soft'}, 'president': {1: 'i_soft'},
 'navigate': {1: 'i_soft'}, 'helicopter': {1: 'i_soft'}, 'enemy': {1: 'e_soft'}, 'benefit': {1: 'e_soft'},
 'telescope': {1: 'e_soft'},
 'document': {1: 'u_soft'}, 'violin': {1: 'o_soft'}, 'pioneer': {1: 'o_soft'}, 'idea': {2: 'a_soft'},
 'radio': {1: 'di_ee'}, 'studio': {1: 'di_ee'}, 'audio': {1: 'di_ee'},
}
COGNATE = {'fantastic', 'gigantic', 'magnetic', 'electric', 'robotic', 'intercept', 'generate', 'interrupt',
           'capital', 'helicopter', 'satellite', 'telescope', 'altitude', 'hurricane', 'tornado', 'volcano', 'animal',
           'enemy', 'family', 'energy', 'different', 'difficult', 'important', 'president', 'document', 'benefit',
           'establish', 'example', 'hospital', 'navigate', 'calculate', 'engineer', 'volunteer', 'internet',
           'lion', 'diet', 'quiet', 'giant', 'poem', 'poet', 'cruel', 'neon', 'ruin', 'fluid', 'react',
           'video', 'idea', 'violin', 'pioneer', 'radio', 'studio', 'audio'}
SYLLABLE = {'multi3', 'v_v'}


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w6-l4'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w = pe['w']; opts, es, _, _ = WORDS[w]
        assert ''.join(pe['tiles']) == w and len(pe['tiles']) in (2, 3, 4), w
        assert bool(pe.get('cognate')) == (w in COGNATE), w
        e = dict(w=w, kind='real', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1, options=opts, es=es)
        if w in COGNATE: e['cognate'] = True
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
    assert cnt == {'multi3': 50, 'v_v': 14}, cnt
    for s in me['swapSets']:
        e = [x for x in real if x['w'] == s['w']][0]
        assert e['options'] == s['options'], (s['w'], e['options'], s['options'])
    assert set(CHOICE_IPA) == {o for e in real for o in e['options']}, set(CHOICE_IPA) ^ {o for e in real for o in e['options']}
    assert set(RUNE_CHOICE_IPA) == {o for e in runes for o in e['options']}
    for w, m in PART_SOUNDS.items():
        assert w in WORDS and all(0 < i < len([e for e in real if e['w'] == w][0]['tiles']) for i in m), w
    return real, runes


def syl_parts(real, runes):
    out = {}
    for e in real + runes:
        soft = PART_SOUNDS.get(e['w'], {})
        for i, t in enumerate(e['tiles']):
            if i in soft: out[soft[i]] = SOFT_IPA[soft[i]]
            else: out[t] = SYL_IPA[t]
    assert set(out) == set(SYL_IPA) | set(SOFT_IPA), (set(SYL_IPA) | set(SOFT_IPA)) ^ set(out)
    return out


def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def row(e):
    p = ['w: %s' % q(e['w']), "kind: '%s'" % e['kind'], "pattern: '%s'" % e['pattern'],
         'tiles: [%s]' % ', '.join(q(t) for t in e['tiles']), 'targetTileIdx: %d' % e['targetTileIdx'],
         'options: [%s]' % ', '.join(q(t) for t in e['options'])]
    if 'es' in e: p.append('es: %s' % q(e['es']))
    if e.get('cognate'): p.append('cognate: true')
    if 'azureRef' in e: p.append('azureRef: %s' % q(e['azureRef']))
    if e.get('noSpeak'): p.append('noSpeak: true')
    return '  { ' + ', '.join(p) + ' },'


def ts(real, runes):
    return '\n'.join(['export const W6_L4_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W6_L4_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[1]), q(v[2])) for w, v in WORDS.items())


def recorded():
    """syl: clips already in docs/word-ipa.json. A part recorded with another sound is an error."""
    have = {k[4:]: v for k, v in json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8')).items() if k.startswith('syl:')}
    return have


def ipa(real, runes):
    syl = syl_parts(real, runes)
    have = recorded()
    clash = {k: (v, have[k]) for k, v in syl.items() if k in have and have[k] != v}
    assert not clash, clash
    new_syl = {k: v for k, v in syl.items() if k not in have}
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
    out('--ts', ts(real, runes))
    out('--gloss', gloss() + '\n')
    out('--words', ' '.join(sorted({w for e in real + runes for w in [e['w'], *e['options']]})))
    i = ipa(real, runes)
    out('--ipa', json.dumps(i, ensure_ascii=False, indent=1) + '\n')
    print(len(real), 'words,', len(runes), 'runes,', len(i['syl']), 'new syl clips,', len(i['choices']), 'choices,',
          len(i['runeChoices']), 'rune choices ok')
