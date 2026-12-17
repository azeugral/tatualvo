"""Centro, colunas, alturas, nitidez e contraste em todas as telas: python tools/simetria.py PASTA"""
import sys;sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
o=sys.argv[1]
JS=r"""async()=>{const W=document.documentElement.clientWidth,f=[],R=e=>e.getBoundingClientRect(),q=(s)=>[...document.querySelectorAll(s)].filter(e=>R(e).width&&!e.closest('dialog'));
document.querySelectorAll('img').forEach(i=>{i.loading='eager'});await Promise.all([...document.images].filter(i=>i.currentSrc).map(i=>i.decode().catch(()=>f.push('img quebrada '+i.src))));
const cen=(s,l)=>q(s).forEach(e=>{const r=R(e),d=(r.left+r.right)/2-W/2;if(Math.abs(d)>1)f.push('descentrado '+s+' '+d.toFixed(1))});
cen('.capsula');cen('.folha');cen('.cabeca');cen('.cabeca h2');cen('.obras');cen('.pares');cen('.prints');cen('.final__b');cen('.final h2');cen('.rodape .marca');cen('.rodape ul');
['.obras>*','.par','.prints>figure','.faixa .cel'].forEach(s=>{const L={};q(s).forEach(e=>{const r=R(e),k=Math.round(r.top);(L[k]=L[k]||[]).push(r)});Object.values(L).forEach(x=>{const h=x.map(r=>r.height);if(Math.max(...h)-Math.min(...h)>1)f.push('altura desigual '+s+' '+h.map(Math.round))});
 if(s=='.obras>*'&&q(s).length){const rs=Object.values(L),ul=Math.max(...q(s).map(e=>R(e).right)),es=Math.min(...q(s).map(e=>R(e).left));const tot=q(s).reduce((a,e)=>a+R(e).width*R(e).height,0),bx=R(document.querySelector('.obras'));const c=q(s).length;if(Math.abs((es+ul)/2-W/2)>1)f.push('grade torta');const bt=Math.max(...q(s).map(e=>R(e).bottom));q(s).filter(e=>Math.abs(R(e).bottom-bt)<2).reduce((a,e)=>Math.max(a,R(e).right),0)<ul-2&&f.push('ultima linha incompleta')}});
q('img').forEach(i=>{const r=R(i),s=Math.max(r.width/i.naturalWidth,r.height/i.naturalHeight)*Math.min(devicePixelRatio,2);if(s>1.12)f.push('pouca resolucao '+i.src.split('/').pop()+' x'+s.toFixed(2));if(getComputedStyle(i).objectFit=='fill'&&Math.abs(r.width/r.height-i.naturalWidth/i.naturalHeight)>.02)f.push('deformada '+i.src)});
const lum=c=>{const v=c.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},n=s=>s.match(/[\d.]+/g).map(Number);
q('p,a,button,h2,h3,span,label,dt,dd,li,figcaption').forEach(e=>{if(![...e.childNodes].some(x=>x.nodeType==3&&x.textContent.trim())||e.closest('.so-leitor,.pular'))return;let b=e,bg=null;while(b&&!bg){const c=n(getComputedStyle(b).backgroundColor);if(c.length<4||c[3]>.6)bg=c;b=b.parentElement}bg=bg||[0,16,5];if(e.closest('.com-arte,.final,.lado')&&lum(bg)<.03)bg=[10,75,34];const c=lum(n(getComputedStyle(e).color)),d=lum(bg),k=(Math.max(c,d)+.05)/(Math.min(c,d)+.05);if(k<4.5)f.push('contraste '+k.toFixed(1)+' '+e.textContent.trim().slice(0,24))});
if(document.documentElement.scrollWidth>W)f.push('ESTOURO');return [...new Set(f)]}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for w,h,d in((320,568,2),(344,882,3),(360,740,3),(375,667,2),(390,844,3),(412,915,2.6),(430,932,3),(600,960,2),(768,1024,2),(820,1180,2),(844,390,3),(1024,768,1),(1366,768,1),(1440,900,2),(1920,1080,1),(2560,1300,1)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=w<900,is_mobile=w<900);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:e.append(m.text) if m.type=='error' else 0)
        for pg in('index.html','pedido.html'):
            g.goto('http://localhost:8798/'+pg);g.wait_for_timeout(2300)
            if pg[0]=='i': g.screenshot(path=f'{o}/s-{w}.png')
            print(w,h,pg,g.evaluate(JS),e,flush=True)
        c.close()
