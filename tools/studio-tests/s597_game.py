"""S-597 and S-598 in the real game: the cognate mark and the meaning voice in the Forge, the Spanish of a scene with no English captions.
Serve dist under /rift-runners-studio/ on port 8765. python3 -I s597_game.py [shots folder]"""
import asyncio,sys,os,re,json
sys.path.insert(0,'/home/user/rift-runners/tools/studio-tests' if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'w3l2_open.py')) else os.path.dirname(os.path.abspath(__file__)))
from w3l2_open import open_level,URL,KEY
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(sys.modules['w3l2_open'].__file__)); t=open(H+'/s130_teacher_note.py').read(); exec(t[t.index('SWAP = '):t.index('CHOICES = ')])
SH=sys.argv[1] if len(sys.argv)>1 else None; R=[]
def ck(n,c,x=''): R.append(bool(c)); print(('ok   ' if c else 'FAIL ')+n,'' if c else x)
INIT="(()=>{window.__sp=[]; speechSynthesis.speak=u=>{window.__sp.push([u.lang,u.text]); setTimeout(()=>u.onend&&u.onend(),30)}; speechSynthesis.cancel=()=>{}})()"
SP={'spanish':True,'spanishRules':True,'spanishCaptions':True}
async def forge(b,W,Hh,world,level,word,mark,spoken):
    tag=f'{word} {W}x{Hh}'; bad=[]
    async def watch(c): c.on('response',lambda r: bad.append(r.url) if r.status>=400 and not r.url.endswith(('favicon.ico','/api/speech/health')) else None)
    pg=await open_level(b,W,Hh,world,level,'Normal',extra_settings=SP,init_script=INIT,before_goto=watch); await pg.wait_for_timeout(1200)
    for _ in range(8):
        await pg.evaluate(SWAP,word); await pg.wait_for_timeout(400)
        if await pg.evaluate(WORD)==word: break
    btn=pg.locator('button[title^="Tap to hear in Spanish"]').first
    txt=(await btn.inner_text()).replace('\n',' '); ck(f'{tag}: cognate mark is {mark}',('(cognate)' in txt)==mark,txt); ck(f'{tag}: has a Meaning link','Meaning' in txt,txt)
    await pg.evaluate('window.__sp=[]'); await btn.click(); await pg.wait_for_timeout(900)
    if spoken: ck(f'{tag}: the voice says "{spoken}"',await pg.evaluate('window.__sp')==[['es-MX',spoken]],await pg.evaluate('window.__sp'))
    fit=await pg.evaluate("()=>{const f=re=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&re.test(e.innerText.trim()));if(!b)return 'none';const r=b.getBoundingClientRect();return r.bottom<=innerHeight+1&&r.right<=innerWidth+1&&r.top>=0}; const m=[...document.querySelectorAll('button[title^=\"Tap to hear in Spanish\"]')][0].getBoundingClientRect(); return [f(/^Forge/),m.right<=innerWidth+1&&m.bottom<=innerHeight+1]}")
    ck(f'{tag}: the Forge button and the meaning are on the screen',fit==[True,True],fit); errs=[e for e in pg._errs if 'Failed to load resource' not in e]; ck(f'{tag}: no errors, no missing files',not errs and not bad,(errs[:2],bad[:3]))
    if SH: await pg.screenshot(path=f'{SH}/forge_{word}_{W}x{Hh}.png')
    await pg.close()
async def scene(b,W,Hh):
    c=await b.new_context(viewport={'width':W,'height':Hh}); await c.add_init_script(f"localStorage.setItem('{KEY}', JSON.stringify({{settings:{json.dumps({'unlockAllLevels':True,'languageAsked':True,**SP})}}}))"); await c.add_init_script(INIT); pg=await c.new_page(); await pg.goto(URL,wait_until='networkidle'); await pg.wait_for_timeout(600)
    sk=pg.get_by_role('button',name="I don't have a code")
    if await sk.count(): await sk.first.click(); await pg.wait_for_timeout(300)
    await pg.get_by_role('button',name='World 1:',exact=False).first.click(); await pg.wait_for_timeout(300)
    await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/^3\\s/.test(e.innerText.trim())); b&&b.click()}"); await pg.wait_for_timeout(300)
    names=[re.sub(r'\s+',' ',x) for x in await pg.eval_on_selector_all('button','e=>e.filter(x=>x.offsetParent).map(x=>x.innerText.trim())')]; go=next((n for n in names if re.match(r'(Play|Start|Watch|Enter|Launch|Begin)',n) and 'Intro' not in n),None)
    ck(f'scene {W}x{Hh}: found the start button',go,names)
    if go: await pg.get_by_role('button',name=go).first.click()
    both='Murciélagos de la Grieta salen volando del desfiladero. Vuelan directo por encima de los Fosos de Púas y los Gólems de Piedra.'
    try: await pg.get_by_text(both).first.wait_for(timeout=12000); seen=True
    except Exception: seen=False
    ck(f'scene {W}x{Hh}: both Spanish lines show',seen)
    if seen:
        r=await pg.get_by_text(both).first.bounding_box(); ck(f'scene {W}x{Hh}: the caption fits',r['y']+r['height']<=Hh and r['x']+r['width']<=W,r)
        out=await pg.evaluate("()=>[...document.querySelectorAll('.fixed.inset-0 button')].filter(e=>e.offsetParent).filter(e=>{const r=e.getBoundingClientRect();return r.height&&(r.bottom>innerHeight+1||r.right>innerWidth+1)}).length"); ck(f'scene {W}x{Hh}: every button is on the screen',out==0,out)
    if SH: await pg.screenshot(path=f'{SH}/scene_{W}x{Hh}.png')
    await c.close()
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); sem=asyncio.Semaphore(4)
        async def g(c):
            async with sem:
                try: await c
                except Exception as e: ck('a run stopped',False,str(e)[:300])
        await asyncio.gather(*map(g,[forge(b,1366,768,6,3,'instant',True,'instante o instantáneo'),forge(b,1093,500,6,3,'instant',True,'instante o instantáneo'),forge(b,1093,614,8,2,'photograph',True,'fotografía (una foto)'),forge(b,1093,500,2,2,'back',False,'espalda, atrás'),forge(b,1366,768,3,6,'scale',False,'báscula o escama'),forge(b,1093,614,1,3,'bed',False,'cama'),scene(b,1366,768),scene(b,1093,614),scene(b,1093,500)])); await b.close()
    print(sum(R),'of',len(R)); sys.exit(0 if all(R) else 1)
asyncio.run(main())
