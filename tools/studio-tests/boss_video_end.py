"""Lets a boss win video play to its end, no Skip: the results must follow by themselves. Usage: STUDIO=.. LEVELS=2-5 python3 -I boss_video_end.py W H [PORT]"""
import os
d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'s283_w5_video.py').read()
s=s[:s.index('async def main():')]
s+='''
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for world,lvl in LV:
      pg = await seeded_ctx(b, [])
      await start_battle(pg, world, lvl, "Easy")
      await end_battle(pg, True); await report_next(pg)
      i = await pg.evaluate("()=>{const v=document.querySelector('video'); if(!v) return null; window.__ended=0; v.addEventListener('ended',()=>{window.__ended=v.currentTime}); return {h264:v.canPlayType('video/mp4; codecs=\\"avc1.64001f\\"'), rs:v.readyState, err:v.error&&v.error.message, t:v.currentTime, d:v.duration, paused:v.paused}}")
      print(f"W{world} start", i)
      if i and i['rs']>0:
        gone=False
        for _ in range(130):  # 65 s: the World 8 video is 44 s
          await pg.wait_for_timeout(500)
          if not await pg.locator('video').count(): gone=True; break
        ck(f"W{world} video ends and leaves by itself", gone, await pg.evaluate("()=>window.__ended"))
        await pg.wait_for_timeout(1000)
        t = await scene_text(pg)
        ck(f"W{world} results after the video ends", re.search(r"Level Report|Victory|Rift Sealed|Next|Menu|Replay", t) is not None, t[:120])
        ck(f"W{world} no console errors", not pg._errs, pg._errs[:3])
      await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
'''
LV=[tuple(map(int,x.split('-'))) for x in os.environ['LEVELS'].split(',')]
exec(compile(s,'end','exec'))
