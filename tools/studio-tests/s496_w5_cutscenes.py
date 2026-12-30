"""(Newer: cutscenes_world.py does any world.) S-496 (and the W5 picture and voice prompts): every World 5 cutscene in the browser. For each level: the opening's two scenes, the
victory's two (Levels 1 to 4), the defeat's one; the W5-L5 win plays the video. Checks the words, both captions, that the caption bar
fits the window, Next steps through the scenes, no console errors. PICS=1 also asks for World 5's own pictures; SHOTS=dir saves pictures.
Helpers come from s283_w5_video.py. Usage: STUDIO=<studio copy> python3 s496_w5_cutscenes.py WIDTH HEIGHT PORT [levels]. Serve dist under
/rift-runners-studio/ first."""
import os, sys, json, re, asyncio
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read(); exec(src[:src.index('async def main():')])
CL = json.load(open(os.path.join(here, '../../studio-code/S-496/clips.json')))['w5']
LV = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '1,2,3,4,5').split(',')]
norm = lambda s: re.sub(r"\s+", " ", s)
SHOTS = os.environ.get('SHOTS')
async def scenes(pg, lvl, kind, beats):
  for i, b in enumerate(beats):
    img = pg.locator('img[alt]').filter(visible=True)
    alt = None
    for _ in range(25):
      alt = await pg.evaluate("(t)=>{const i=[...document.querySelectorAll('img')].find(e=>e.alt===t); return i ? [i.src, i.naturalWidth] : null}", b['text'])
      if alt and alt[1]: break
      await pg.wait_for_timeout(200)
    ck(f"W5-L{lvl} {kind} scene {i+1}: the right words and a picture", bool(alt) and alt[1] > 0, alt)
    if os.environ.get('PICS'): ck(f"W5-L{lvl} {kind} scene {i+1}: World 5's own picture", bool(alt) and 'cutscene_w5_' in alt[0], alt)
    fit = await pg.evaluate("()=>[...document.querySelectorAll('.fixed.inset-0 button, .fixed.inset-0 p')].filter(e=>e.offsetParent!==null || e.getClientRects().length).every(e=>{const r=e.getBoundingClientRect(); return r.height===0 || (r.bottom<=innerHeight+1 && r.right<=innerWidth+1 && r.top>=-1 && r.left>=-1)})")
    ck(f"W5-L{lvl} {kind} scene {i+1}: captions and buttons inside the window", fit)
    if SHOTS: await pg.screenshot(path=f"{SHOTS}/w5l{lvl}_{kind}_{i+1}_{Wd}.png")
    nx = pg.get_by_role("button", name=re.compile(r"^(Next|Start Level|Start Battle|Continue|Results|Enter|Begin|To battle|See|Finish|Skip)", re.I)).filter(visible=True)
    names = [norm(await nx.nth(k).inner_text()) for k in range(await nx.count())]
    idx = next((k for k, n in enumerate(names) if not n.startswith('Skip')), 0)
    if i == 0: print('   buttons', names)
    await nx.nth(idx).click(timeout=3000); await pg.wait_for_timeout(500)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    async def one(lvl):
      by = lambda k: [c for c in CL if c['level'] == f'w5-l{lvl}' and f'-{k}-' in c['id']]
      for kind in ('open', 'vic', 'def'):
        pg = await seeded_ctx(b, [])
        if kind == 'open':
          await pg.get_by_role("button", name="World 5:", exact=False).first.click(); await pg.wait_for_timeout(300)
          await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", str(lvl)); await pg.wait_for_timeout(300)
          await pg.get_by_role("button", name=re.compile(r"Opening|Cutscene|Play Level|Start Level|Story", re.I)).filter(visible=True).first.click(); await pg.wait_for_timeout(600)
          await scenes(pg, lvl, kind, by('open'))
        else:
          await start_battle(pg, 5, lvl, "Easy"); await end_battle(pg, kind == 'vic')
          if kind == 'vic': await report_next(pg)
          else: await pg.get_by_role("button", name="Hide report").first.click(timeout=5000); await pg.wait_for_timeout(1200)
          if kind == 'vic' and lvl == 5:
            v = await pg.evaluate("()=>{const v=document.querySelector('video'); return v ? v.currentSrc || v.src : null}")
            ck("W5-L5 win still plays the boss video", bool(v) and v.endswith('w5-boss-victory.mp4'), v)
          else: await scenes(pg, lvl, kind, by(kind))
        ck(f"W5-L{lvl} {kind}: no console errors", not pg._errs, pg._errs[:3])
        await pg.context.close()
    for l in LV: await one(l)
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
