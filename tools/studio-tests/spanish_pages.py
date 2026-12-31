"""The three Spanish pages in Chrome. python3 -I spanish_pages.py BASE_URL [shots folder]"""
import asyncio,sys,json
from playwright.async_api import async_playwright
B=sys.argv[1]; SH=sys.argv[2] if len(sys.argv)>2 else None; R=[]
def ck(n,c,x=''): R.append(bool(c)); print('' if c else f'FAIL {n} {x}\n',end='')
def init(vs): return "(()=>{window.__sp=[];const V=%s;let cur=null;const f={getVoices:()=>V,cancel(){const u=cur;cur=null;if(u&&u.onerror)u.onerror({})},speak(u){window.__sp.push([u.lang,u.text,Math.round(u.rate*100)/100,!!u.voice]);cur=u;setTimeout(()=>{if(cur===u){cur=null;u.onend&&u.onend({})}},40)},addEventListener(){}};Object.defineProperty(window,'speechSynthesis',{get:()=>f});const p=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__sp.push(['file',this.src.split('/spanish/')[1]]);return p.call(this)};})()"%json.dumps(vs)
v=lambda n,l,d=False:dict(name=n,lang=l,default=d,localService=True)
async def new(b,url,vs,vw=(1366,768)):
    c=await b.new_context(viewport={'width':vw[0],'height':vw[1]},permissions=['clipboard-read','clipboard-write']); await c.add_init_script(init(vs)); p=await c.new_page(); p._e=[]; p.on('pageerror',lambda e:p._e.append(str(e))); p.on('response',lambda r:p._e.append(r.url) if r.status>=400 and 'favicon' not in r.url else None); await p.goto(B+url); await p.wait_for_timeout(500); return p
