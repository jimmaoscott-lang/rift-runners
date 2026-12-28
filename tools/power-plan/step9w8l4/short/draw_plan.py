"""draw_plan.py STUDIO OUT.png: the short Hard plan on the painted map, with a shopping list. Reads hard_play.json."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); S, OUT = sys.argv[1:3]
m = Image.open(S + '/src/assets/images/map_w8_l4_blackout_hollow_1798404605990.jpg').convert('RGB').resize((1600, 900)); m = Image.eval(m, lambda v: int(v * .82))
im = Image.new('RGB', (2320, 1080), (18, 14, 38)); im.paste(m, (0, 90)); d = ImageDraw.Draw(im)
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; N = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f = lambda s, b=True: ImageFont.truetype(B if b else N, s)
P = {t['id']: t for t in json.load(open(H + '/hard_play.json'))}
NAME = dict(T1='Tesla Spire', T2='Tesla Spire', CH='Chrono Tower', MO='Tide Mortar', PS='Photon Spire', SO='Sonic Cannon', RA='Radar Tower', N1='Nova Bomb', N2='Nova Bomb', N3='Nova Bomb', GO='Stone Golem', MI='Missile Silo')
ORDER = ['T1', 'T2', 'CH', 'MO', 'PS', 'SO', 'RA', 'N1', 'N2', 'N3', 'GO', 'MI']; NUM = {k: i + 1 for i, k in enumerate(ORDER)}
COL = lambda k: (255, 196, 40) if k[0] == 'N' else (70, 220, 140) if k == 'CH' else (90, 200, 255)
d.text((24, 22), 'Blackout Hollow, Hard: a plan that wins', font=f(40), fill='white')
OFF = dict(T1=(34, -14), T2=(-50, -64), CH=(-200, -14), MO=(34, -4), PS=(-150, -64), SO=(34, -18), RA=(-172, -14), N1=(-160, -14), N2=(34, -14), N3=(-60, 32), GO=(-80, 32), MI=(34, -14))
for k in ORDER:
    t = P[k]; x, y = t['position']['u'] * 1600, 90 + t['position']['v'] * 900; ox, oy = OFF[k]; s = NAME[k]; w = d.textlength(s, font=f(20))
    d.rounded_rectangle([x + ox - 6, y + oy - 3, x + ox + w + 6, y + oy + 26], 7, fill=(18, 14, 38), outline=COL(k), width=2); d.text((x + ox, y + oy), s, font=f(20), fill='white')
for k in ORDER:
    t = P[k]; x, y = t['position']['u'] * 1600, 90 + t['position']['v'] * 900; r = 23; d.ellipse([x - r, y - r, x + r, y + r], fill=COL(k), outline=(18, 14, 38), width=4); s = str(NUM[k]); w = d.textlength(s, font=f(24)); d.text((x - w / 2, y - 15), s, font=f(24), fill=(18, 14, 38))
L = [('Before Wave 1', ['Build 1, 2 Tesla, 3 CHRONO, 4 Mortar', 'Tesla 1 to Level 3', 'Chrono 3 to Level 2', 'Tesla 2 to Level 2']), ('Before Wave 2', ['Build 5 Photon Spire, 6 Sonic, 7 Radar']), ('Before Wave 3', ['Build 8 NOVA BOMB', 'Radar 7 to Level 2']), ('Before Wave 4', ['Build 9 NOVA BOMB', 'Tesla 1: Storm Conduit.  Sonic 6 to Level 2']), ('Before Wave 5', ['Build 10 NOVA BOMB', 'Chrono 3 to Level 3, then Time Lock', 'Tesla 2 to Level 3']), ('Before Wave 6', ['Build 11 Golem (on the road)', 'Mortar 4 to Level 2', 'Sonic 6 to Level 3, then Shockwave', 'Photon Spire 5 to Level 2']), ('Before Wave 7, the last wave', ['Nova 8 to Level 2.  Build 12 Missile Silo', 'Golem 11 to Level 3, then Quake Golem']), ('If crystals are left', ['Missile Silo, Nova 9 and Nova 10 to Level 2'])]
y = 30; X = 1630
for h, rows in L:
    d.text((X, y), h, font=f(25), fill=(255, 196, 40)); y += 34
    for r in rows: d.text((X + 14, y), r, font=f(22, 'NOVA' in r or 'CHRONO' in r), fill='white'); y += 30
    y += 13
d.text((24, 1008), 'Buy in this order. If crystals run short, wait for the next thing on the list. Leave targeting as it starts.', font=f(25, False), fill='white'); d.text((24, 1042), 'Gold = Nova Bomb. Green = the Chrono Tower. These two decide the level.', font=f(22, False), fill=(200, 200, 230)); print('list ends at', y); im.save(OUT)
