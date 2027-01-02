import subprocess,time,glob
from playwright.sync_api import sync_playwright
from collections import Counter
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1); A=sorted(glob.glob('src/art/*.webp'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); er=[]; bad=0;n=0
    def pg(w,h,m=True):
        g=b.new_context(viewport=dict(width=w,height=h),timezone_id='Asia/Seoul',has_touch=m,is_mobile=m,device_scale_factor=2).new_page(); g.on('pageerror',lambda e:er.append(str(e)))
        g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.fulfill(content_type='image/webp',path=A[sum(map(ord,r.request.url))%len(A)]) if 'ytimg' in r.request.url else r.abort()); g.goto('http://localhost:8123/ko/?big'); return g
    g=pg(387,751); g.wait_for_timeout(250); g.screenshot(path='/tmp/c0.png'); g.wait_for_timeout(2800); g.screenshot(path='/tmp/c1.png')
    print('reels',g.evaluate("[...document.querySelectorAll('.reel')].map(r=>r.dataset.g)"))
    g.mouse.move(190,600); g.mouse.down(); g.mouse.move(190,545,steps=6); g.wait_for_timeout(300); g.screenshot(path='/tmp/c2.png'); g.mouse.up(); g.wait_for_timeout(1500); g.screenshot(path='/tmp/c3.png')
    got=0
    for i in range(14):
        x=[330,190,60][i%3]; g.mouse.move(x,600); g.mouse.down(); g.mouse.move(x,500,steps=5); g.mouse.up(); g.wait_for_timeout(1500)
        l=g.evaluate("[...document.querySelectorAll('.reel .cell[tabindex=\"0\"]')].map(c=>c.item?.id)"); n+=1; bad+=len(l)!=len(set(l))
        if not got and g.locator('.tallwin.up').count(): got=1; g.screenshot(path='/tmp/c4.png')
    print('checks',n,'repeats',bad,'tall',got)
    g=pg(1280,800,False); g.wait_for_timeout(3000); g.screenshot(path='/tmp/c5.png'); print(er); b.close()
s.terminate()
