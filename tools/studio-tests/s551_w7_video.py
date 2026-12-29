"""S-551 check: the W7-L5 (Keeper Throne) boss win plays w7-boss-victory.mp4 with Skip, then the results; W6-L5 still plays its video. Runs s283_w5_video.py with the level list changed. Usage: STUDIO=<Studio folder> python3 -I s551_w7_video.py WIDTH HEIGHT [PORT]. Serve dist under /rift-runners-studio/ first."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read()
old = '[(5, 5, "w5-boss-victory.mp4"), (4, 5, "w4-boss-victory.mp4")]'
assert src.count(old) == 1
exec(compile(src.replace(old, '[(7, 5, "w7-boss-victory.mp4"), (6, 5, "w6-boss-victory.mp4")]'), 's283_w5_video.py', 'exec'))
