# Shared helper (Dec 15: now also closes the student code card): open World 3 Level 2 battle with all levels unlocked. Returns page with window.__eng.
import asyncio, json, re
URL="http://localhost:8765/rift-runners-studio/"
KEY='rift_runners_gemini_w1l1_v1'
FIND = r"""() => {
  if (window.__eng) return true;
  const seen = new Set();
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber'));
    if (!k) continue;
    let f = el[k];
    while (f) {
      let h = f.memoizedState, n = 0;
      while (h && n < 300) {
        const v = h.memoizedState; const c = v && v.current;
        if (c && typeof c === 'object' && typeof c.acceptVictoryAndFinish === 'function') { window.__eng = c; return true; }
        h = h.next; n++;
      }
      if (seen.has(f)) break; seen.add(f); f = f.return;
    }
  }
  return false;
}"""
async def btns(p): return await p.eval_on_selector_all("button","els=>els.filter(e=>e.offsetParent).map(e=>(e.innerText.trim()||e.getAttribute('aria-label')||'').replace(/\\s+/g,' ')).filter(Boolean)")
async def open_level(b, W, H, world=3, level=2, diff='Normal', reduced=False, extra_settings=None, init_script=None, before_goto=None):
  ctx=await b.new_context(viewport={"width":W,"height":H}, reduced_motion="reduce" if reduced else "no-preference")
  s={"unlockAllLevels":True,"languageAsked":True}; s.update(extra_settings or {})
  await ctx.add_init_script(f"localStorage.setItem('{KEY}', JSON.stringify({{settings:{json.dumps(s)}}})); localStorage.setItem('{KEY}_runes_speak_v2','1'); if (!localStorage.getItem('rift_runners_mic_v1')) localStorage.setItem('rift_runners_mic_v1', JSON.stringify({{none:{{on:true,by:'teacher',at:1}}}}));")  # S-600: the mic is off without a yes
  if init_script: await ctx.add_init_script(init_script)
  if before_goto: await before_goto(ctx)  # Dec 21 (S-337): e.g. route a file to a 404 before the page loads
  pg=await ctx.new_page(); pg._errs=[]
  pg.on("console", lambda m: pg._errs.append(m.text) if m.type=="error" else None)
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  await pg.goto(URL,wait_until="networkidle")
  await pg.wait_for_timeout(800)
  sk=pg.get_by_role("button",name="I don't have a code")  # Dec 15: the student code card (S-216) covers the title screen
  if await sk.count(): await sk.first.click(); await pg.wait_for_timeout(400)
  await pg.get_by_role("button",name=f"World {world}:",exact=False).first.click(); await pg.wait_for_timeout(300)
  await pg.locator("button").filter(has_text=f"{level} ").nth(0).click() if False else None
  ok=await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && e.innerText.trim().startsWith(n+' ') || (e.offsetParent && e.innerText.trim().startsWith(n+'\\n'))); if(b){b.click();return b.innerText.replace(/\\s+/g,' ')} return null}", str(level))
  pg._picked=ok; await pg.wait_for_timeout(300)
  await pg.get_by_role("button",name=re.compile("^"+diff+"\\b")).first.click()
  await pg.get_by_role("button",name="Jump Straight to Battle").click()
  for _ in range(40):
    await pg.wait_for_timeout(400)
    for name in ["Yes, skip","Skip tutorial","Skip","Start Battle","Start","Begin","Ready","Deploy","Let's Go"]:
      l=pg.get_by_role("button",name=name,exact=True)
      try:
        if await l.count() and await l.first.is_visible(): await l.first.click(); break
      except Exception: pass
    if await pg.evaluate(FIND):
      lid=await pg.evaluate("()=>window.__eng.level.id")
      if lid: break
  return pg
