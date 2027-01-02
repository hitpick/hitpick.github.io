import subprocess,time
from playwright.sync_api import sync_playwright
from collections import Counter
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
Q="[...document.querySelectorAll('.reel')].flatMap(r=>[...r.querySelectorAll('.cell[tabindex=\"0\"]')].map(c=>[r.dataset.zone,c.item?.id,c.querySelector('img')?.src.split('/vi/')[1]]))"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); bad=0; wrong=0; n=0
    for l,tz in(('ko/','Asia/Seoul'),('','Asia/Manila')):
        g=b.new_context(viewport=dict(width=375,height=720),timezone_id=tz,has_touch=True).new_page(); g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
        for k in range(3):
            g.goto('http://localhost:8123/'+l); g.wait_for_timeout(250)
            for step in range(6):
                if step in(1,4): g.click('#h'); g.wait_for_timeout(1900)
                elif step: 
                    x=[60,187,320][step%3]; g.mouse.move(x,400); g.mouse.down(); g.mouse.move(x,400+200,steps=4); g.mouse.up(); g.wait_for_timeout(1500 if k<2 else 900)
                r=g.evaluate(Q); c=[i for i,m in Counter(x[1] for x in r).items() if m>1]; n+=1
                if c: bad+=1; print(l,k,step,c,[x for x in r if x[1] in c][:3])
                wrong+=any(x[0] in('video','short') and not x[1].startswith('v-') for x in r)
    g=b.new_context(viewport=dict(width=1280,height=800),timezone_id='Asia/Seoul').new_page(); import glob; A=sorted(glob.glob('src/art/*.webp')); g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.fulfill(content_type='image/webp',path=A[hash(r.request.url)%len(A)])); g.goto('http://localhost:8123/ko/'); g.wait_for_timeout(900); g.screenshot(path='/tmp/w.png'); g.set_viewport_size(dict(width=387,height=751)); g.wait_for_timeout(900); g.screenshot(path='/tmp/s.png')
    print('screens',n,'dup',bad,'drama in right column',wrong); b.close()
s.terminate()
