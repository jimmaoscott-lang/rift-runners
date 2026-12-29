"""Light against sound on the learning card. python3 -I cards.py BASE DELAY_MS OUT.json word[:pattern] ..."""
import asyncio,json,sys
from playwright.async_api import async_playwright
BASE,DELAY,OUT=sys.argv[1],int(sys.argv[2]),sys.argv[3]; WORDS=sys.argv[4:]
INIT=r"""(()=>{ window.__ev=[]; const o=AudioBufferSourceNode.prototype.start;
AudioBufferSourceNode.prototype.start=function(w,off,dur){ const t=performance.now(); const b=this.buffer; if(b&&off!==undefined){ const sr=b.sampleRate,d=b.getChannelData(0),s=Math.floor(off*sr),e=Math.min(d.length,Math.floor((off+dur)*sr)); const h=Math.floor(sr/100); const r=[]; let pk=0; for(let i=s;i+h<=e;i+=h){let q=0;for(let j=i;j<i+h;j++)q+=d[j]*d[j];q=Math.sqrt(q/h);r.push(q);pk=Math.max(pk,q)} let a=r.findIndex(x=>x>pk*.03),z=r.length-1; while(z>0&&r[z]<=pk*.03)z--; window.__ev.push({k:'snd',on:t+a*10,off:t+(z+1)*10,start:t,dur:dur*1000}); } return o.apply(this,arguments)};
const mp=HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play=function(){ window.__media=1; this.addEventListener('playing',()=>{const t=performance.now(); this.__e={k:'snd',on:t,off:t+this.duration*1000,start:t}; window.__ev.push(this.__e)}); return mp.apply(this,arguments)};
const sp=window.speechSynthesis&&speechSynthesis.speak.bind(speechSynthesis); if(sp) speechSynthesis.speak=u=>{window.__ev.push({k:'robot',on:performance.now(),text:u.text});return sp(u)};
let last=''; const lit=()=>{ const out=[]; document.querySelectorAll('button').forEach((b,i)=>{ const c=b.className; if(/scale-105/.test(c))out.push('t:'+b.innerText.trim()); if(/text-amber-100/.test(c)&&/bg-amber-500\/15/.test(c))out.push('rule'); if(/border-amber-300 bg-amber-500\/20/.test(c))out.push('key'); if(/border-cyan-300 bg-cyan-500\/20/.test(c))out.push('whole')}); document.querySelectorAll('div').forEach(b=>{ if(/flex-wrap items-center justify-center gap-3 rounded-xl border/.test(b.className)&&/border-amber-400 bg-amber-500\/15/.test(b.className))out.push('vowel')}); const s=out.includes('whole')?'whole':out.join('+'); if(s!==last){last=s;window.__ev.push({k:'lit',t:performance.now(),s})} };
new MutationObserver(lit).observe(document,{subtree:true,childList:true,attributes:true}); })()"""
async def one(b,sem,w):
    async with sem:
        c=await b.new_context(); await c.add_init_script(INIT); p=await c.new_page(); errs=[]; p.on('pageerror',lambda e:errs.append(str(e)))
        if DELAY:
            async def r(route): await asyncio.sleep(DELAY/1000); await route.continue_()
            await p.route('**/sprite.mp3*',r)
        x=w.split(':'); u=BASE+'?w='+x[0]+('&p='+x[1] if len(x)>1 else ''); await p.goto(u)
        try: await p.wait_for_function("()=>{const L=window.__ev.filter(e=>e.k=='lit'&&e.s); const l=L[L.length-1]; const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Got it'); if(b&&!b.disabled&&!window.__rdy)window.__rdy=performance.now(); if(!l||l.s!='whole')return false; const z=window.__ev.filter(e=>e.k=='snd').pop(); return z&&z.off>l.t&&z.on>=l.t-600&&performance.now()>z.off+300}",timeout=45000)
        except Exception as e: errs.append('timeout')
        rdy=await p.evaluate('window.__rdy||0'); ev=await p.evaluate('window.__ev'); await c.close()
        lits=[e for e in ev if e['k']=='lit' and e['s']]; snds=[e for e in ev if e['k']=='snd']; rows=[]
        for i,l in enumerate(lits):
            nx=lits[i+1]['t'] if i+1<len(lits) else 1e12
            # the sound this light belongs to: first start from just before it to the next light
            s=sorted([z for z in snds if l['t']-1500<=z['on']<nx-120],key=lambda z:abs(z['on']-l['t']))
            end=min([e['t'] for e in ev if e['k']=='lit' and e['t']>l['t']],default=None)
            if s: rows.append({'lit':l['s'],'early':round(s[0]['on']-l['t']),'linger':round(end-s[0]['off']) if end else None,'n':len(s)})
            else: rows.append({'lit':l['s'],'early':None,'linger':None,'n':0})
        gaps=[round(b['on']-a['off']) for a,b in zip(snds,snds[1:])]
        ends=[z['off'] for z in snds]
        return w,{'ready_before_end':round(max(ends)-rdy) if ends and rdy else None,'total':round(max(ends)-min(z['start'] for z in snds)) if ends else None,'rows':rows,'gaps':gaps,'robot':[e['text'] for e in ev if e['k']=='robot'],'errs':errs}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); sem=asyncio.Semaphore(int(__import__('os').environ.get('PAR','12')))
        res=dict(await asyncio.gather(*[one(b,sem,w) for w in WORDS])); await b.close()
    json.dump(res,open(OUT,'w'),indent=1)
    E=[r['early'] for v in res.values() for r in v['rows'] if r['early'] is not None]; E.sort()
    print(f'{len(res)} cards, delay {DELAY}: light before sound ms median {E[len(E)//2]} max {E[-1]} min {E[0]}; steps with no sound',sum(r['n']==0 for v in res.values() for r in v['rows']),'robot',sum(bool(v['robot']) for v in res.values()),'| buttons on before the last sound, worst ms',max([v['ready_before_end'] or 0 for v in res.values()]),'errs',{w:v['errs'] for w,v in res.items() if v['errs']})
asyncio.run(main())
