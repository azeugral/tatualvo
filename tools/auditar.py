import sys;sys.stdout.reconfigure(encoding="utf-8")
import sys,urllib.parse
from playwright.sync_api import sync_playwright
o=sys.argv[1];U='http://localhost:8798/';ruim=0
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for w,h in((320,568),(360,640),(375,667),(390,664),(390,844),(414,896),(430,932),(768,1024),(844,390),(1024,768),(1366,768),(1440,900),(1920,1080)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<800 or h<500);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:e.append(m.text) if m.type=='error' else 0)
        for pg in('index.html','pedido.html'):
            g.goto(U+pg);g.wait_for_timeout(600)
            r=g.evaluate("""()=>{const W=innerWidth,H=innerHeight,f=[];if(document.documentElement.scrollWidth>W)f.push('OVERFLOW '+document.documentElement.scrollWidth);
              document.querySelectorAll('h1,h2,h3,p,a,button,img,span').forEach(e=>{if(e.closest('dialog,.so-leitor,.pular,.menu'))return;const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>W+1))f.push('fora '+e.tagName+' '+(e.textContent||e.alt).slice(0,25))});
              const x=document.querySelector('.faixa');if(x){const s=document.querySelector('.abertura h1 svg').getBoundingClientRect(),t=document.querySelector('.abertura__oficio').getBoundingClientRect(),F=x.getBoundingClientRect();if(F.bottom>H+1)f.push('faixa abaixo '+F.bottom);if(t.bottom>F.top)f.push('texto sobre faixa');if(s.top<0)f.push('marca cortada');f.push('marca '+Math.round(s.width)+'x'+Math.round(s.height)+' topo '+Math.round(s.top))}return f}""")
            print(w,h,pg,r,e)
        c.close()
    # celular real: video
    c=b.new_context(**p.devices['iPhone 13']);g=c.new_page();g.goto(U);g.wait_for_timeout(3500)
    print('video',g.evaluate("[...document.querySelectorAll('video')].map(v=>[v.src.slice(-20),v.paused,v.readyState,v.videoWidth])"));g.screenshot(path=o+'/m-0.png')
    g.evaluate("document.querySelectorAll('[data-revela]').forEach(e=>e.classList.add('visto'));document.querySelectorAll('img').forEach(i=>i.decode&&i.src&&i.decode().catch(()=>0))");g.wait_for_timeout(1500)
    g.add_style_tag(content='.topo{display:none!important}')
    for s in('trabalhos','artista','processo','consultoria','prints'): g.locator('#'+s).screenshot(path=f'{o}/m-{s}.png')
    g.locator('.final').screenshot(path=o+'/m-final.png');g.locator('.rodape').screenshot(path=o+'/m-rodape.png')
    g.locator('[data-obra=flor]').click();g.wait_for_timeout(900);g.screenshot(path=o+'/m-luz.png')
    g.locator('[data-quero]').click();g.wait_for_timeout(1800);g.screenshot(path=o+'/m-pedido.png')
    # fluxo do pedido
    g.evaluate("window.open=(u)=>{window.__u=u}")
    g.locator('#form [type=submit]').click();assert g.locator('.etapa').nth(1).is_visible(),'ref dispensa texto'
    g.locator('[data-volta]').click();g.locator('input[value=\"Neotrad colorido\"]').evaluate("e=>e.click()");g.fill('#ideia','Dama de elmo com lírios\nnas cores verde e dourado');g.locator('#form [type=submit]').click()
    g.locator('input[value=\"Coxa\"]').evaluate("e=>e.click()");g.locator('input[value=\"Maior que 20 cm\"]').evaluate("e=>e.click()");g.locator('#form [type=submit]').click()
    g.locator('#form [type=submit]').click();assert g.locator('.etapa').nth(2).locator('.erro').is_visible(),'nome obrigatorio'
    g.fill('#nome','Teste & Cia');g.locator('input[value=\"Fim de semana\"]').evaluate("e=>e.click()");g.locator('#form [type=submit]').click();g.wait_for_timeout(700);g.screenshot(path=o+'/m-rev.png')
    g.locator('#form [type=submit]').click();u=g.evaluate('window.__u');print(urllib.parse.unquote(u))
    g.goto(U+'pedido.html');g.locator('#form [type=submit]').click();print('sem ideia bloqueia:',g.locator('.etapa').nth(0).locator('.erro').is_visible())
