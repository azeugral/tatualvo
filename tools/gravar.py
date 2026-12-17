"""Grava os loops do celular (20 s, 30 fps) a partir do proprio shader: python tools/gravar.py  (com tools/servir.py rodando)"""
import os,base64,subprocess
from playwright.sync_api import sync_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');O=R+'/assets/video/'
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for nome,pg,h in(('abertura','index.html',844),('final','index.html',844),('pedido','pedido.html',844)):
        g=b.new_page(viewport={'width':390,'height':h},device_scale_factor=2)
        html=open(f'{R}/{pg}',encoding='utf-8').read().replace(f'data-mechas="{nome}"',f'data-mechas="{nome}" data-gravar')
        for o in('abertura','final','pedido'):
            if o!=nome: html=html.replace(f'data-mechas="{o}"','')
        g.route('**/gravar.html',lambda r:r.fulfill(body=html,content_type='text/html'))
        g.goto('http://localhost:8798/gravar.html');g.wait_for_function('window.__quadro');g.wait_for_timeout(900)
        tam=g.evaluate("(()=>{dispatchEvent(new Event('resize'));const c=document.querySelector('[data-gravar]');return [c.width,c.height]})()");g.wait_for_timeout(300);print(nome,tam)
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale='+('640:-2' if nome!='pedido' else 'trunc(iw/2)*2:trunc(ih/2)*2')+'','-c:v','libx264','-preset','slow','-crf','28' if nome!='pedido' else '25','-pix_fmt','yuv420p','-profile:v','high','-g','60','-movflags','+faststart','-an',O+nome+'.mp4'],stdin=subprocess.PIPE)
        for k in range(600):
            d=g.evaluate(f"(__quadro({k/30}),document.querySelector('[data-gravar]').toDataURL('image/jpeg',.96))");f.stdin.write(base64.b64decode(d.split(',')[1]))
        f.stdin.close();f.wait();subprocess.run(['ffmpeg','-v','error','-y','-i',O+nome+'.mp4','-frames:v','1','-quality','82',O+nome+'.webp'])
        g.close()
