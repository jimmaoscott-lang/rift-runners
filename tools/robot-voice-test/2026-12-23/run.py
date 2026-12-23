import json, subprocess, time, os, urllib.parse
man=json.load(open("manifest.json"))
done=set()
if os.path.exists("results.jsonl"):
    for l in open("results.jsonl"):
        r=json.loads(l)
        if r.get("http")=="200" and r.get("json"): done.add(r["file"])
out=open("results.jsonl","a")
for m in man:
    if m["file"] in done: continue
    for attempt in range(5):
        p=subprocess.run(["curl","-sS","-m","40","-X","POST","-H","Origin: https://jimmaoscott-lang.github.io","-H","Content-Type: audio/wav","--data-binary","@"+m["file"],"-w","\n%{http_code}","https://rift-runners-speech.jimmaoscott.workers.dev/check?ref="+urllib.parse.quote(m["ref"])],capture_output=True,text=True)
        body,_,code=p.stdout.rpartition("\n")
        if code=="200": break
        time.sleep(10*(attempt+1))
    try: j=json.loads(body)
    except Exception: j=None
    out.write(json.dumps({**m,"http":code,"json":j},ensure_ascii=False)+"\n"); out.flush()
    time.sleep(0.3)
print("done")
