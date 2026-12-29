"""GitHub Pages stand-in: max-age (sprites) from state file, ETag tag from state file, If-Range / If-None-Match honoured. Logs sprite requests."""
import http.server,os,re,sys,json,time
root,port,state,log=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.translate_path(s.path)
        if not p.endswith('sprite.mp3'): return super().do_GET()
        st=json.load(open(state)); et='"%s-%x"'%(st['etag'],os.path.getsize(p)); n=os.path.getsize(p)
        r=s.headers.get('Range'); ir=s.headers.get('If-Range'); inm=s.headers.get('If-None-Match')
        m=r and re.match(r'bytes=(\d+)-(\d*)$',r)
        if inm==et: code=304
        elif m and (not ir or ir==et): code=206
        else: code=200
        open(log,'a').write(json.dumps([s.path.split('/')[-2],r,'IR='+str(ir),'INM='+str(inm),code])+'\n')
        s.send_response(code); s.send_header('ETag',et); s.send_header('Cache-Control','max-age=%d'%st['age']); s.send_header('Last-Modified',st['lm']); s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Type','audio/mpeg')
        if code==304: s.end_headers(); return
        a,b=(int(m[1]),min(int(m[2] or n-1),n-1)) if code==206 else (0,n-1)
        if code==206: s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        s.send_header('Content-Length',str(b-a+1)); s.end_headers()
        with open(p,'rb') as f:
            f.seek(a); left=b-a+1
            try:
                while left>0:
                    d=f.read(min(65536,left)); left-=len(d); s.wfile.write(d)
            except Exception: s.close_connection=True
os.chdir(root); http.server.ThreadingHTTPServer(('',port),H).serve_forever()
