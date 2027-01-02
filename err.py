import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_context(viewport=dict(width=387,height=751),timezone_id='Asia/Seoul').new_page(); g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:300])); g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
    g.goto('http://localhost:8123/ko/'); g.wait_for_timeout(500); g.click('#h'); g.wait_for_timeout(2200)
    print(g.evaluate("[...document.querySelectorAll('.reel')].map(r=>r.dataset.zone+':'+[...r.querySelectorAll('.cell[tabindex=\"0\"]')].map(c=>c.className+'/'+c.children.length+'/'+c.item?.kind).join(' '))"))
s.terminate()
