import sys
from playwright.sync_api import sync_playwright
o=sys.argv[1];U='http://localhost:8798/'
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for n,v in(('d',(1440,810)),('m',(390,844))):
        g=b.new_page(viewport={'width':v[0],'height':v[1]});g.on('console',lambda m:print(m.type,m.text) if m.type in('error','warning') else 0);g.on('requestfailed',lambda r:print('FALHA',r.url))
        g.goto(U);g.wait_for_timeout(4200);g.screenshot(path=f'{o}/{n}-0.png')
        g.evaluate("document.querySelectorAll('[data-revela]').forEach(e=>e.classList.add('visto'))");g.wait_for_timeout(1200)
        for i,s in enumerate(['trabalhos','artista','processo','consultoria','prints']):
            g.evaluate("s=>document.getElementById(s).scrollIntoView({behavior:'instant'})",s);g.wait_for_timeout(2600);g.screenshot(path=f'{o}/{n}-{s}.png')
        g.evaluate("document.querySelector('.final').scrollIntoView({behavior:'instant'})");g.wait_for_timeout(2800);g.screenshot(path=f'{o}/{n}-final.png')
        g.goto(U+'pedido.html?ref=flor');g.wait_for_timeout(2500);g.screenshot(path=f'{o}/{n}-pedido.png')
