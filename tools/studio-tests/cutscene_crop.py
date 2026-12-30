"""S-568 check: the cutscene picture keeps its top on short screens and never shows a gap while it moves.
Opens one opening and plays the zoom, lift and pan motions on it. At 0, 25, 50, 75 and 100 percent of each motion the picture must
cover its frame (the pan motion has always ended 1 pixel short at one side; 1.5 is allowed), and it prints how much of the picture is cut at the top and the bottom.
Usage: W=6 STUDIO=<studio copy> python3 -I cutscene_crop.py WIDTH HEIGHT PORT [level]. Env MAXTOP=10 (percent; the check fails above it), SHOTS=dir."""
import os, sys, re, asyncio
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read(); exec(src[:src.index('async def main():')])
W = os.environ.get('W', '6'); LV = sys.argv[4] if len(sys.argv) > 4 else '5'; MAXTOP = float(os.environ.get('MAXTOP', '10')); SHOTS = os.environ.get('SHOTS')
JS = """([cls, f])=>{const i=[...document.querySelectorAll('img')].find(e=>/cutscene_/.test(e.src)); i.classList.remove('animate-ken-zoom','animate-ken-lift','animate-ken-pan'); i.classList.add(cls);
 const a=i.getAnimations()[0]; a.pause(); a.currentTime=a.effect.getTiming().duration*f*0.9999;
 const r=i.getBoundingClientRect(), p=i.parentElement.getBoundingClientRect(), pos=parseFloat(getComputedStyle(i).objectPosition.split(' ')[1])/100;
 const s=Math.max(i.offsetWidth/i.naturalWidth, i.offsetHeight/i.naturalHeight), z=r.width/i.offsetWidth, h=i.naturalHeight*s*z, top=r.top-(h-r.height)*pos;
 return {cover: r.top<=p.top+.6 && r.bottom>=p.bottom-.6 && r.left<=p.left+1.5 && r.right>=p.right-1.5, top:100*(p.top-top)/h, bottom:100*(top+h-p.bottom)/h}}"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await seeded_ctx(b, [])
    await pg.get_by_role("button", name=f"World {W}:", exact=False).first.click(); await pg.wait_for_timeout(300)
    await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", LV); await pg.wait_for_timeout(300)
    await pg.get_by_role("button", name=re.compile(r"Opening|Cutscene|Play Level|Start Level|Story", re.I)).filter(visible=True).first.click(); await pg.wait_for_timeout(1200)
    for m in ('zoom', 'lift', 'pan'):
      rows = [await pg.evaluate(JS, [f'animate-ken-{m}', f]) for f in (0, .25, .5, .75, 1)]
      ck(f"{m}: the picture covers its frame the whole time", all(r['cover'] for r in rows))
      t = [round(r['top'], 1) for r in rows]; ck(f"{m}: cut at the top is {MAXTOP} percent or less", max(t) <= MAXTOP, f"top {t} bottom {[round(r['bottom'], 1) for r in rows]}")
      if SHOTS and m == 'zoom': await pg.screenshot(path=f"{SHOTS}/w{W}l{LV}_end_{Wd}x{Ht}.png")
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
