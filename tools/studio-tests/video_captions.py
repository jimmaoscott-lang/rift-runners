"""Captions on a boss win video (S-557). Usage: STUDIO=<folder> [SHOTS=folder] python3 -I video_captions.py WIDTH HEIGHT [PORT]
Serve dist with range_server.py first (the test jumps to times in the video). Checks each World 8 line at its time, Spanish on and off,
nothing on the screen between lines, inside the window and clear of Skip, and no captions on the World 7 video."""
import os
d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'s283_w5_video.py').read(); s=s[:s.index('async def main():')]
s+='''
L=[(31.6,"You did it. Every rift is sealed, and the world is safe.","Lo lograste. Cada grieta est\\u00e1 sellada y el mundo est\\u00e1 a salvo."),
   (37.0,"You fought with courage, and you became a stronger, braver reader.","Luchaste con valor, y ahora lees con m\\u00e1s fuerza y valent\\u00eda."),
   (43.0,"Welcome home, Runner.","Bienvenido a casa, Corredor.")]
CAP="[data-testid=video-caption]"
async def at(pg,t):
  await pg.evaluate("(t)=>new Promise(r=>{const v=document.querySelector('video');v.addEventListener('seeked',()=>r(),{once:true});v.currentTime=t})",t); await pg.wait_for_timeout(500)
  return (await pg.inner_text(CAP)) if await pg.locator(CAP).count() else ''
async def one(b,world,es):
  pg=await seeded_ctx(b,[])
  await pg.evaluate("([k,e])=>{const p=JSON.parse(localStorage.getItem(k));p.settings.spanishCaptions=e;localStorage.setItem(k,JSON.stringify(p))}",[KEY,es]); await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1000)
  await start_battle(pg,world,5,"Easy"); await end_battle(pg,True); await report_next(pg); await pg.locator('video').wait_for(timeout=15000); await pg.wait_for_timeout(600)
  T=f"W{world} Spanish {'on' if es else 'off'}"
  if world==7:
    ck(f"{T}: no captions", not any([await at(pg,t) for t in (2,7,12)]))
  else:
    ck(f"{T}: nothing at 10 s, 30.5 s and 42 s", not any([await at(pg,t) for t in (10,30.5,41.9)]))
    for t,en,sp in L:
      x=await at(pg,t); ck(f"{T}: {t} s line", "The Rift Warden" in x and en in x and ((sp in x)==es), x)
      o=await pg.evaluate("""(c)=>{const r=document.querySelector(c).getBoundingClientRect(),k=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Skip').getBoundingClientRect(),f=getComputedStyle(document.querySelectorAll(c+' p')[1]);return [r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,r.top>k.bottom,f.fontSize,f.fontFamily.slice(0,30),Math.round(r.height)]}""",CAP)
      ck(f"{T}: {t} s inside the window, clear of Skip", o[0] and o[1], o)
      if os.environ.get('SHOTS'): await pg.screenshot(path=f"{os.environ['SHOTS']}/cap{Wd}x{Ht}_{'es' if es else 'en'}_{int(t)}.png")
    # no jump here: the video has under a second left and may already be over
    for _ in range(20):
      await pg.wait_for_timeout(300)
      if not await pg.locator('video').count(): break
    ck(f"{T}: ends by itself, caption gone", not await pg.locator('video').count() and not await pg.locator(CAP).count())
  ck(f"{T}: no console errors", not pg._errs, pg._errs[:3]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required","--mute-audio"])
    for x in await asyncio.gather(one(b,8,True),one(b,8,False),one(b,7,True),return_exceptions=True):
      if isinstance(x,Exception): ck("a page stopped",False,repr(x))
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
'''
import os as _o
exec(compile(s,'captions','exec'))
