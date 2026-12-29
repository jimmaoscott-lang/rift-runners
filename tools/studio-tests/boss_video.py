"""Boss win video check for any levels: the win plays that world's video with Skip, then the results; no console errors.
Usage: STUDIO=<Studio folder> LEVELS=1-5,7-5 python3 -I boss_video.py WIDTH HEIGHT [PORT]. Seven checks a level. World 3's boss is 3-6.
Runs s283_w5_video.py with the level list changed. Serve dist under /rift-runners-studio/ first."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read()
old = '[(5, 5, "w5-boss-victory.mp4"), (4, 5, "w4-boss-victory.mp4")]'
assert src.count(old) == 1
lv = [tuple(int(n) for n in x.split('-')) for x in os.environ['LEVELS'].split(',')]
exec(compile(src.replace(old, repr([(w, l, f'w{w}-boss-victory.mp4') for w, l in lv])), 's283_w5_video.py', 'exec'))
