import os
from playwright.sync_api import sync_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1200,'height':630});g.goto('http://localhost:8798/');g.add_style_tag(content='.topo,.faixa{display:none!important}.abertura{grid-template-rows:1fr}.abertura__centro{padding:0}.capsula{width:660px}');g.wait_for_timeout(4500);g.screenshot(path=R+'/assets/img/og.jpg',type='jpeg',quality=88)
    s=open(R+'/assets/img/favicon.svg').read()
    for n,t in(('favicon-192',192),('apple-touch-icon',180)):
        g=b.new_page(viewport={'width':t,'height':t});g.set_content(f'<body style="margin:0"><div style="width:{t}px;height:{t}px">{s}</div>');g.screenshot(path=f'{R}/assets/img/{n}.png')
