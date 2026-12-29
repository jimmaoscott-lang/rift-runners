"""S-532 check: the version tag (ETag) of the word sound file changes while the game is open, then a new sound choice is tapped.
Before S-532 the browser asks with If-Range, gets the whole file (200), and the computer voice says the word. After it, no tts line.
Run: python3 stale_tap.py DIST_FOLDER [PORT]   (DIST_FOLDER: a build made with VITE_BASE_PATH=/rift-runners-studio/). About 30 seconds."""
import asyncio, sys, json, os, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..')); sys.dont_write_bytecode=True
from playwright.async_api import async_playwright
import w3l2_open as W
dist=os.path.abspath(sys.argv[1]); port=int(sys.argv[2]) if len(sys.argv)>2 else 8790
S=tempfile.mkdtemp(); os.mkdir(S+'/www'); os.symlink(dist,S+'/www/rift-runners-studio'); state=S+'/state.json'; log=S+'/log.txt'; tts=[]
def st(e,age): json.dump({'etag':e,'age':age,'lm':'Tue, 29 Dec 2026 03:10:37 GMT' if e=='aaa' else 'Tue, 29 Dec 2026 05:10:37 GMT'},open(state,'w'))
W.URL=f'http://localhost:{port}/rift-runners-studio/'
INIT=open(os.path.join(HERE,'..','t206','hear_drop.py')).read().split('INIT = """')[1].split('"""')[0].replace("x.status]); return x; })","x.status]); return x; }, e => { window.__a.push(['fetchERR', t, T(), s.split('/').slice(-3).join('/'), r, String(e)]); throw e; })")
INIT+="\nconst dd=BaseAudioContext.prototype.decodeAudioData; BaseAudioContext.prototype.decodeAudioData=function(b){const n=b.byteLength,t=T(); return dd.apply(this,arguments).then(x=>{window.__a.push(['dec',t,T(),n,+x.duration.toFixed(2)]);return x},e=>{window.__a.push(['decERR',t,T(),n,String(e)]);throw e})};"
TAP="""async(w)=>{ // same call the choice button makes, through the button's own handler
 const b=document.querySelector('button[aria-label="Sound '+w+'"]'); if(!b||b.disabled) return 'none'; b.click(); return 'ok'}"""
async def main():
    st('aaa',4); open(log,'w').close()
    srv=await asyncio.create_subprocess_exec('python3','-I',os.path.join(HERE,'github_server.py'),f'{S}/www',str(port),state,log); await asyncio.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
            pg=await W.open_level(b,1366,768,world=6,level=1,init_script=INIT,extra_settings={'tapOnlyMode':True})
            await pg.evaluate("()=>{const e=window.__eng; e.phase='between'; e.spawnQueue=[]; e.creatures=[]}")
            async def tap(i,note,wait=1800):
                open(log,'a').write(f'--- {note}\n'); await pg.evaluate("()=>{window.__a.length=0;window.__a.push(['TAP',window.__T()])}")
                r=await pg.evaluate(TAP,i); await pg.wait_for_timeout(wait)
                a=await pg.evaluate("()=>window.__a.splice(0)"); tts.extend(x for x in a if x[0]=='tts'); print(note,'|',r,'|',json.dumps([x for x in a if x[0]!='src' or x[2]>0.4]))
            await tap(1,'first tap, fresh'); await pg.wait_for_timeout(4500)
            st('bbb',4)
            await tap(2,'tap after the saved copy is out of date'); await tap(2,'same choice again'); await tap(3,'third choice')
            await b.close()
    finally: srv.terminate()
    print(open(log).read()); print('FAIL: computer voice' if tts else 'PASS: every tap played the recording', tts)
asyncio.run(main())
