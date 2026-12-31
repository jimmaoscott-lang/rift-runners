"""Builds docs/SKINS-towers.jpg: every skin of the art list beside the tower it reskins, with both at 64 pixels (battle size),
and prints an outline check for each skin that exists. Usage: python3 -I tools/skins-sheet/build.py <Studio folder>
Outline check: both pictures are cut out from their white background (flood fill from the border); 'same' is the share of the two
shapes that overlaps (1.00 is the same outline), 'bg' is the share of border pixels that are near white, 'pale edge' is the share of the
skin's outline pixels that are very pale (these would vanish when the game cuts out the white)."""
import re, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageChops
studio = sys.argv[1]; root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
t = open(os.path.join(root, 'docs/ART-LIST-SKINS.md'), encoding='utf-8').read()
rows = []
for m in re.finditer(r'### \[.\] SKIN-(\d+)\. (.+?): (.+?)\n.*?Art request:\n```\n(.*?)\n```', t, re.S):
    req = m.group(4)
    rows.append((int(m.group(1)), m.group(2), m.group(3), re.search(r'Open (\S+\.jpg)', req).group(1), re.search(r'Save as (\S+\.jpg)', req).group(1)))
def font(sz, bold=False):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else ''),):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def shape(im):
    """True where the picture is the tower: everything the white background cannot reach from the border."""
    g = im.convert('RGB'); w, h = g.size
    near = g.point(lambda v: 255 if v >= 236 else 0).convert('L') if False else Image.eval(ImageChops.darker(ImageChops.darker(*g.split()[:2]), g.split()[2]), lambda v: 255 if v >= 232 else 0)
    f = near.copy(); 
    for x in range(0, w, 4):
        for y in (0, h - 1):
            if f.getpixel((x, y)) == 255: ImageDraw.floodfill(f, (x, y), 128)
    for y in range(0, h, 4):
        for x in (0, w - 1):
            if f.getpixel((x, y)) == 255: ImageDraw.floodfill(f, (x, y), 128)
    return Image.eval(f, lambda v: 0 if v == 128 else 255), near
def check(old, new):
    a, _ = shape(old); b, nearb = shape(new)
    inter = sum(1 for p in ImageChops.multiply(a, b).tobytes() if p); uni = sum(1 for p in ImageChops.lighter(a, b).tobytes() if p)
    w, h = new.size; px = nearb.load()
    border = [px[x, y] for x in range(w) for y in (0, 1, h - 2, h - 1)] + [px[x, y] for y in range(h) for x in (0, 1, w - 2, w - 1)]
    # outline pixels of the skin: shape pixels next to background
    bm = b.load(); g = new.convert('L').load(); edge = pale = 0
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if bm[x, y] and not (bm[x-1, y] and bm[x+1, y] and bm[x, y-1] and bm[x, y+1]):
                edge += 1; pale += g[x, y] >= 200
    return inter / uni, sum(1 for v in border if v) / len(border), pale / max(edge, 1), a.getbbox(), b.getbbox()
CW, CH, COLS = 500, 330, 4
sheet = Image.new('RGB', (CW * COLS, CH * ((len(rows) + COLS - 1) // COLS) + 40), 'white'); d = ImageDraw.Draw(sheet)
d.text((8, 8), 'Skins: the tower now (left) and its new skin (right). The two small pictures are battle size.', fill='black', font=font(20, True))
for i, (n, tower, skin, src, out) in enumerate(rows):
    x, y = CW * (i % COLS), 40 + CH * (i // COLS)
    d.text((x + 8, y + 4), f'SKIN-{n}  {tower}', fill='black', font=font(17, True)); d.text((x + 8, y + 26), f'new: {skin}', fill=(0, 80, 160), font=font(17, True))
    old = Image.open(os.path.join(studio, src)).convert('RGB'); sheet.paste(old.resize((230, 230), Image.LANCZOS), (x + 4, y + 50)); sheet.paste(old.resize((64, 64), Image.LANCZOS), (x + 4, y + 262))
    p = os.path.join(studio, out)
    if os.path.exists(p):
        new = Image.open(p).convert('RGB'); sheet.paste(new.resize((230, 230), Image.LANCZOS), (x + 240, y + 50)); sheet.paste(new.resize((64, 64), Image.LANCZOS), (x + 240, y + 262))
        same, bg, pale, ba, bb = check(old, new)
        print(f'SKIN-{n} {tower}: {skin}  {new.size} {os.path.getsize(p)//1024} KB  same {same:.2f}  bg {bg:.2f}  pale edge {pale:.2f}  old box {ba}  new box {bb}')
    else:
        d.rectangle((x + 240, y + 50, x + 470, y + 280), outline=(200, 200, 200)); d.text((x + 300, y + 155), 'not made yet', fill=(150, 150, 150), font=font(17))
    d.line((x, y, x + CW, y), fill=(220, 220, 220)); d.line((x + CW - 1, y, x + CW - 1, y + CH), fill=(220, 220, 220))
sheet.save(os.path.join(root, 'docs/SKINS-towers.jpg'), quality=88); print('wrote docs/SKINS-towers.jpg', sheet.size)
