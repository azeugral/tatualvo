import sys
from playwright.sync_api import sync_playwright
o=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1440,'height':810});g.goto('http://localhost:8798/');g.wait_for_timeout(4000);g.screenshot(path=o+'/h1.png');g.wait_for_timeout(9000);g.screenshot(path=o+'/h2.png')
    g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);g.goto('http://localhost:8798/');g.wait_for_timeout(4000);g.screenshot(path=o+'/h3.png')
