"""words3_test.py SCRATCH: checks the words3 change on a scratch copy that holds the Studio's src, scripts and public/assets/audio.
Run after studio-code/W8-L5-words3/apply.py. Makes a stand-in words3 pack (35 card words of the Heart of the Rift, each a real clip cut out of
words2), then: the game's merge finds every key in its own file; one re-recorded key wins from words3; a missing words3 is skipped;
npm run check:audio reports no new problem; and it refuses an append to words2, a key in two packs and a missing pack."""
import json, os, re, subprocess, sys, shutil, tempfile
S = os.path.abspath(sys.argv[1]); A = f'{S}/public/assets/audio'; ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
KEYS = 'aimed alive asleep began blinked boots break champion champions clouds counts crossed dragon drowned famous fights glowed hummed hums inland jagged lands learn morning picked rifts runners slept story stroll sunk switched tonight towns watched'.split()
R = 24000; ok = bad = 0
def t(name, v):
    global ok, bad; ok += bool(v); bad += (not v); print('ok  ' if v else 'FAIL', name)
def audio():
    r = subprocess.run(['node', 'scripts/check-audio.mjs'], cwd=S, capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
fails = lambda o: {l for l in o.split('\n') if l.startswith('FAIL')}
def merged(dirs):
    js = "import {mergeWordPacks,WORD_PACKS} from '%s/src/lib/audio.ts';import fs from 'fs';const m=(d)=>{try{return JSON.parse(fs.readFileSync('%s/'+d+'/manifest.json','utf8'))}catch{return null}};const o=mergeWordPacks(m(WORD_PACKS[0]),WORD_PACKS.slice(1).map((d)=>({dir:d,manifest:%s.includes(d)?m(d):null})));console.log(JSON.stringify({p:WORD_PACKS,en:o.en}));" % (S, A, json.dumps(dirs))
    f = f'{S}/_m.mts'; open(f, 'w').write(js); r = subprocess.run([f'{S}/node_modules/.bin/tsx', f], capture_output=True, text=True); os.remove(f); return json.loads(r.stdout.strip().split('\n')[-1])
m2 = json.load(open(f'{A}/words2/manifest.json')); pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{A}/words2/sprite.mp3', '-f', 's16le', '-ac', '1', '-ar', str(R), 'pipe:1'], capture_output=True, check=True).stdout
src = [v for k, v in m2['en'].items() if isinstance(v, list) and ':' not in k and ' ' not in k][:len(KEYS) * 3:3]; gap = b'\0\0' * int(.3 * R); out = bytearray(gap); man = {}
for k, (s, d) in zip(KEYS, [v[:2] for v in src]):
    a, b = round(s * R) * 2, round((s + d) * R) * 2; man[k] = [round(len(out) / 2 / R, 4), round((b - a) / 2 / R, 4)]; out += pcm[a:b] + gap
_, before = audio()          # words3 is not there yet: the check must say so
t('check:audio names a missing words3', any('words3' in f and 'missing' in f for f in fails(before)))
os.makedirs(f'{A}/words3', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', '-', '-ar', '24000', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '64k', f'{A}/words3/sprite.mp3'], input=bytes(out), check=True)
w3 = {'sprite': '/assets/audio/words3/sprite.mp3', 'en': man, 'es': {}}; save = lambda m: json.dump(m, open(f'{A}/words3/manifest.json', 'w'), separators=(',', ':')); save(w3)
_, now = audio(); print([l for l in now.split('\n') if 'sprite.mp3:' in l and '"en"' in l])
new = fails(now) - fails(before) ; real = [f for f in new if not re.search(r'extra key not in docs/word-ipa', f)]
t('check:audio: words2 closed and unchanged, words3 has the right layout, no new problem but keys not yet in word-ipa.json', 'words2/sprite.mp3: ' in now and 'closed' in now.split('words2/sprite.mp3: ')[1].split('\n')[0] and not [f for f in real if 'words3' in f or 'words2' in f] ); print('   other new lines:', real[:5])
g = merged(['words2', 'words3']); t('the game lists three packs', g['p'] == ['words', 'words2', 'words3'])
t('every new key plays from words3', all(g['en'][k][2].endswith('words3/sprite.mp3') for k in KEYS)); t('words2 keys keep words2', g['en']['subtotal'][2].endswith('words2/sprite.mp3')); t('words keys keep words', isinstance(g['en']['cab'], (str, list)) and 'words2' not in str(g['en']['cab']) and 'words3' not in str(g['en']['cab']))
save({**w3, 'en': {**man, 'subtotal': man['aimed']}}); t('a clip recorded again wins from words3', merged(['words2', 'words3'])['en']['subtotal'][2].endswith('words3/sprite.mp3')); t('check:audio refuses a key in two packs', any('in both words2 and words3' in f for f in fails(audio()[1]))); save(w3)
g = merged(['words2']); t('with words3 missing, older words still play and the new ones are quiet', 'subtotal' in g['en'] and 'dragon' not in g['en'])
raw = open(f'{A}/words2/sprite.mp3', 'rb').read(); open(f'{A}/words2/sprite.mp3', 'wb').write(raw + raw[-192:]); t('check:audio refuses an append to words2', any('words2/sprite.mp3 is closed' in f for f in fails(audio()[1]))); open(f'{A}/words2/sprite.mp3', 'wb').write(raw)
print(ok, 'of', ok + bad, 'pass; words3 stand-in', os.path.getsize(f'{A}/words3/sprite.mp3'), 'bytes'); sys.exit(bad > 0)
