"""S-550 check: the W6-L5 (Overlord Spire) boss win plays w6-boss-victory.mp4 with Skip, then the results; W5-L5 still plays its video. Runs s283_w5_video.py with the level list changed. Usage: STUDIO=<Studio folder> python3 -I s550_w6_video.py WIDTH HEIGHT [PORT]. Serve dist under /rift-runners-studio/ first."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read()
old = '[(5, 5, "w5-boss-victory.mp4"), (4, 5, "w4-boss-victory.mp4")]'
assert src.count(old) == 1
exec(compile(src.replace(old, '[(6, 5, "w6-boss-victory.mp4"), (5, 5, "w5-boss-victory.mp4")]'), 's283_w5_video.py', 'exec'))
