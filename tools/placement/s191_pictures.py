"""S-191 before and after pictures for the retraced maps, and their section on placement-check.html.
Before: the ground in the game since S-190 (Studio 68420c7). After: the S-191 tracing. Big green dots are tower
spots (20 px grid, as the game checks them); in the after picture a yellow ring marks a spot S-191 opens; in the before picture a red ring marks a spot it closes.
Usage: python3 -I s191_pictures.py LEVELS_BEFORE.json AREAS_BEFORE.json LEVELS_AFTER.json id [id ...]
(AREAS_AFTER is tools/placement/areas.json.) Writes placement-check/s191_{before,after}_<id>.jpg and the page section."""
import sys, os, json, re, html
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geom as G
from PIL import Image, ImageDraw
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
LB = G.load_levels(sys.argv[1]); AB = json.load(open(sys.argv[2])); LA = G.load_levels(sys.argv[3])
AA = json.load(open(os.path.join(HERE, 'areas.json'))); ids = sys.argv[4:]
out = os.path.join(ROOT, 'placement-check'); os.makedirs(out, exist_ok=True)
xs, ys = np.meshgrid(np.arange(20, 1600, 20).astype(float), np.arange(20, 900, 20).astype(float))
def allowed(lv, ex):
    g = G.clean_mask(G.ground_mask(lv, ex, G.map_image(lv)))
    return g, G.mask_rule(lv, xs, ys, g, G.painted_pads(ex)) == 0
def near(lv, ok):
    return int((ok & (G.road_dist(lv, xs, ys) < 160)).sum())
def draw(lv, ex, g, ok, other, opened):
    im = G.map_image(lv).resize((1600, 900)); d = ImageDraw.Draw(im, 'RGBA')
    for j, i in zip(*np.nonzero(~g)): d.rectangle([i * 10, j * 10, i * 10 + 10, j * 10 + 10], fill=(0, 0, 0, 70))
    for p in lv['polys']: d.line([(u * 1600, v * 900) for u, v in p['points'] + p['points'][:1]], fill=(255, 255, 0, 170), width=2)
    for x, y, a, b in zip(xs.ravel(), ys.ravel(), ok.ravel(), other.ravel()):
        if a:
            ring = ((255, 230, 0, 255) if opened else (255, 40, 40, 255)) if not b else (0, 0, 0, 255)
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(0, 255, 60, 235), outline=ring, width=1 if b else 3)
    return im.resize((1000, 563), Image.LANCZOS)
cards = []
for id_ in ids:
    lb, la = LB[id_], LA[id_]
    gb, ob = allowed(lb, AB[id_]); ga, oa = allowed(la, AA[id_])
    draw(lb, AB[id_], gb, ob, oa, False).save(os.path.join(out, f's191_before_{id_}.jpg'), quality=74, optimize=True)
    draw(la, AA[id_], ga, oa, ob, True).save(os.path.join(out, f's191_after_{id_}.jpg'), quality=74, optimize=True)
    nb, na = int(ob.sum()), int(oa.sum()); opened = int((oa & ~ob).sum()); closed = int((ob & ~oa).sum())
    line = f'{id_}: before {nb}, after {na}, opened {opened}, closed {closed}, within 160 px of the road {near(lb, ob)} -> {near(la, oa)}'
    print(line)
    name = la['name']
    cards.append(f'''<section><h2>{html.escape(id_.upper().replace('-', ' '))}: {html.escape(name)} (S-191)</h2>
<p>Tower spots: {nb} now, {na} after S-191 ({opened} opened, {closed} closed). Spots near the road (within 160 px): {near(lb, ob)} now, {near(la, oa)} after.</p>
<div class="pair"><figure><img loading="lazy" src="placement-check/s191_before_{id_}.jpg" alt="{html.escape(name)} now"><figcaption>Now (since S-190)</figcaption></figure>
<figure><img loading="lazy" src="placement-check/s191_after_{id_}.jpg" alt="{html.escape(name)} after S-191"><figcaption>After S-191 (yellow rings: newly open)</figcaption></figure></div></section>''')
block = ('<!-- S-191 -->\n<h1 style="margin-top:28px">S-191: four maps retraced (Mr. Scott\'s Dec 12 check)</h1>\n'
         '<p>Big green dots are spots where a tower can stand, 20 px apart, as the game checks them. In the after picture a yellow ring marks a spot S-191 opens; in the before picture a red ring marks a spot it closes. Shaded cells are not open ground; thin yellow lines are the level\'s no-build outlines.</p>\n'
         + '\n'.join(cards) + '\n<h1 style="margin-top:28px">S-189 and S-190: every map</h1>\n<!-- /S-191 -->')
page = os.path.join(ROOT, 'placement-check.html'); t = open(page).read()
if '<!-- S-191 -->' in t:
    t = re.sub(r'<!-- S-191 -->.*?<!-- /S-191 -->', lambda m: block, t, flags=re.S)
else:
    t = t.replace('<h1>Tower placement check</h1>', '<h1>Tower placement check</h1>\n' + block, 1)
open(page, 'w').write(t)
