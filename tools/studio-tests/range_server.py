"""Serves a folder with byte ranges, which the word clips need since S-336 (python3 -m http.server has none, so words from the big file stay silent in tests). Usage: python3 -I range_server.py FOLDER PORT"""
import http.server,os,re,sys
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_GET(s):
        r=s.headers.get('Range'); p=s.translate_path(s.path)
        m=r and re.match(r'bytes=(\d+)-(\d*)$',r)
        if not m or not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); a=int(m[1]); b=min(int(m[2]) if m[2] else n-1,n-1)
        s.send_response(206); s.send_header('Content-Type',s.guess_type(p)); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.send_header('Content-Length',str(b-a+1)); s.end_headers()
        with open(p,'rb') as f: f.seek(a); s.wfile.write(f.read(b-a+1))
os.chdir(sys.argv[1]); http.server.ThreadingHTTPServer(('',int(sys.argv[2])),H).serve_forever()
