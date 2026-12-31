"""S-598: what the Spanish button on a Sound Rule card really says. Fake Spanish voice; real English clips.
python3 -I s598_cards.py BASE_URL_OF_card.html"""
import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]
INIT=r"""(()=>{ window.__ev=[]; window.__fast=60; const o=AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start=function(...a){ if(a.length>1) window.__ev.push(['clip',Math.round(a[2]*100)/100]); return o.apply(this,a)};
let cur=null; speechSynthesis.speak=u=>{ window.__ev.push([u.lang,u.text,Math.round(u.rate*100)/100]); cur=u; setTimeout(()=>{ if(cur===u){cur=null;u.onend&&u.onend()} },window.__fast)}; speechSynthesis.cancel=()=>{ const u=cur; cur=null; if(u&&u.onerror) setTimeout(()=>u.onerror({}),0)}; })()"""
R=[]
def ck(n,c,x=''): R.append(bool(c)); print(('ok   ' if c else 'FAIL ')+n, '' if c else x)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def card(w,p,vw=(1366,768)):
            pg=await b.new_page(viewport={'width':vw[0],'height':vw[1]}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(INIT); await pg.goto(f'{BASE}?w={w}&p={p}&es=1&full=0'); await pg.wait_for_function("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Got it');return b&&!b.disabled}",timeout=30000); await pg.wait_for_timeout(700); await pg.evaluate('window.__ev=[]'); return pg,errs
        async def one(w,p,n,vw=(1366,768)):
            pg,errs=await card(w,p,vw); await pg.get_by_role('button',name='Escuchar').click(); await pg.wait_for_timeout(1500+n*1800); ev=await pg.evaluate('window.__ev'); es=[e for e in ev if e[0]=='es-MX']; cl=[e for e in ev if e[0]=='clip']
            ck(f'{w} {vw[0]}: {n} English clips, Spanish in es-MX at 0.94, no other voice', len(cl)==n and es and all(e[2]==0.94 for e in es) and len(es)+len(cl)==len(ev), ev)
            ck(f'{w}: no English example word in the Spanish voice', sum('"'+w+'"' in e[1] for e in es)==(1 if w=='coin' else 0), es)  # the last coin is Spanish letters on purpose; ck(f'{w}: no page errors',not errs,errs); await pg.close()
        async def stop():
            pg,errs=await card('ship','sh'); await pg.evaluate('window.__fast=700'); await pg.get_by_role('button',name='Escuchar').click(); await pg.wait_for_timeout(300); await pg.evaluate("window.__sound.stopSpeaking()"); await pg.wait_for_timeout(200); n=await pg.evaluate('window.__ev.length'); await pg.wait_for_timeout(2500); ck('stopping the card stops the tip',n==await pg.evaluate('window.__ev.length'),n)
            await pg.evaluate("window.__ev=[];window.__fast=60"); await pg.get_by_role('button',name='Escuchar').click(); await pg.wait_for_timeout(100); await pg.get_by_role('button',name='Escuchar').click(); await pg.wait_for_timeout(5500); ev=await pg.evaluate('window.__ev'); ck('a second tap starts over, no doubled lines',sum(e[0]=='clip' for e in ev)==2,ev); await pg.close()
        async def meaning():
            pg,errs=await card('ship','sh')
            for t,want in [('espalda / atrás','espalda, atrás'),('fuerte (sonido)','fuerte (sonido)'),('más rápido','más rápido')]:
                await pg.evaluate('window.__ev=[]'); await pg.evaluate("t=>window.__sound.speakWord(t,'es')",t); ev=await pg.evaluate('window.__ev'); ck(f'meaning "{t}" is said as "{want}"',ev==[['es-MX',want,0.94]],ev)
            await pg.evaluate('window.__ev=[]'); await pg.evaluate("window.__sound.speakWord('mapa','es')"); ev=await pg.evaluate('window.__ev'); ck('a recorded meaning (mapa) still plays its clip',len(ev)==1 and ev[0][0]=='clip',ev); await pg.close()
        await asyncio.gather(one('ship','sh',2),one('cake','a_e',5,(1093,614)),one('jumped','ed',4),one('coin','oi',2),stop(),meaning()); await b.close()
    print(sum(R),'of',len(R)); sys.exit(0 if all(R) else 1)
asyncio.run(main())
