import subprocess,time,glob
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
A=sorted(glob.glob('src/art/*.webp')); W="(()=>{const w=document.querySelector('.win.up');return w?[w.item?.title,JSON.stringify(w.getBoundingClientRect())]:null})()"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); er=[]
    g=b.new_context(viewport=dict(width=387,height=751),timezone_id='Asia/Seoul',has_touch=True,is_mobile=True,device_scale_factor=2).new_page(); g.on('pageerror',lambda e:er.append(str(e)))
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.fulfill(content_type='image/webp',path=A[hash(r.request.url)%len(A)]) if 'ytimg' in r.request.url else r.abort())
    g.goto('http://localhost:8123/ko/?big'); g.wait_for_timeout(300); g.screenshot(path='/tmp/b0.png'); g.wait_for_timeout(700); g.screenshot(path='/tmp/b1.png'); print('mid',g.evaluate(W))
    g.wait_for_timeout(2200); print('open',g.evaluate(W)); g.screenshot(path='/tmp/b2.png')
    def drag(x,y,d):
        g.mouse.move(x,y); g.mouse.down(); g.mouse.move(x,y+d,steps=5); print(' during',g.evaluate(W)); g.mouse.up()
    for i,(x,y) in enumerate(((60,600),(190,600),(330,600),(200,150))):
        drag(x,y,-90); g.wait_for_timeout(2300); print('drag',x,g.evaluate(W)); g.screenshot(path=f'/tmp/b{3+i}.png')
    g.click('#h'); g.wait_for_timeout(100); print('spin',g.evaluate(W)); g.wait_for_timeout(2900); print('after H',g.evaluate(W))
    for _ in range(6): g.click('#h',force=True); g.wait_for_timeout(90)
    g.wait_for_timeout(3000); print('after many H',g.evaluate(W),g.evaluate("document.querySelectorAll('.win').length"))
    g.mouse.click(200,150); g.wait_for_timeout(600); print('opened',g.url); g.go_back(); g.wait_for_timeout(900); print('back',g.url,g.evaluate(W))
    g.goto('http://localhost:8123/ko/'); g.wait_for_timeout(3000); print('normal has win',g.evaluate("document.querySelectorAll('.win').length"))
    print('errors',er); b.close()
s.terminate()
