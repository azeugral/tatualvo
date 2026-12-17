import http.server as h,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
class S(h.ThreadingHTTPServer): request_queue_size=256
class R(h.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S(('127.0.0.1',8798),R).serve_forever()
