"""View-only web server for the video pages on the local network:  python3 serve.py [port]
Serves only finished videos, their pictures and the pages in rendered/. No folder lists, no scripts, no uploads."""
import os,re,sys,shutil
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import unquote,urlsplit
ROOT=os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); PORT=int(sys.argv[1]) if len(sys.argv)>1 else 8765
OK=re.compile(r'(source/rendered/[^/]+\.(html|mp4|png|jpg|wav)|[^/]+\.mp4|core-concepts/[^/]+\.mp4|guide-thumbs/[^/]+\.jpg)')
TYPE={'html':'text/html; charset=utf-8','mp4':'video/mp4','png':'image/png','jpg':'image/jpeg','wav':'audio/wav'}
HOME='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Research videos</title><style>:root{color-scheme:dark}body{max-width:640px;margin:0 auto;padding:40px 20px;background:#14171c;color:#e8eaed;font:18px/1.5 system-ui,sans-serif}h1{font-size:28px}a{display:block;padding:14px 16px;margin:12px 0;border:1px solid #3a424e;border-radius:8px;color:inherit;text-decoration:none}a:hover{background:#20262e}span{display:block;color:#a4adba;font-size:15px}</style></head><body><h1>Research videos</h1>
<a href="/source/rendered/new-ai-at-scale.html">AI at scale<span>The paper videos, new versions</span></a><a href="/source/rendered/new-math-behind-it.html">The math behind AI<span>The core-concepts videos, new versions</span></a><a href="/source/rendered/compare-old-new.html">Old and new side by side<span>All redone videos</span></a><a href="/source/rendered/voice-test.html">Voice test<span>am_puck and bm_fable, before and after</span></a></body></html>'''.encode()
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'; server_version='videos'; sys_version=''; timeout=60
    def out(self,code,h={},body=b''):
        self.send_response(code); [self.send_header(k,v) for k,v in {'Content-Length':str(len(body)),**h}.items()]; self.end_headers()
        if body and self.command!='HEAD': self.wfile.write(body)
    def do_GET(self):
        p=unquote(urlsplit(self.path).path).lstrip('/')
        if not p: return self.out(200,{'Content-Type':TYPE['html']},HOME)
        f=os.path.realpath(os.path.join(ROOT,p))
        if '\0' in p or not OK.fullmatch(p) or os.path.dirname(f)!=os.path.dirname(os.path.join(ROOT,p)) or not os.path.isfile(f): return self.out(404,{'Content-Type':'text/plain'},b'Not found')
        with open(f,'rb') as o:
            n=os.fstat(o.fileno()).st_size; a,b,code=0,n-1,200; m=re.fullmatch(r'bytes=(\d*)-(\d*)',self.headers.get('Range',''))
            if m and (m[1] or m[2]):
                if m[1]: a=int(m[1]); b=min(n-1,int(m[2])) if m[2] else n-1
                else: a=max(0,n-int(m[2]))
                if a>b: return self.out(416,{'Content-Range':f'bytes */{n}'})
                code=206
            self.send_response(code); self.send_header('Content-Type',TYPE[f.rsplit('.',1)[1]]); self.send_header('Content-Length',str(b-a+1)); self.send_header('Accept-Ranges','bytes'); self.send_header('Cache-Control','no-cache')
            if code==206: self.send_header('Content-Range',f'bytes {a}-{b}/{n}')
            self.end_headers()
            if self.command=='HEAD': return
            o.seek(a); left=b-a+1
            try:
                while left>0 and (c:=o.read(min(1<<18,left))): self.wfile.write(c); left-=len(c)
            except (BrokenPipeError,ConnectionResetError,TimeoutError): pass
            if left: self.close_connection=True
    do_HEAD=do_GET
    def log_message(self,*a): pass
class Srv(ThreadingHTTPServer):
    daemon_threads=True
    def handle_error(self,*a): pass
Srv(('0.0.0.0',PORT),H).serve_forever()
