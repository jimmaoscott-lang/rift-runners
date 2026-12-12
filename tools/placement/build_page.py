"""Builds placement-check.html and placement-check/ (one before and one after picture per map) from render.py output.
Usage: python3 -I build_page.py LEVELS.json RENDER_DIR COUNTS.txt
COUNTS.txt is render.py's printed output (one line per map)."""
import sys, os, json, re, html
from PIL import Image
root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
L = json.load(open(sys.argv[1])); rd = sys.argv[2]
counts = {}
for line in open(sys.argv[3]):
    m = re.match(r'(\S+): allowed today (\d+), bad (\d+) .*after (\d+)', line)
    if m: counts[m[1]] = tuple(int(x) for x in m.groups()[1:])
out = os.path.join(root, 'placement-check'); os.makedirs(out, exist_ok=True)
order = ['placement'] + [f'w{w}-l{l}' for w, n in ((1, 5), (2, 5), (3, 6), (4, 3)) for l in range(1, n + 1)]
cards = []
for id_ in order:
    for k in ('before', 'after'):
        Image.open(os.path.join(rd, f'{k}_{id_}.jpg')).convert('RGB').resize((800, 450), Image.LANCZOS).save(
            os.path.join(out, f'{k}_{id_}.jpg'), quality=70, optimize=True)
    t, bad, after = counts[id_]
    name = 'Basic Training' if id_ == 'placement' else L[id_]['name']
    label = 'Basic Training' if id_ == 'placement' else id_.upper().replace('-', ' ')
    head = name if id_ == 'placement' else f'{label}: {name}'
    cards.append(f'''<section><h2>{html.escape(head)}</h2>
<p>Spots allowed today: {t}. Bad today (red): {bad}. Spots after the fix: {after}.</p>
<div class="pair"><figure><img loading="lazy" src="placement-check/before_{id_}.jpg" alt="{html.escape(name)} today"><figcaption>Today</figcaption></figure>
<figure><img loading="lazy" src="placement-check/after_{id_}.jpg" alt="{html.escape(name)} after the fix"><figcaption>After the fix</figcaption></figure></div></section>''')
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rift Runners: tower placement check</title><link rel="icon" href="data:,">
<style>
@font-face {{ font-family: 'Lexend'; font-weight: 400; src: url('assets/fonts/lexend-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'Lexend'; font-weight: 700; src: url('assets/fonts/lexend-latin-700-normal.woff2') format('woff2'); }}
body {{ margin: 0; background: #0b0e24; color: #eef2ff; font-family: Lexend, system-ui, sans-serif; }}
main {{ max-width: 1300px; margin: 0 auto; padding: 24px 16px 60px; }}
h1 {{ color: #ffd76a; font-size: 28px; margin: 0 0 8px; }} h2 {{ color: #67e8f9; font-size: 20px; margin: 28px 0 6px; }}
p, li {{ font-size: 16px; line-height: 1.5; color: #c7d2fe; }}
.pair {{ display: flex; gap: 12px; flex-wrap: wrap; }} figure {{ margin: 0; flex: 1 1 440px; min-width: 0; }}
img {{ width: 100%; height: auto; border-radius: 8px; display: block; }} figcaption {{ font-size: 14px; color: #a5b4fc; margin-top: 4px; }}
</style></head><body><main>
<h1>Tower placement check</h1>
<p>Every built map, today and after the fix (S-189 and S-190). Dots are spots where a tower can stand, 20 px apart.</p>
<ul><li><b>Today:</b> green dots are fine. Red dots are allowed today but wrong: on or against the road, on rocks, water, lava, cliffs, trees or off the painted ground.</li>
<li><b>After the fix:</b> green dots are allowed. The blue outline is open ground; shaded cells are not. Pink circles are new no-build spots (rocks, posts); thin yellow lines are the level's old no-build outlines, which stay.</li></ul>
<p>Look for a green dot after the fix that sits somewhere a tower should not, or a big patch of good ground with no dots. Tell Claude the level and where.</p>
{"".join(cards)}
</main></body></html>
'''
open(os.path.join(root, 'placement-check.html'), 'w').write(page)
print('pages', len(cards))