async def fits(p,t): ck(t+': no sideways scroll',await p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')); ck(t+': no errors',not p._e,p._e[:3])
async def audio(b):
    p=await new(b,'spanish-audio-test.html',[v('Google US English','en-US',True),v('Paulina','es-MX'),v('Monica','es-ES')]); box=p.locator('#voice')
    ck('voice named',('Paulina' in await box.inner_text()) and (await box.get_attribute('class') or '')=='',await box.inner_text()); ck('221 rows',await p.locator('.row').count()==221); ck('every row has Play',await p.evaluate("[...document.querySelectorAll('.row')].every(r=>r.querySelector('.play'))")); ck('large Spanish',await p.evaluate("[...document.querySelectorAll('.es')].every(e=>parseFloat(getComputedStyle(e).fontSize)>=22)"))
    async def press(i,name,wait=700): await p.evaluate('window.__sp=[]'); await p.locator(f'[data-id="{i}"]').get_by_role('button',name=name,exact=True).click(); await p.wait_for_timeout(wait); return await p.evaluate('window.__sp')
    r=await press('w:back','Play as the game says it now'); ck('slash as the game says it',r==[['es-MX','espalda / atrás',0.94,False]],r); r=await press('w:back','Play with the fix'); ck('slash with the fix',r==[['es-MX','espalda, atrás',0.94,False]],r); r=await press('w:scale','Play'); ck('scale is corrected',r==[['es-MX','báscula o escama',0.94,False]],r)
    r=await press('t:sh','Play as the game says it now'); ck('tip now is one Spanish line',len(r)==1 and '"ship"' in r[0][1],r); r=await press('t:sh','Play with the fix',4500); ck('tip with the fix',[x[1] for x in r if x[0]=='file']==['en/ship.mp3','en/rush.mp3'] and not any('ship' in x[1] for x in r if x[0]=='es-MX'),r)
    r=await press('t:ee','Play with the fix',3000); ck('sheep has no recording: the English voice says it',['en-US','sheep',0.94,False] in r,r); r=await press('c:mapa','Play'); ck('recorded clip',r==[['file','word-mapa.mp3']],r)
    n=await p.evaluate("""async()=>{const f=new Set(); for(const q of PARTS) for(const r of q.rows){if(r.file)f.add(r.file); for(const s of r.steps||[]) if(s.file)f.add(s.file)} const bad=[]; await Promise.all([...f].map(async x=>{const r=await fetch(DIR+x,{method:'HEAD'}); if(!r.ok)bad.push(x)})); return [f.size,bad]}"""); ck('every sound file is there',n[0]==326 and not n[1],n)
    await p.evaluate('window.__sp=[]'); g=p.locator('[data-id="t:multi3"]'); await g.get_by_role('button',name='Play as the game says it now').click(); ck('one line at a time',await p.locator('.play.on').count()<=1); await p.locator('#stop').click(); ck('Stop clears the button',await p.locator('.play.on').count()==0)
    d=p.locator('[data-id="w:back"]'); await d.get_by_role('button',name='Sounds right').click(); d2=p.locator('[data-id="w:scale"]'); await d2.locator('textarea').fill('heard escama only'); await p.locator('#copy').click(); t=await p.evaluate('navigator.clipboard.readText()'); ck('copy',('Paulina' in t) and '1 right, 1 problems' in t and 'heard escama only' in t,t[:400]); await p.reload(); await p.wait_for_timeout(300); ck('marks are kept','2 of 221 heard, 1 problems' in await p.locator('#count').inner_text())
    if SH: await p.screenshot(path=SH+'/audio.png')
    await fits(p,'audio'); await p.close()
async def voice(b,vs,cls,text,vw):
    p=await new(b,'spanish-audio-test.html',vs,vw); x=p.locator('#voice'); ck(f'voice box {cls or "green"}',(await x.get_attribute('class') or '')==cls and text in await x.inner_text(),await x.inner_text()); await fits(p,f'audio {vw}')
    if SH and cls=='bad': await p.screenshot(path=SH+'/audio_novoice.png')
    await p.close()
async def short(b,vw):
    p=await new(b,'spanish-short-list.html',[],vw); ck('231 rows',await p.locator('.row').count()==231,await p.locator('.row').count()); ids=await p.evaluate("all.map(r=>r.id)"); ck('ids differ',len(set(ids))==len(ids))
    rows=[i for i in ids if i.startswith('r:Word')][:2]
    for i in rows: await p.locator(f'[data-id="{i}"]').get_by_role('button',name='Change it').click()
    ck('2 wrong in a group asks for more','Word meanings' in await p.locator('#more').inner_text(),await p.locator('#more').inner_text()); f=p.locator('[data-id="w:chug"]'); await f.locator('textarea').fill('tragar rápido'); await p.locator('[data-id="t:sh"]').get_by_role('button',name='Fine').click(); await p.locator('#copy').click(); t=await p.evaluate('navigator.clipboard.readText()'); ck('copy',('Better: tragar rápido' in t) and '1 fine, 0 to change, 128 not read' in t,t[:500]); await p.reload(); await p.wait_for_timeout(300); ck('answers are kept','4 of 231 done, 3 to change' in await p.locator('#count').inner_text(),await p.locator('#count').inner_text())
    if SH: await p.screenshot(path=f'{SH}/short_{vw[0]}.png')
    await fits(p,f'short {vw}'); await p.close()
async def review(b,vw):
    p=await new(b,'spanish-review.html',[],vw); ck('2597 rows',await p.locator('.row').count()==2597,await p.locator('.row').count()); await p.locator('#onlyFix').check(); ck('72 corrected',await p.locator('.row').count()==72); await p.locator('#onlyFix').uncheck(); await p.locator('#sec').select_option('Rift Scan'); ck('one group',await p.locator('.row').count()==9); await p.locator('#sec').select_option(''); await p.locator('#q').fill('báscula'); await p.wait_for_timeout(500); ck('search',await p.locator('.row').count()==1)
    if SH: await p.screenshot(path=f'{SH}/review_{vw[0]}.png')
    await fits(p,f'review {vw}'); await p.close()
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); L=await b.new_page(); r=await L.goto(B+'test-links.html'); hrefs=await L.eval_on_selector_all('a.card','a=>a.map(x=>x.getAttribute("href"))'); 
        for h in hrefs:
            if not h.startswith('http'): ck('link '+h,(await L.request.get(B+h)).status==200)
        await asyncio.gather(audio(b),voice(b,[v('Google US English','en-US',True)],'bad','No Spanish voice',(1093,614)),voice(b,[],'bad','No Spanish voice',(412,800)),voice(b,[v('Chrome OS US Spanish','es-US')],'warn','has none',(1093,500)),short(b,(1366,768)),short(b,(412,800)),review(b,(1093,614)),review(b,(412,800))); await b.close()
    print(sum(R),'of',len(R)); sys.exit(0 if all(R) else 1)
asyncio.run(main())
