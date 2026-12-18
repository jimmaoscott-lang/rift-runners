"""S-287 on Skyport Docks (W6-L1), headless. Usage: python3 -I s287_skyport.py WIDTH HEIGHT  (env SHOTS=dir for pictures).
Serve the built dist under /rift-runners-studio/ on port 8765. The World 6 tab fits; the level opens with the compound
and VC/CV locks; a word shows with three choices; a wrong tap opens the syllable rule card (rule line, no key word row,
two part tiles with the split mark) and the Forge shows the part tiles with the split mark. The computer voice is
stubbed to end at once: headless Chrome has no voice, and the new words have no clips until S-288."""
import asyncio, sys, re, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
_src = open(os.path.join(os.path.dirname(HERE), 'playtest_level.py')).read()
def _js(name): a = _src.index(name + ' = r"""') + len(name + ' = r"""'); return _src[a:_src.index('"""', a)]
WORD = _js('WORD'); CHOICES = _js('GET_CHOICES')
STUB = """(() => { const s = window.speechSynthesis; if (s) { s.speak = (u) => setTimeout(() => { try { u.onend && u.onend(new Event('end')); } catch (e) {} }, 20); } })();"""
RULE = {'compound': 'Two small words can join to make one big word.', 'vccv': 'Two consonants in the middle? Split the word between them.'}
R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""))
async def main():
  shot = os.environ.get('SHOTS')
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    # Title screen: six world tabs, none off screen.
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
    await ctx.add_init_script(f"localStorage.setItem('{W.KEY}', JSON.stringify({{settings:{{unlockAllLevels:true,languageAsked:true}}}}));")
    t = await ctx.new_page(); await t.goto(W.URL, wait_until="networkidle"); await t.wait_for_timeout(800)
    sk = t.get_by_role("button", name="I don't have a code")
    if await sk.count(): await sk.first.click(); await t.wait_for_timeout(400)
    tabs = await t.evaluate("()=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/^World [1-6]:/.test(e.innerText.trim())).map(e=>{const r=e.getBoundingClientRect();return [e.innerText.trim().slice(0,7),Math.round(r.left),Math.round(r.right),Math.round(r.top)]})")
    ck("six world tabs, all inside the screen", len(tabs) == 6 and all(x[1] >= 0 and x[2] <= Wd for x in tabs), tabs)
    if shot: await t.screenshot(path=os.path.join(shot, f's287_title_{Wd}x{Ht}.png'))
    await ctx.close()

    pg = await W.open_level(b, Wd, Ht, world=6, level=1, diff='Normal', init_script=STUB)
    await pg.wait_for_timeout(1500)
    info = await pg.evaluate("()=>{const l=window.__eng.level;return{id:l.id,name:l.name,world:l.worldId}}")
    ck("Skyport Docks is World 6 Level 1", info == {'id': 'w6-l1', 'name': 'Skyport Docks', 'world': 'w6'}, info)
    body = await pg.inner_text('body')
    ck("locks compound and VC/CV", '\ncompound\n' in body and '\nVC/CV\n' in body, re.findall(r'\n(compound|VC/CV)\n', body))
    lvw = json.loads(await pg.evaluate("()=>JSON.stringify(Object.fromEntries(window.__eng.level.realWords.concat(window.__eng.level.runes).map(e=>[e.w,[e.pattern,e.tiles]])))"))
    w = ch = None
    for _ in range(20):
      w = await pg.evaluate(WORD); ch = await pg.evaluate(CHOICES)
      if w and ch: break
      await pg.wait_for_timeout(500)
    ck("the word on screen is a Skyport Docks word with 3 choices", bool(w) and len(ch or []) == 3 and w in ch and w in lvw, (w, ch))
    pat, tiles = lvw.get(w, [None, []])
    wrong = [i for i, c in enumerate(ch or []) if c != w][0]
    await pg.get_by_role("button", name=f"Sound {wrong + 1}", exact=True).click(); await pg.wait_for_timeout(900)
    fb = pg.locator("button").filter(has_text=re.compile(r"^\s*Forge"))
    for _ in range(10):
      if await fb.count() and not await fb.first.is_disabled(): break
      await pg.wait_for_timeout(300)
    await fb.first.click(); await pg.wait_for_timeout(1200)
    dlg = pg.get_by_role("dialog")
    ck("a miss opens the rule card", await dlg.count() > 0)
    dt = await dlg.first.inner_text() if await dlg.count() else ''
    ck(f"the card is the {pat} card: its rule line, no key word row", RULE.get(pat, '?') in dt and 'Key word' not in dt, dt[:200])
    marks = await pg.evaluate("()=>{const d=document.querySelector('[role=dialog]');return d?d.querySelectorAll('[data-split-mark]').length:-1}")
    ck("the card shows one split mark", marks == 1, marks)
    tl = await pg.evaluate("()=>{const d=document.querySelector('[role=dialog]');const m=d&&d.querySelector('[data-split-mark]');if(!m)return null;const row=m.parentElement;return [...row.querySelectorAll('button')].map(b=>b.innerText.trim())}")
    ck("the card tiles are the two parts, split between them", tl == tiles, (tl, tiles))
    if shot: await pg.screenshot(path=os.path.join(shot, f's287_card_{Wd}x{Ht}.png'))
    ov = await pg.evaluate("()=>{const d=document.querySelector('[role=dialog]');const r=d.getBoundingClientRect();return r.bottom<=innerHeight+1&&r.right<=innerWidth+1}")
    ck("the card fits the screen", ov)
    got = pg.get_by_role("button", name="Got it", exact=True)
    for _ in range(40):
      if await got.count() and not await got.first.is_disabled(): break
      await pg.wait_for_timeout(400)
    await got.first.click(); await pg.wait_for_timeout(600)
    fm = await pg.evaluate("()=>{const m=document.querySelector('[data-split-mark]');if(!m)return null;return [...m.parentElement.querySelectorAll('button')].map(b=>b.innerText.trim())}")
    ck("the Forge shows the part tiles with the split mark", fm == tiles, (fm, tiles))
    hint = await pg.inner_text('body')
    ck("the Forge hint names the split", 'Look at the split between the parts, then try again.' in hint)
    if shot: await pg.screenshot(path=os.path.join(shot, f's287_forge_{Wd}x{Ht}.png'))
    ck("no console errors", not [e for e in pg._errs if 'Failed to load resource' not in e], pg._errs[:5])
    ck("no sideways scroll", await pg.evaluate("()=>document.documentElement.scrollWidth<=window.innerWidth+1"))
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
