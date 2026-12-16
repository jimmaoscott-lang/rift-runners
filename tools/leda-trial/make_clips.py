"""Leda voice trial (Dec 15, 2026): asks Google's Gemini speech model for word clips in the stock voice Leda.
Usage: python3 make_clips.py OUT_DIR [MODEL]
The API key is never in this file or the repo: the session's network proxy adds it to the request.
Status Dec 15: NOT yet run in this form. The first try used Google's OpenAI-style entry point, which made the audio
and did not return it. This form needs the key saved as a network secret for generativelanguage.googleapis.com with the
header x-goog-api-key (environment settings). Free tier measured: 3 requests a minute for this model.
Output: one WAV per clip, plus trial.json with the length and loudness of each."""
import base64, json, os, subprocess, sys, time, urllib.request
OUT = sys.argv[1]; MODEL = sys.argv[2] if len(sys.argv) > 2 else 'gemini-2.5-flash-preview-tts'
URL = 'https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent' % MODEL
# (file name, what the voice is asked to say)
CLIPS = [
    ('farm', 'Say only this one word, clearly, in a calm teaching voice: farm'),
    ('her', 'Say only this one word, clearly, in a calm teaching voice: her'),
    ('bird', 'Say only this one word, clearly, in a calm teaching voice: bird'),
    ('squirm', 'Say only this one word, clearly, in a calm teaching voice: squirm'),
    ('tarm', 'Say only this one made-up word, clearly, in a calm teaching voice. It rhymes with farm: tarm'),
    ('crurch', 'Say only this one made-up word, clearly, in a calm teaching voice. It rhymes with church: crurch'),
    ('rule.er.v1', 'Say in a calm teaching voice: When r comes after e, the two letters make one sound: er, like in her. er, ir and ur all say the same sound.'),
]
os.makedirs(OUT, exist_ok=True); rep = {}
for name, text in CLIPS:
    body = json.dumps({'contents': [{'parts': [{'text': text}]}], 'generationConfig': {'responseModalities': ['AUDIO'],
        'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': 'Leda'}}}}}).encode()
    # The key header is filled in by the proxy; the placeholder below is never a real key.
    req = urllib.request.Request(URL, body, {'Content-Type': 'application/json', 'x-goog-api-key': 'proxy-injected'})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        rep[name] = {'error': e.code, 'msg': e.read().decode()[:300]}; print(name, rep[name]); continue
    parts = d['candidates'][0]['content']['parts']
    raw = base64.b64decode(next((x['inlineData']['data'] for x in parts if 'inlineData' in x), ''))
    time.sleep(21)  # free tier: 3 requests a minute
    p = os.path.join(OUT, name + '.wav')
    if raw[:4] == b'RIFF': open(p, 'wb').write(raw)
    else:  # bare 24 kHz 16-bit mono samples
        open(p + '.pcm', 'wb').write(raw)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', p + '.pcm', p], check=True); os.remove(p + '.pcm')
    info = subprocess.run(['ffmpeg', '-i', p, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    g = lambda k: next((l.split(k)[1].strip() for l in info.splitlines() if k in l), '')
    rep[name] = {'seconds': g('Duration:').split(',')[0], 'mean': g('mean_volume:'), 'peak': g('max_volume:'), 'bytes': len(raw)}
    print(name, rep[name])
json.dump({'model': MODEL, 'clips': rep}, open(os.path.join(OUT, 'trial.json'), 'w'), indent=1)
