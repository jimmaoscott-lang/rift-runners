import json, subprocess, time, os, urllib.parse, sys, threading
from concurrent.futures import ThreadPoolExecutor
man=json.load(open(sys.argv[1])); res=sys.argv[2]
done=set()
if os.path.exists(res):
    for l in open(res):
        r=json.loads(l)
        if r.get("http")=="200" and r.get("json") and r["json"].get("word"): done.add(r["file"])
out=open(res,"a"); lock=threading.Lock()
def one(m):
    for attempt in range(5):
        p=subprocess.run(["curl","-sS","-m","40","-X","POST","-H","Origin: https://jimmaoscott-lang.github.io","-H","Content-Type: audio/wav","--data-binary","@"+m["file"],"-w","\n%{http_code}","https://rift-runners-speech.jimmaoscott.workers.dev/check?ref="+urllib.parse.quote(m["ref"])],capture_output=True,text=True)
        body,_,code=p.stdout.rpartition("\n")
        try: j=json.loads(body)
        except Exception: j=None
        if code=="200" and j and j.get("word"): break
        time.sleep(4*(attempt+1))
    with lock:
        out.write(json.dumps({**m,"http":code,"json":j,"tries":attempt+1},ensure_ascii=False)+"\n"); out.flush()
with ThreadPoolExecutor(3) as ex: list(ex.map(one,[m for m in man if m["file"] not in done]))
print("done")
