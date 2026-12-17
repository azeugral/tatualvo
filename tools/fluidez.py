"""Mede a abertura e a rolagem num celular fraco simulado (CPU 6x mais lenta, densidade 3): python tools/fluidez.py [url]"""
import sys,json
from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8798/'
JS="""(ms,rola)=>new Promise(ok=>{const q=[];let a=performance.now(),i=a;(function f(t){q.push(t-a);a=t;if(rola)scrollBy(0,14);if(t-i<ms)requestAnimationFrame(f);else{q.shift();q.sort((x,y)=>x-y);ok({quadros:q.length,fps:Math.round(1000*q.length/q.reduce((x,y)=>x+y,0)),mediana:+q[q.length>>1].toFixed(1),p95:+q[Math.floor(q.length*.95)].toFixed(1),pior:+q[q.length-1].toFixed(1),longos:q.filter(x=>x>34).length})}})(a)})"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for nome,kw,cpu in(('celular fraco',dict(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True),6),('celular medio',dict(viewport={'width':412,'height':915},device_scale_factor=2.6,is_mobile=True,has_touch=True),4),('computador',dict(viewport={'width':1920,'height':1080}),1)):
        c=b.new_context(**kw);g=c.new_page();s=c.new_cdp_session(g);s.send('Emulation.setCPUThrottlingRate',{'rate':cpu});g.goto(U,wait_until='commit')
        e=g.evaluate(f"({JS})(3000,false)");g.wait_for_timeout(500)
        ev=[];s.on('Tracing.dataCollected',lambda d:ev.extend(d['value']));fim=[];s.on('Tracing.tracingComplete',lambda d:fim.append(1))
        s.send('Tracing.start',{'categories':'devtools.timeline,cc','transferMode':'ReportEvents'});r=g.evaluate(f"({JS})(3000,false)");s.send('Tracing.end')
        while not fim:g.wait_for_timeout(50)
        n=lambda k:sum(1 for x in ev if x['name']==k)
        print(nome,'\n  entrada ',e,'\n  repouso ',r,'| pinturas em 3 s:',n('Paint'),'rasters:',n('RasterTask'),'\n  rolagem ',g.evaluate(f"({JS})(5000,true)"));c.close()
