import json, subprocess, time, sys
man=json.load(open("manifest.json")); lim=int(sys.argv[1]) if len(sys.argv)>1 else len(man)
out=open("results.jsonl","w")
for i,m in enumerate(man[:lim]):
    for attempt in range(4):
        p=subprocess.run(["curl","-sS","-m","40","-X","POST","-H","Origin: https://jimmaoscott-lang.github.io","-H","Content-Type: audio/wav","--data-binary","@"+m["file"],"-w","\n%{http_code}","https://rift-runners-speech.jimmaoscott.workers.dev/check?ref="+m["target"]],capture_output=True,text=True)
        body,_,code=p.stdout.rpartition("\n")
        if code!="429": break
        time.sleep(15*(attempt+1))
    try: j=json.loads(body)
    except Exception: j=None
    out.write(json.dumps({**m,"http":code,"json":j},ensure_ascii=False)+"\n"); out.flush()
    time.sleep(0.4)
print("done",lim)
