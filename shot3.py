import subprocess,time,re,sys
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
YT=re.search(r"YT='''(.*?)'''",open('shot.py').read(),re.S).group(1)
import glob
A=sorted(glob.glob('src/art/*.webp'))
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); er=[]
    def page(w,h,tz):
      c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=2,timezone_id=tz); g=c.new_page(); g.on('pageerror',lambda e:er.append(str(e)))
      def rt(r):
        u=r.request.url
        if 'localhost' in u: return r.continue_()
        if 'iframe_api' in u: return r.fulfill(content_type='text/javascript',body=YT)
        if 'ytimg' in u or 'gamepix' in u: return r.fulfill(content_type='image/webp',path=A[hash(u)%len(A)])
        r.abort()
      g.route('**/*',rt); return g
    for l,tz in(('en','Asia/Manila'),('ko','Asia/Seoul'),('hi','Asia/Kolkata'),('id','Asia/Jakarta')):
      g=page(375,700,tz); x='' if l=='en' else l+'/'
      g.goto('http://localhost:8123/'+x); g.wait_for_timeout(900); g.screenshot(path=f'/tmp/n-{l}.png')
      z=g.evaluate("[...document.querySelectorAll('.reel')].map(r=>r.dataset.zone+':'+[...r.querySelectorAll('.cell[tabindex=\"0\"]')].map(c=>c.item?.kind+'/'+c.item?.id).join(' '))"); print(l,z)
      print('D',g.evaluate("document.querySelectorAll('nav a').length"))
      g.click('#h'); g.wait_for_timeout(2300)
      for q in('dramas','videos','shorts','games','my','stars'):
        g.goto(f'http://localhost:8123/{x}{q}/'); g.wait_for_timeout(250); print(q,g.locator('.grid li,.who li,.games li').count(),g.evaluate('document.documentElement.scrollWidth')); 
        if l in('en','ko'): g.screenshot(path=f'/tmp/n-{l}-{q}.png')
      g.goto(f'http://localhost:8123/{x}shorts/'); g.fill('#q','dada'); print('find',g.locator('#found li').count()); g.click('#found a'); g.wait_for_timeout(500); g.screenshot(path=f'/tmp/n-{l}-short.png'); print(g.url,g.evaluate("JSON.stringify(__p.videoId)"))
      g.evaluate("__p.events.onStateChange({data:0})"); g.wait_for_timeout(300); print('next',g.url, g.evaluate("document.querySelector('nav [aria-current]')?.dataset.go"))
    g=page(1280,760,'America/New_York'); g.goto('http://localhost:8123/'); g.wait_for_timeout(900); g.screenshot(path='/tmp/n-wide.png')
    print('errors',er); b.close()
finally: s.terminate()
