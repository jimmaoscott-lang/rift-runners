"""Taps on the card. python3 -I taps.py BASE  -> prints lit/sound facts"""
import asyncio,re,sys
from playwright.async_api import async_playwright
INIT=re.search(r'INIT=r"""(.*?)"""',open('s539_cards.py').read(),re.S)[1]; H=sys.argv[1]
LIT="()=>{const L=window.__ev.filter(e=>e.k=='lit');return L.length?L[L.length-1].s:''}"
async def tile(p,t): await p.locator('button[title^="Tap to hear"]',has_text=re.compile('^'+t+'$')).click()
async def ready(p): await p.wait_for_function("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Got it');return b&&!b.disabled}",timeout=30000)
async def after(b):
    p=await b.new_page(); await p.add_init_script(INIT); await p.goto(H+'?w=price&p=soft_c&full=0'); await ready(p); await p.wait_for_timeout(1500); o=['after the end:',await p.evaluate(LIT)]
    await tile(p,'i'); await p.wait_for_timeout(180); o+=['tap i, during:',await p.evaluate(LIT)]; await p.wait_for_timeout(1500); o+=['later:',await p.evaluate(LIT)]
    await tile(p,'pr'); await p.wait_for_timeout(60); await tile(p,'c'); await p.wait_for_timeout(150); o+=['tap pr then c fast:',await p.evaluate(LIT)]; await p.wait_for_timeout(1300); o+=['later:',await p.evaluate(LIT)]
    n=await p.evaluate('window.__ev.length'); await p.get_by_role('button',name='Hear it again').click(); await p.wait_for_timeout(4500); o+=['hear again:',await p.evaluate(f"window.__ev.slice({n}).filter(e=>e.k=='lit'&&e.s).map(e=>e.s)")]; print('AFTER',o)
async def mid(b):
    p=await b.new_page(); await p.add_init_script(INIT); await p.goto(H+'?w=price&p=soft_c&es=1'); await ready(p); o=['at button on:',await p.evaluate(LIT)]
    await tile(p,'c'); await p.wait_for_timeout(150); o+=['tap c mid voice:',await p.evaluate(LIT)]; await p.wait_for_timeout(2500); o+=['later:',await p.evaluate(LIT)]; print('MID',o)
async def es(b):
    p=await b.new_page(); await p.add_init_script(INIT); await p.goto(H+'?w=price&p=soft_c&es=1'); await p.wait_for_timeout(3000); o=['line:',await p.evaluate(LIT)]
    await p.get_by_text('Escuchar').click(); await p.wait_for_timeout(1500); o+=['Spanish tapped:',await p.evaluate(LIT),'buttons on:',await p.evaluate("()=>![...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Got it').disabled")]; print('ES',o)
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); await asyncio.gather(after(b),mid(b),es(b)); await b.close()
asyncio.run(m())
