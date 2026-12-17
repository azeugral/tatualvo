import http.server as h,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
class S(h.ThreadingHTTPServer): request_queue_size=256
class R(h.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        q=super().translate_path(p);return q if os.path.exists(q) else q+'.html' if os.path.exists(q+'.html') else q
    def send_error(s,c,*a,**k):
        if c!=404:return super().send_error(c,*a,**k)
        b=open('404.html','rb').read();s.send_response(404);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
S(('127.0.0.1',8798),R).serve_forever()
